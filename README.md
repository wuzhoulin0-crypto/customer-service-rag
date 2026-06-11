# Customer Service RAG · 电商智能客服问答系统

> Python 3.13 可直接运行的 GitHub 标准项目仓库。项目模拟电商客服场景，实现商品咨询、售后政策、物流查询、故障排查等问题的 RAG 问答链路，并包含检索评估、Trace 日志、Bad Case 分析、FastAPI/Streamlit Demo 与面试材料。

## 项目亮点

- **多源知识库构建**：商品详情、FAQ、售后政策、故障 SOP、Mock 库存/订单数据。
- **Hybrid Retrieval**：BM25 关键词召回 + TF-IDF 语义向量召回 + RRF 融合排序。
- **Rerank 精排**：默认使用 Python 3.13 兼容的启发式 Cross-Feature Reranker；可选升级 BGE-Reranker。
- **Agentic Query Router**：商品/售后走 RAG，库存/物流走工具调用，故障排查走多轮澄清。
- **Citation-grounded Generation**：回答绑定引用来源，低置信度拒答。
- **Evaluation & Trace**：Hit@5、MRR、Context Precision、P95 延迟、Bad Case 日志。
- **GitHub 仓库标准结构**：CI、Dockerfile、Makefile、docs、tests、scripts、outputs 全部补齐。

> 说明：为了保证你当前的 **Python 3.13** 可以直接跑通，默认实现使用纯 Python 检索后端，不依赖 torch/faiss/sentence-transformers。项目同时预留 `requirements-full-py310.txt` 和 `optional_backends/`，后续可在 Python 3.10/3.11 环境升级为 BGE-M3 + FAISS + BGE-Reranker。

## 目录结构

```text
customer-service-rag-github-py313/
├── app/                         # FastAPI / Streamlit Demo
├── data/                        # 商品、FAQ、售后、SOP、评估集、Mock API 数据
├── docs/                        # 架构、简历写法、面试问答、GitHub 上传指南
├── outputs/                     # 示例输出、评估报告、Trace、Bad Case
├── scripts/                     # 构建索引、运行 Demo、评估脚本
├── src/customer_service_rag/     # 核心代码包
├── tests/                       # 基础单元测试
├── .github/workflows/ci.yml      # GitHub Actions
├── Dockerfile
├── Makefile
├── pyproject.toml
├── requirements-py313.txt
└── requirements-full-py310.txt
```

## 1. Python 3.13 快速运行

### Windows CMD

```bash
cd customer-service-rag-github-py313
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements-py313.txt
copy .env.example .env
python scripts/00_check_env.py
python scripts/01_build_index.py
python scripts/02_run_demo.py
python scripts/03_eval_retrieval.py
```

### PowerShell

```powershell
cd customer-service-rag-github-py313
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements-py313.txt
Copy-Item .env.example .env
python scripts/00_check_env.py
python scripts/01_build_index.py
python scripts/02_run_demo.py
python scripts/03_eval_retrieval.py
```

如果 PowerShell 激活虚拟环境失败：

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
.\.venv\Scripts\Activate.ps1
```

## 2. 启动页面与接口

### Streamlit 页面

```bash
streamlit run app/streamlit_app.py
```

打开浏览器输入问题：

```text
PB100 支持 20W 快充吗？
PB200 可以带上飞机吗？
退货需要满足什么条件？
订单 OD100001 到哪里了？
PB100 充不进去电怎么办？
```

### FastAPI 接口

```bash
uvicorn app.fastapi_app:app --reload --port 8000
```

浏览器访问：

```text
http://127.0.0.1:8000/docs
```

请求示例：

```json
{
  "query": "PB100 支持 20W 快充吗？"
}
```

## 3. 运行后会生成什么

```text
indexes/chunks.jsonl                 # 文档 chunk
indexes/index.json                    # BM25 / TF-IDF 索引
outputs/demo_results.json             # Demo 输出
outputs/retrieval_eval_results.csv    # 检索评估明细
outputs/retrieval_summary.json        # 指标汇总
outputs/traces/*.json                 # 每次 query 的完整 Trace
outputs/bad_cases.md                  # Bad Case 说明
```

## 4. 技术链路

```text
用户问题
→ Query Router 意图识别
→ RAG 检索 / Mock 工具调用 / 多轮澄清 / 拒答
→ BM25 关键词召回
→ TF-IDF 向量召回
→ RRF 融合排序
→ Rerank 二阶段精排
→ 引用约束生成
→ 返回答案 + 引用来源 + Trace ID
```


## Demo Screenshots · 本地运行截图

### 1. 商品参数问答：PB100 支持 20W 快充

![Product Fastcharge](docs/images/demo_product_fastcharge.png)

### 2. 航空携带规则：PB200 可以带上飞机吗

![Flight Policy](docs/images/demo_policy_flight.png)

### 3. 售后政策：退货条件

![After Sales](docs/images/demo_after_sales.png)

### 4. 故障排查：PB100 充不进电

![Troubleshooting](docs/images/demo_troubleshooting.png)

### 5. 工具调用：PB300 库存查询

![Inventory Tool](docs/images/demo_inventory_tool.png)

### 6. 拒答兜底：天气问题

![Reject Irrelevant](docs/images/demo_reject_irrelevant.png)

## Evaluation Results · 检索评估结果

本地评估集覆盖商品咨询、售后政策、故障排查、工具调用和无关问题拒答场景。一次本地运行结果如下：

| Metric | Value |
|---|---:|
| Number of Queries | 10 |
| Hit@5 | 0.70 |
| MRR | 0.70 |
| Avg Latency | 2.20 ms |
| P95 Latency | 4.35 ms |

更多结果见：

```text
outputs/retrieval_eval_results.csv
outputs/retrieval_summary.json
outputs/traces/
```

## 5. 简历写法

详见：

```text
docs/02_resume_bullets.md
```

推荐项目名：

```text
智能客服问答系统
```

推荐一句话：

> 基于电商客服场景构建智能问答系统，设计“混合检索 + 二阶段重排 + Query Router + 引用溯源”的 RAG 流程，支持商品咨询、售后政策、物流查询和故障排查等典型客服问题。

## 6. Python 3.13 与完整版 BGE/FAISS 的关系

当前仓库默认是 **Python 3.13 可跑版**，面向 GitHub 展示和 HR 演示。  
如果你要严格升级到简历里的 BGE-M3 + FAISS + BGE-Reranker，可以参考：

```text
docs/06_upgrade_to_bge_faiss.md
requirements-full-py310.txt
src/customer_service_rag/optional_backends/
```

建议升级环境使用 Python 3.10/3.11，因为 torch / sentence-transformers / faiss 在 Windows + Python 3.13 上的二进制兼容性经常比较麻烦。

## 7. 项目定位

这是个人学习项目 / AI 应用实践项目 / RAG 客服系统 Demo，不建议描述为“企业线上系统”。面试时可以说：

> 项目不是生产线上系统，但我按照真实电商客服业务链路设计了知识库构建、混合检索、工具调用、引用溯源、评估和 Bad Case 分析，重点体现我对 RAG 应用开发完整流程的掌握。
