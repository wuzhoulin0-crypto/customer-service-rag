from __future__ import annotations

from ..schema import SearchResult
from ..text_utils import tokenize


class LocalReranker:
    """A deterministic reranker that combines token overlap, product id match and doc type signals.

    In interviews, you can explain it as the Python 3.13-compatible local reranker.
    The project is designed so this module can be replaced by BGE-Reranker in the
    optional full backend.
    """

    def rerank(self, query: str, results: list[SearchResult], top_k: int = 5) -> list[SearchResult]:
        q_tokens = set(tokenize(query))
        reranked = []
        for r in results:
            c_tokens = set(tokenize(r.chunk.content + " " + r.chunk.title + " " + r.chunk.product_id))
            overlap = len(q_tokens & c_tokens) / max(1, len(q_tokens))
            product_bonus = 0.08 if r.chunk.product_id != "ALL" and r.chunk.product_id.lower() in query.lower() else 0.0
            doc_bonus = 0.16 if any(x in query for x in ["退", "保修", "售后", "质量问题", "换货"]) and r.chunk.doc_type == "policy" else 0.0
            doc_bonus += 0.18 if any(x in query for x in ["故障", "充不", "异常", "慢", "无法充", "充电慢"]) and r.chunk.doc_type == "sop" else 0.0
            score = 0.65 * r.score + 0.30 * overlap + product_bonus + doc_bonus
            reranked.append(SearchResult(r.chunk, score=score, rank=0, retriever="local_reranker", extra={"base": r.to_dict(), "overlap": overlap}))
        reranked.sort(key=lambda x: x.score, reverse=True)
        final = reranked[:top_k]
        for i, r in enumerate(final, 1):
            r.rank = i
        return final
