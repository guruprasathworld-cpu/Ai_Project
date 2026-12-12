"""Command-line interface for StudyBuddy AI."""
from pathlib import Path
import argparse

from studybuddy.knowledge_base import KnowledgeBase
from studybuddy.retriever import search_chunks

PROJECT_DIR = Path(__file__).resolve().parent
DB_PATH = PROJECT_DIR / "data" / "studybuddy.db"


def ingest_command(folder: str) -> None:
    folder_path = Path(folder)
    if not folder_path.is_absolute():
        folder_path = PROJECT_DIR / folder_path
    kb = KnowledgeBase(DB_PATH)
    count = kb.ingest_folder(folder_path)
    print(f"Indexed {count} text chunk(s) from: {folder_path}")


def search_command(query: str, limit: int) -> None:
    kb = KnowledgeBase(DB_PATH)
    chunks = kb.get_all_chunks()
    if not chunks:
        print("Knowledge base is empty. Run: python app.py ingest sample_notes")
        return
    results = search_chunks(query, chunks, limit=limit)
    if not results:
        print("No useful matches found. Try different keywords.")
        return
    for rank, result in enumerate(results, start=1):
        print(f"\n{rank}. {result['source']} | score: {result['score']:.3f}")
        print(result["text"])


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Search your local Markdown and text notes.")
    subparsers = parser.add_subparsers(dest="command", required=True)
    ingest_parser = subparsers.add_parser("ingest", help="Import notes from a folder")
    ingest_parser.add_argument("folder", help="Folder containing .md or .txt files")
    search_parser = subparsers.add_parser("search", help="Search indexed notes")
    search_parser.add_argument("query", help="Question or search phrase")
    search_parser.add_argument("--limit", type=int, default=5, help="Maximum results")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    if args.command == "ingest":
        ingest_command(args.folder)
    elif args.command == "search":
        search_command(args.query, max(1, args.limit))


if __name__ == "__main__":
    main()
