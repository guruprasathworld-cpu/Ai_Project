import tempfile
import unittest
from pathlib import Path

from studybuddy.knowledge_base import KnowledgeBase, split_into_chunks


class KnowledgeBaseTests(unittest.TestCase):
    def test_split_into_chunks_ignores_empty_paragraphs(self):
        self.assertEqual(split_into_chunks("First\n\n\nSecond\n\n"), ["First", "Second"])

    def test_add_and_read_document(self):
        with tempfile.TemporaryDirectory() as directory:
            db = KnowledgeBase(Path(directory) / "test.db")
            count = db.add_document("notes.md", "Alpha paragraph.\n\nBeta paragraph.")
            self.assertEqual(count, 2)
            rows = db.get_all_chunks()
            self.assertEqual([row["text"] for row in rows], ["Alpha paragraph.", "Beta paragraph."])

    def test_reingesting_source_replaces_old_chunks(self):
        with tempfile.TemporaryDirectory() as directory:
            db = KnowledgeBase(Path(directory) / "test.db")
            db.add_document("notes.md", "Old content.")
            db.add_document("notes.md", "New content.")
            rows = db.get_all_chunks()
            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0]["text"], "New content.")

    def test_ingest_folder_reads_supported_files(self):
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory)
            (folder / "one.md").write_text("Markdown note.", encoding="utf-8")
            (folder / "two.txt").write_text("Text note.", encoding="utf-8")
            (folder / "skip.csv").write_text("Ignore me.", encoding="utf-8")
            db = KnowledgeBase(folder / "db.sqlite")
            self.assertEqual(db.ingest_folder(folder), 2)


if __name__ == "__main__":
    unittest.main()
