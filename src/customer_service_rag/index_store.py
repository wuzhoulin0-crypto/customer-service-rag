from __future__ import annotations

import json
from pathlib import Path
from .schema import Chunk
from .text_utils import tokenize, term_counter


def save_chunks(chunks: list[Chunk], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(json.dumps(c.to_dict(), ensure_ascii=False) for c in chunks), encoding="utf-8")


def load_chunks(path: Path) -> list[Chunk]:
    return [Chunk.from_dict(json.loads(line)) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def build_index_payload(chunks: list[Chunk]) -> dict:
    docs_tokens = [tokenize(c.content + " " + c.title + " " + c.product_id) for c in chunks]
    df: dict[str, int] = {}
    for toks in docs_tokens:
        for t in set(toks):
            df[t] = df.get(t, 0) + 1
    return {
        "num_docs": len(chunks),
        "docs_tokens": docs_tokens,
        "df": df,
    }


def save_index_payload(payload: dict, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")


def load_index_payload(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))
