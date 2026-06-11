from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from customer_service_rag.data_loader import load_all_chunks
from customer_service_rag.retrieval.bm25 import BM25Retriever


def test_bm25_retrieves_fastcharge():
    chunks = load_all_chunks(ROOT / "data")
    r = BM25Retriever(chunks).search("PB100 支持快充吗", top_k=3)
    assert r
    assert any("快充" in x.chunk.content for x in r)
