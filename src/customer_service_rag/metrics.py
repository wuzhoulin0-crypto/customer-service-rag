from __future__ import annotations

from statistics import mean


def hit_at_k(results: list[str], expected_keyword: str, k: int = 5) -> int:
    expected = expected_keyword.lower()
    return int(any(expected in r.lower() for r in results[:k]))


def reciprocal_rank(results: list[str], expected_keyword: str) -> float:
    expected = expected_keyword.lower()
    for i, r in enumerate(results, 1):
        if expected in r.lower():
            return 1.0 / i
    return 0.0


def percentile(values: list[float], p: float) -> float:
    if not values:
        return 0.0
    vals = sorted(values)
    idx = min(len(vals) - 1, max(0, int(round((p / 100) * (len(vals) - 1)))))
    return vals[idx]


def summarize(rows: list[dict]) -> dict:
    return {
        "num_queries": len(rows),
        "hit@5": round(mean([r["hit@5"] for r in rows]) if rows else 0, 4),
        "mrr": round(mean([r["mrr"] for r in rows]) if rows else 0, 4),
        "avg_latency_ms": round(mean([r["latency_ms"] for r in rows]) if rows else 0, 2),
        "p95_latency_ms": round(percentile([r["latency_ms"] for r in rows], 95), 2),
    }
