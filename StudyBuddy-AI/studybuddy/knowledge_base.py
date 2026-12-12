"""Local SQLite storage and document ingestion."""
from pathlib import Path
import sqlite3

SUPPORTED_EXTENSIONS = {".md", ".txt"}


def split_into_chunks(text: str) -> list[str]:
    """Split text into non-empty paragraph chunks."""
    return [part.strip() for part in text.replace("\r\n", "\n").split("\n\n") if part.strip()]


class KnowledgeBase:
    def __init__(self, db_path: str | Path):
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._initialize()

    def _connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.db_path)
        connection.row_factory = sqlite3.Row
        return connection

    def _initialize(self) -> None:
        with self._connect() as connection:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS chunks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    source TEXT NOT NULL,
                    chunk_index INTEGER NOT NULL,
                    text TEXT NOT NULL,
                    UNIQUE(source, chunk_index)
                )
            """)

    def add_document(self, source: str, text: str) -> int:
        chunks = split_into_chunks(text)
        with self._connect() as connection:
            connection.execute("DELETE FROM chunks WHERE source = ?", (source,))
            connection.executemany(
                "INSERT INTO chunks (source, chunk_index, text) VALUES (?, ?, ?)",
                [(source, index, chunk) for index, chunk in enumerate(chunks)],
            )
        return len(chunks)

    def ingest_folder(self, folder: str | Path) -> int:
        folder_path = Path(folder)
        if not folder_path.exists() or not folder_path.is_dir():
            raise NotADirectoryError(f"Folder does not exist: {folder_path}")
        total = 0
        for path in sorted(folder_path.rglob("*")):
            if path.is_file() and path.suffix.lower() in SUPPORTED_EXTENSIONS:
                total += self.add_document(str(path.resolve()), path.read_text(encoding="utf-8"))
        return total

    def get_all_chunks(self) -> list[dict]:
        with self._connect() as connection:
            rows = connection.execute(
                "SELECT source, chunk_index, text FROM chunks ORDER BY source, chunk_index"
            ).fetchall()
        return [dict(row) for row in rows]
