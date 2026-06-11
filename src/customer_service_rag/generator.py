from __future__ import annotations

from .schema import SearchResult


def generate_answer(query: str, contexts: list[SearchResult], low_confidence_threshold: float = 0.08) -> dict:
    if not contexts or contexts[0].score < low_confidence_threshold:
        return {
            "answer": "当前知识库未找到足够可靠的依据，建议补充商品型号、订单号或联系人工客服。",
            "sources": [],
            "grounded": False,
        }
    top = contexts[0]
    # Template generation: deterministic and safe for Python 3.13 demo.
    snippets = []
    for r in contexts[:3]:
        content = r.chunk.content.replace("\n", " ")
        # keep the first useful sentence-like segment to avoid overlong template answers
        part = content[:220].strip()
        snippets.append(part)
    answer = "根据知识库检索结果：" + "；".join(snippets)
    answer += "。回答已附引用来源，具体以商品详情页和平台售后规则为准。"
    sources = [
        {
            "chunk_id": r.chunk.chunk_id,
            "title": r.chunk.title,
            "source": r.chunk.source,
            "doc_type": r.chunk.doc_type,
            "product_id": r.chunk.product_id,
            "score": round(r.score, 4),
        }
        for r in contexts[:3]
    ]
    return {"answer": answer, "sources": sources, "grounded": True}


def generate_tool_answer(intent: str, tool_result: dict) -> dict:
    if not tool_result.get("ok"):
        return {"answer": tool_result.get("message", "工具调用失败，请稍后重试或转人工客服。"), "sources": [], "grounded": True}
    if intent == "inventory":
        status_map = {"in_stock": "有货", "low_stock": "库存较少", "out_of_stock": "暂时缺货"}
        answer = f"商品 {tool_result['product_id']} 当前状态：{status_map.get(tool_result['status'], tool_result['status'])}，库存数量约 {tool_result['stock']}，仓库：{tool_result['warehouse']}。"
    else:
        answer = f"订单 {tool_result['order_id']} 当前状态：{tool_result['latest']}。承运商：{tool_result.get('carrier') or '暂无'}，运单号：{tool_result.get('tracking_no') or '暂无'}。"
    return {"answer": answer, "sources": [{"source": "mock_api", "type": intent}], "grounded": True}
