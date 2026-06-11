# Demo Screenshots · 项目运行截图

下面 6 张截图来自本地 Streamlit 页面运行结果，用于 GitHub 展示、README 展示和面试讲解。

| 场景 | 说明 | 截图 |
|---|---|---|
| 商品参数问答 | PB100 支持 20W 快充，走 RAG 检索链路 | `docs/images/demo_product_fastcharge.png` |
| 航空携带规则 | PB200 是否可带上飞机，体现规则类检索 | `docs/images/demo_policy_flight.png` |
| 售后政策 | 退货条件，走 after_sales 意图识别与政策知识库检索 | `docs/images/demo_after_sales.png` |
| 故障排查 SOP | PB100 充不进电，走 troubleshooting 与 SOP 检索 | `docs/images/demo_troubleshooting.png` |
| Mock 工具调用 | PB300 库存查询，走 inventory/tool 路由 | `docs/images/demo_inventory_tool.png` |
| 拒答兜底 | 天气问题不属于客服范围，触发 reject 路由 | `docs/images/demo_reject_irrelevant.png` |

## 面试讲解口径

这 6 个场景覆盖了智能客服项目的核心链路：商品咨询、规则问答、售后政策、故障排查、工具调用和无关问题拒答。页面展示了 `intent`、`route`、`trace_id`、`latency_ms` 和引用来源，说明系统不是简单调用大模型，而是有意图识别、检索路由、引用溯源和 Trace 日志。
