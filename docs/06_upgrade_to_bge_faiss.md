# 升级到 BGE-M3 + FAISS + BGE-Reranker

## 为什么默认不是 BGE/FAISS？

你当前电脑是 Python 3.13。很多深度学习生态依赖如 torch、sentence-transformers、faiss-cpu 在 Windows + Python 3.13 上可能出现二进制 wheel 不兼容或安装困难。因此本仓库默认提供 Python 3.13 可运行后端，保证你能直接跑出项目效果。

## 推荐升级环境

```text
Python 3.10 或 3.11
```

## 安装完整版依赖

```bash
python -m venv .venv-full
.venv-full\Scripts\activate
pip install -r requirements-full-py310.txt
```

## 升级点

- `TfidfVectorRetriever` 替换为 `BGE-M3 Embedding + FAISS`
- `LocalReranker` 替换为 `BGE-Reranker`
- `template generation` 替换为 OpenAI-compatible LLM API

## 简历书写提醒

如果你没有完成升级，请简历写：

```text
BM25 + 向量检索 + RRF + Rerank
```

如果你完成升级并能跑通，再写：

```text
BGE-M3 + FAISS + BGE-Reranker
```
