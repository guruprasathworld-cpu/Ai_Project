"""A small TF-IDF-style search engine with cosine similarity."""
import math
import re
from collections import Counter


def tokenize(text: str) -> list[str]:
    """Convert text to lowercase alphanumeric word tokens."""
    return re.findall(r"[a-z0-9]+", text.lower())


def _vectorize(tokens: list[str], document_frequency: Counter, total_docs: int) -> dict[str, float]:
    counts = Counter(tokens)
    vector = {}
    for term, count in counts.items():
        tf = count / len(tokens) if tokens else 0.0
        idf = math.log((1 + total_docs) / (1 + document_frequency[term])) + 1
        vector[term] = tf * idf
    return vector


def _cosine_similarity(left: dict[str, float], right: dict[str, float]) -> float:
    common = left.keys() & right.keys()
    dot = sum(left[term] * right[term] for term in common)
    left_norm = math.sqrt(sum(value * value for value in left.values()))
    right_norm = math.sqrt(sum(value * value for value in right.values()))
    if left_norm == 0 or right_norm == 0:
        return 0.0
    return dot / (left_norm * right_norm)


def search_chunks(query: str, chunks: list[dict], limit: int = 5) -> list[dict]:
    """Return the most relevant chunks, highest score first."""
    if not query.strip() or not chunks or limit <= 0:
        return []
    tokenized_docs = [tokenize(item["text"]) for item in chunks]
    document_frequency = Counter()
    for tokens in tokenized_docs:
        document_frequency.update(set(tokens))
    query_vector = _vectorize(tokenize(query), document_frequency, len(chunks))
    results = []
    for item, tokens in zip(chunks, tokenized_docs):
        document_vector = _vectorize(tokens, document_frequency, len(chunks))
        score = _cosine_similarity(query_vector, document_vector)
        if score > 0:
            results.append({**item, "score": score})
    results.sort(key=lambda result: result["score"], reverse=True)
    return results[:limit]
