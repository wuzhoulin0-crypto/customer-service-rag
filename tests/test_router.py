from customer_service_rag.router import route_query


def test_router_inventory():
    d = route_query("PB300 现在有货吗")
    assert d.route == "tool"
    assert d.intent == "inventory"


def test_router_logistics():
    d = route_query("订单 OD100001 到哪里了")
    assert d.route == "tool"
    assert d.intent == "logistics"
