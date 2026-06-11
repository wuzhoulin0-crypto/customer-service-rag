from __future__ import annotations

import json
from pathlib import Path
from .config import settings


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def query_inventory(product_id: str | None) -> dict:
    data = load_json(settings.data_dir / "mock_api" / "inventory.json")
    if not product_id:
        return {"ok": False, "message": "请提供商品型号，例如 PB100。"}
    obj = data.get(product_id.upper())
    if not obj:
        return {"ok": False, "message": f"未找到商品 {product_id} 的库存信息。"}
    return {"ok": True, "product_id": product_id.upper(), **obj}


def query_order(order_id: str | None) -> dict:
    data = load_json(settings.data_dir / "mock_api" / "orders.json")
    if not order_id:
        return {"ok": False, "message": "请提供订单号，例如 OD100001。"}
    obj = data.get(order_id.upper())
    if not obj:
        return {"ok": False, "message": f"未找到订单 {order_id} 的物流信息。"}
    return {"ok": True, "order_id": order_id.upper(), **obj}
