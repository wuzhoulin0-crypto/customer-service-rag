# 项目交付说明

这个压缩包已经整理成 GitHub 标准仓库形式，可以直接上传 GitHub。

## 已包含内容

- Python 3.13 可运行代码
- Streamlit 网页 Demo
- FastAPI 接口
- 商品、FAQ、售后、SOP、Mock API 数据
- BM25 + TF-IDF Vector + RRF + Rerank 检索链路
- Query Router：RAG / Tool / Reject 路由
- Trace 日志与 Bad Case 分析
- 检索评估结果：Hit@5、MRR、Latency
- 6 张本地运行截图：`docs/images/`
- GitHub 上传指南：`docs/05_github_upload_guide.md`
- 简历写法：`docs/02_resume_bullets.md`
- 面试问答：`docs/04_interview_qna_rag.md`

## 推荐上传前执行

```bash
python scripts/00_check_env.py
python scripts/01_build_index.py
python scripts/02_run_demo.py
python scripts/03_eval_retrieval.py
streamlit run app/streamlit_app.py
```

## GitHub 仓库名建议

```text
customer-service-rag
```

## 简历项目名建议

```text
智能客服问答系统
```

## 项目定位

这是个人学习项目 / AI 应用实践项目 / RAG 客服系统 Demo。建议不要描述为“企业线上系统”或“生产级系统”。
