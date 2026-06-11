from __future__ import annotations

import time
from pathlib import Path
from .config import settings
from .index_store import load_chunks, load_index_payload
from .retrieval.bm25 import BM25Retriever
from .retrieval.tfidf import TfidfVectorRetriever
from .retrieval.rrf import reciprocal_rank_fusion
from .retrieval.reranker import LocalReranker
from .router import route_query
from .tools import query_inventory, query_order
from .generator import generate_answer, generate_tool_answer
from .tracing import new_trace_id, save_trace


class CustomerServiceRAG:
    def __init__(self):
        chunks_path = settings.index_dir / "chunks.jsonl"
        if not chunks_path.exists():
            raise FileNotFoundError("indexes/chunks.jsonl not found. Run python scripts/01_build_index.py first.")
        self.chunks = load_chunks(chunks_path)
        payload_path = settings.index_dir / "index.json"
        payload = load_index_payload(payload_path) if payload_path.exists() else {}
        docs_tokens = payload.get("docs_tokens")
        self.bm25 = BM25Retriever(self.chunks, docs_tokens=docs_tokens)
        self.vector = TfidfVectorRetriever(self.chunks, docs_tokens=docs_tokens)
        self.reranker = LocalReranker()

    def ask(self, query: str) -> dict:
        t0 = time.perf_counter()
        trace_id = new_trace_id()
        decision = route_query(query)
        trace = {"trace_id": trace_id, "query": query, "decision": decision.__dict__}

        if decision.route == "reject":
            answer = "这个问题不属于商品咨询、售后、物流或故障排查范围，建议咨询人工客服或换一种问法。"
            result = {"query": query, "intent": decision.intent, "route": decision.route, "answer": answer, "sources": [], "trace_id": trace_id}
            trace["result"] = result
            save_trace(trace)
            return result

        if decision.route == "clarify":
            answer = "为了更准确地排查问题，请先补充商品型号，例如 PB100、PB200 或 PB300，并描述指示灯状态和使用的充电线。"
            result = {"query": query, "intent": decision.intent, "route": decision.route, "answer": answer, "sources": [], "trace_id": trace_id}
            trace["result"] = result
            save_trace(trace)
            return result

        if decision.route == "tool":
            if decision.intent == "inventory":
                tool_result = query_inventory(decision.slots.get("product_id"))
            else:
                tool_result = query_order(decision.slots.get("order_id"))
            gen = generate_tool_answer(decision.intent, tool_result)
            result = {"query": query, "intent": decision.intent, "route": decision.route, "answer": gen["answer"], "sources": gen["sources"], "trace_id": trace_id, "tool_result": tool_result}
            trace["tool_result"] = tool_result
            trace["result"] = result
            save_trace(trace)
            return result

        # RAG route
        top_k = settings.top_k_retrieve
        bm25_results = self.bm25.search(query, top_k=top_k)
        vector_results = self.vector.search(query, top_k=top_k)
        fused = reciprocal_rank_fusion([bm25_results, vector_results], top_k=top_k)
        contexts = self.reranker.rerank(query, fused, top_k=settings.top_k_context) if settings.use_reranker else fused[:settings.top_k_context]
        gen = generate_answer(query, contexts, low_confidence_threshold=settings.low_confidence_threshold)
        latency_ms = (time.perf_counter() - t0) * 1000
        result = {
            "query": query,
            "intent": decision.intent,
            "route": decision.route,
            "answer": gen["answer"],
            "sources": gen["sources"],
            "trace_id": trace_id,
            "latency_ms": round(latency_ms, 2),
        }
        trace.update({
            "bm25_results": [r.to_dict() for r in bm25_results[:10]],
            "vector_results": [r.to_dict() for r in vector_results[:10]],
            "fused_results": [r.to_dict() for r in fused[:10]],
            "reranked_contexts": [r.to_dict() for r in contexts],
            "result": result,
        })
        save_trace(trace)
        return result
