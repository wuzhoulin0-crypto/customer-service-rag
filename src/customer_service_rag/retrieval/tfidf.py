from __future__ import annotations

import math
from collections import Counter
from ..schema import Chunk, SearchResult
from ..text_utils import tokenize, cosine


class TfidfVectorRetriever:
    """Python 3.13 friendly vector retriever.

    It mimics embedding retrieval with sparse TF-IDF vectors so that the project can run
    without torch/faiss on Python 3.13. The API is intentionally similar to dense vector
    retrievers, making it easy to replace with BGE-M3 + FAISS later.
    """

    def __init__(self, chunks: list[Chunk], docs_tokens: list[list[str]] | None = None):
        self.chunks = chunks
        self.docs_tokens = docs_tokens or [tokenize(c.content + " " + c.title + " " + c.product_id) for c in chunks]
        self.N = len(chunks)
        self.df: dict[str, int] = {}
        for toks in self.docs_tokens:
            for t in set(toks):
                self.df[t] = self.df.get(t, 0) + 1
        self.doc_vecs = [self._vectorize_tokens(toks) for toks in self.docs_tokens]

    def _idf(self, term: str) -> float:
        return math.log((self.N + 1) / (self.df.get(term, 0) + 1)) + 1

    def _vectorize_tokens(self, toks: list[str]) -> dict[str, float]:
        c = Counter(toks)
        total = sum(c.values()) or 1
        return {t: (tf / total) * self._idf(t) for t, tf in c.items()}

    def _vectorize(self, text: str) -> dict[str, float]:
        return self._vectorize_tokens(tokenize(text))

    def search(self, query: str, top_k: int = 20) -> list[SearchResult]:
        qv = self._vectorize(query)
        scores = []
        for i, dv in enumerate(self.doc_vecs):
            s = cosine(qv, dv)
            if s > 0:
                scores.append((i, s))
        scores.sort(key=lambda x: x[1], reverse=True)
        return [SearchResult(self.chunks[i], score=s, rank=r+1, retriever="tfidf_vector") for r, (i, s) in enumerate(scores[:top_k])]
