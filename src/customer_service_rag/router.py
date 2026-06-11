from __future__ import annotations

import re
from dataclasses import dataclass


@dataclass
class RouteDecision:
    intent: str
    route: str
    slots: dict[str, str]
    reason: str


PRODUCT_RE = re.compile(r"\b(PB\d{3}|EA\d{3})\b", re.I)
ORDER_RE = re.compile(r"\b(OD\d{6})\b", re.I)


def extract_slots(query: str) -> dict[str, str]:
    slots: dict[str, str] = {}
    m = PRODUCT_RE.search(query)
    if m:
        slots["product_id"] = m.group(1).upper()
    m = ORDER_RE.search(query)
    if m:
        slots["order_id"] = m.group(1).upper()
    return slots


def route_query(query: str) -> RouteDecision:
    q = query.lower()
    slots = extract_slots(query)
    if any(x in query for x in ["订单", "物流", "快递", "到哪", "发货", "签收"]):
        return RouteDecision("logistics", "tool", slots, "物流/订单类问题需要调用业务接口")
    if any(x in query for x in ["库存", "有货", "缺货", "现货"]):
        return RouteDecision("inventory", "tool", slots, "库存类问题需要调用库存接口")
    if any(x in query for x in ["充不进去", "无法充", "故障", "异常", "指示灯", "充电慢"]):
        if "product_id" not in slots:
            return RouteDecision("troubleshooting", "clarify", slots, "故障排查缺少商品型号，需要多轮澄清")
        return RouteDecision("troubleshooting", "rag", slots, "故障排查类问题走 SOP 知识库")
    if any(x in query for x in ["退", "换", "保修", "售后", "运费", "质量问题"]):
        return RouteDecision("after_sales", "rag", slots, "售后政策走知识库检索")
    if any(x in query for x in ["天气", "股票", "写论文", "唱歌"]):
        return RouteDecision("irrelevant", "reject", slots, "非客服相关问题")
    return RouteDecision("product_info", "rag", slots, "商品咨询默认走知识库检索")
