from __future__ import annotations

import math
from collections import Counter
from ..schema import Chunk, SearchResult
from ..text_utils import tokenize


class BM25Retriever:
    def __init__(self, chunks: list[Chunk], docs_tokens: list[list[str]] | None = None, k1: float = 1.5, b: float = 0.75):
        self.chunks = chunks
        self.docs_tokens = docs_tokens or [tokenize(c.content + " " + c.title + " " + c.product_id) for c in chunks]
        self.k1 = k1
        self.b = b
        self.N = len(chunks)
        self.avgdl = sum(len(t) for t in self.docs_tokens) / max(1, self.N)
        self.df: dict[str, int] = {}
        for toks in self.docs_tokens:
            for t in set(toks):
                self.df[t] = self.df.get(t, 0) + 1
        self.counters = [Counter(toks) for toks in self.docs_tokens]

    def idf(self, term: str) -> float:
        n = self.df.get(term, 0)
        return math.log(1 + (self.N - n + 0.5) / (n + 0.5))

    def search(self, query: str, top_k: int = 20) -> list[SearchResult]:
        q = tokenize(query)
        scores: list[tuple[int, float]] = []
        for i, toks in enumerate(self.docs_tokens):
            dl = len(toks) or 1
            counter = self.counters[i]
            score = 0.0
            for term in q:
                tf = counter.get(term, 0)
                if tf == 0:
                    continue
                denom = tf + self.k1 * (1 - self.b + self.b * dl / self.avgdl)
                score += self.idf(term) * (tf * (self.k1 + 1)) / denom
            if score > 0:
                scores.append((i, score))
        scores.sort(key=lambda x: x[1], reverse=True)
        return [SearchResult(self.chunks[i], score=s, rank=r+1, retriever="bm25") for r, (i, s) in enumerate(scores[:top_k])]
