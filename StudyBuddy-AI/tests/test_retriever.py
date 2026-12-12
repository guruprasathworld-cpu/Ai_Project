import unittest

from studybuddy.retriever import search_chunks, tokenize


class RetrieverTests(unittest.TestCase):
    def setUp(self):
        self.chunks = [
            {"source": "ml.md", "chunk_index": 0, "text": "Machine learning trains models using data."},
            {"source": "networks.md", "chunk_index": 0, "text": "Computer networks connect devices."},
            {"source": "ai.md", "chunk_index": 0, "text": "Artificial intelligence includes machine learning."},
        ]

    def test_tokenize_lowercases_and_splits(self):
        self.assertEqual(tokenize("AI, Python 3!"), ["ai", "python", "3"])

    def test_search_ranks_relevant_chunk_first(self):
        results = search_chunks("machine learning models", self.chunks)
        self.assertTrue(results)
        self.assertEqual(results[0]["source"], "ml.md")

    def test_empty_query_returns_no_results(self):
        self.assertEqual(search_chunks("  ", self.chunks), [])

    def test_limit_is_respected(self):
        self.assertLessEqual(len(search_chunks("machine learning", self.chunks, limit=1)), 1)


if __name__ == "__main__":
    unittest.main()
