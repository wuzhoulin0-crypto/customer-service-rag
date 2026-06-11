from __future__ import annotations

from ..schema import SearchResult


def reciprocal_rank_fusion(result_lists: list[list[SearchResult]], k: int = 60, top_k: int = 20) -> list[SearchResult]:
    by_id: dict[str, SearchResult] = {}
    scores: dict[str, float] = {}
    sources: dict[str, list[str]] = {}
    for results in result_lists:
        for r in results:
            cid = r.chunk.chunk_id
            by_id[cid] = r
            scores[cid] = scores.get(cid, 0.0) + 1.0 / (k + r.rank)
            sources.setdefault(cid, []).append(r.retriever)
    ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)[:top_k]
    fused: list[SearchResult] = []
    for rank, (cid, score) in enumerate(ranked, 1):
        base = by_id[cid]
        fused.append(SearchResult(base.chunk, score=score, rank=rank, retriever="rrf", extra={"sources": sources.get(cid, [])}))
    return fused
