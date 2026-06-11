from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from customer_service_rag.config import settings
from customer_service_rag.pipeline import CustomerServiceRAG

QUERIES = [
    "PB100 支持 20W 快充吗？",
    "PB200 可以带上飞机吗？",
    "PB100 充不进去电怎么办？",
    "PB300 现在有货吗？",
    "订单 OD100001 到哪里了？",
    "退货需要满足什么条件？",
    "今天天气怎么样？",
]


def main():
    rag = CustomerServiceRAG()
    results = []
    for q in QUERIES:
        res = rag.ask(q)
        results.append(res)
        print("\n" + "="*80)
        print("Q:", q)
        print("Intent:", res["intent"], "Route:", res["route"], "Trace:", res["trace_id"])
        print("A:", res["answer"])
        if res.get("sources"):
            print("Sources:")
            for s in res["sources"]:
                print(" -", s)
    settings.output_dir.mkdir(parents=True, exist_ok=True)
    out = settings.output_dir / "demo_results.json"
    out.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print("\nSaved demo results:", out)


if __name__ == "__main__":
    main()
