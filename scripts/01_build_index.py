from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from customer_service_rag.config import settings
from customer_service_rag.data_loader import load_all_chunks
from customer_service_rag.index_store import build_index_payload, save_chunks, save_index_payload


def main():
    settings.index_dir.mkdir(parents=True, exist_ok=True)
    chunks = load_all_chunks(settings.data_dir)
    save_chunks(chunks, settings.index_dir / "chunks.jsonl")
    payload = build_index_payload(chunks)
    save_index_payload(payload, settings.index_dir / "index.json")
    print(f"Built index with {len(chunks)} chunks")
    print(f"Saved: {settings.index_dir / 'chunks.jsonl'}")
    print(f"Saved: {settings.index_dir / 'index.json'}")


if __name__ == "__main__":
    main()
