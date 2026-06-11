from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import Any


@dataclass
class Chunk:
    chunk_id: str
    content: str
    source: str
    doc_type: str
    product_id: str = "ALL"
    title: str = ""
    metadata: dict[str, Any] | None = None

    def to_dict(self) -> dict[str, Any]:
        d = asdict(self)
        d["metadata"] = d.get("metadata") or {}
        return d

    @staticmethod
    def from_dict(d: dict[str, Any]) -> "Chunk":
        return Chunk(
            chunk_id=d["chunk_id"],
            content=d["content"],
            source=d["source"],
            doc_type=d.get("doc_type", "general"),
            product_id=d.get("product_id", "ALL"),
            title=d.get("title", ""),
            metadata=d.get("metadata") or {},
        )


@dataclass
class SearchResult:
    chunk: Chunk
    score: float
    rank: int
    retriever: str
    extra: dict[str, Any] | None = None

    def to_dict(self) -> dict[str, Any]:
        return {
            "chunk_id": self.chunk.chunk_id,
            "score": self.score,
            "rank": self.rank,
            "retriever": self.retriever,
            "title": self.chunk.title,
            "source": self.chunk.source,
            "doc_type": self.chunk.doc_type,
            "product_id": self.chunk.product_id,
            "content": self.chunk.content[:500],
            "extra": self.extra or {},
        }
