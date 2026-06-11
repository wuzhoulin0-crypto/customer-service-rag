from __future__ import annotations

import sys
from pathlib import Path
from pydantic import BaseModel
from fastapi import FastAPI

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from customer_service_rag.pipeline import CustomerServiceRAG

app = FastAPI(title="Customer Service RAG API", version="0.1.0")
_rag: CustomerServiceRAG | None = None


class AskRequest(BaseModel):
    query: str


def get_rag() -> CustomerServiceRAG:
    global _rag
    if _rag is None:
        _rag = CustomerServiceRAG()
    return _rag


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/ask")
def ask(req: AskRequest):
    return get_rag().ask(req.query)
