# StudyBuddy AI — Local Knowledge Assistant

A beginner-friendly, local-first Python project for searching your own Markdown and text notes.

StudyBuddy does not send notes to a cloud service and needs no API key. It uses SQLite, TF-IDF-style term weighting, and cosine similarity to retrieve relevant passages. It retrieves evidence; it does not generate answers.

## Requirements
- Python 3.10+
- No third-party packages

## Quick start
Run these commands from this project folder:

    python app.py ingest sample_notes
    python app.py search "What is machine learning?"

To index your own notes, place .md or .txt files in my_notes/:

    python app.py ingest my_notes
    python app.py search "Explain neural networks"

The local database is stored at data/studybuddy.db.

## Tests
    python -m unittest discover -s tests -v

## Folder structure
- app.py — command-line interface
- studybuddy/knowledge_base.py — text ingestion and SQLite storage
- studybuddy/retriever.py — tokenization, TF-IDF-style weighting, cosine similarity
- sample_notes/ — example learning notes
- my_notes/ — put your own notes here; contents are git-ignored
- data/ — local database; contents are git-ignored
- tests/ — automated tests
- .gitignore — excludes local/private files

## How it works
1. Ingestion scans a folder for Markdown and text files.
2. Chunking splits each file into non-empty paragraphs.
3. Storage saves passages and source paths in SQLite.
4. Indexing calculates term weights for each passage.
5. Search compares the query vector with passage vectors using cosine similarity.
6. Results display matching passages and source filenames.

## Key concepts
- Corpus: the collection of text documents being searched.
- Chunk: a smaller passage from a document.
- Token: a normalized word used for matching.
- TF-IDF: weights terms based on their frequency in a passage and rarity across the corpus.
- Cosine similarity: compares vector direction; higher scores indicate stronger textual similarity.
- SQLite: a lightweight database stored in a local file.

## Privacy and limitations
Notes and the search database stay on your computer. The application has no network code and requires no API key. Do not commit confidential or personal notes to a public repository. The gitignore excludes the local database and user notes.

This is a retrieval tool, not a generative chatbot. It cannot know facts that are not present in the indexed notes, and search quality depends on the wording of your notes and query.

## Learning exercises
1. Change the number of results returned.
2. Add a command to list indexed source files.
3. Compare paragraph chunking with fixed-length chunking.
4. Add PDF text extraction after learning how to install Python packages.
5. Build a simple web interface.
6. Later, connect a language model to summarize retrieved passages. Keep API keys in environment variables and never commit secrets.

## Troubleshooting
- If no results appear, run the ingest command again and check file extensions.
- On Windows, use py instead of python if needed.
- To rebuild the database during experiments, delete data/studybuddy.db and ingest your notes again.
