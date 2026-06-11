# 系统架构说明

## 核心链路

```text
用户问题
→ Query Router（意图识别、槽位抽取）
→ RAG / Tool / Clarify / Reject
→ BM25 关键词召回
→ TF-IDF Vector 向量召回
→ RRF 融合排序
→ Local Reranker 二阶段精排
→ Citation-grounded Answer
→ Trace & Evaluation
```

## 模块解释

### 多源知识库构建

数据包括商品详情、FAQ、售后政策、故障 SOP。每个 chunk 绑定 `chunk_id`、`source`、`doc_type`、`product_id`、`title` 等元数据，用于引用溯源和检索过滤。

### 混合检索

- BM25：解决商品型号、参数、英文缩写、售后条款等精确匹配问题。
- Vector Retriever：解决用户口语化表达和文档表达不同的问题。
- RRF：融合两个检索器的排序，避免分数尺度不一致。

### 二阶段重排

默认 Python 3.13 版使用 Local Reranker，综合基础召回分、关键词覆盖、商品型号匹配、文档类型信号。后续可替换为 BGE-Reranker。

### Agentic Query Router

- `product_info` / `after_sales` / `troubleshooting`：RAG 知识库检索。
- `inventory` / `logistics`：Mock 工具调用。
- 缺少商品型号的故障问题：多轮澄清。
- 无关问题：拒答。
