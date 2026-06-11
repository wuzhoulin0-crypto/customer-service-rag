from __future__ import annotations

import csv
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from customer_service_rag.config import settings
from customer_service_rag.pipeline import CustomerServiceRAG
from customer_service_rag.metrics import hit_at_k, reciprocal_rank, summarize


def read_eval_rows(path: Path):
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        yield from csv.DictReader(f)


def main():
    rag = CustomerServiceRAG()
    rows = []
    for item in read_eval_rows(settings.data_dir / "eval" / "eval_questions.csv"):
        q = item["query"]
        expected = item["expected_chunk_keyword"]
        t0 = time.perf_counter()
        # for retrieval eval, run internal retrievers via pipeline trace by ask()
        res = rag.ask(q)
        latency = (time.perf_counter() - t0) * 1000
        trace_path = settings.output_dir / "traces" / f"{res['trace_id']}.json"
        trace = json.loads(trace_path.read_text(encoding="utf-8")) if trace_path.exists() else {}
        contexts = [x.get("content", "") + " " + x.get("title", "") for x in trace.get("reranked_contexts", [])]
        row = {
            "query": q,
            "intent": item.get("intent", ""),
            "expected_keyword": expected,
            "hit@5": hit_at_k(contexts, expected, k=5),
            "mrr": reciprocal_rank(contexts, expected),
            "latency_ms": round(latency, 2),
            "trace_id": res["trace_id"],
        }
        rows.append(row)
    settings.output_dir.mkdir(parents=True, exist_ok=True)
    csv_path = settings.output_dir / "retrieval_eval_results.csv"
    with csv_path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    summary = summarize(rows)
    summary_path = settings.output_dir / "retrieval_summary.json"
    summary_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    print("Saved:", csv_path)
    print("Saved:", summary_path)


if __name__ == "__main__":
    main()
