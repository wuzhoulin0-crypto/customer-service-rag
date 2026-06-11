# GitHub 上传完整流程

## 1. 新建 GitHub 仓库

仓库名建议：

```text
customer-service-rag
```

不要勾选初始化 README，因为项目里已经有 README。

## 2. 本地初始化

```bash
cd customer-service-rag-github-py313
git init
git add .
git commit -m "init customer service rag project"
```

## 3. 绑定远程仓库

替换成你自己的 GitHub 用户名：

```bash
git remote add origin https://github.com/你的用户名/customer-service-rag.git
git branch -M main
git push -u origin main
```

## 4. 上传前检查

不要上传：

```text
.env
.venv/
models/
*.bin
*.safetensors
真实 API Key
真实用户数据
```

可以上传：

```text
.env.example
README.md
src/
app/
scripts/
data/sample
outputs/sample
```

## 5. README 展示建议

补充 2-3 张截图：

```text
docs/images/streamlit_demo.png
docs/images/fastapi_docs.png
docs/images/eval_summary.png
```

然后在 README 插入：

```markdown
![Streamlit Demo](docs/images/streamlit_demo.png)
```
