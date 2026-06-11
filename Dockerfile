FROM python:3.13-slim
WORKDIR /app
COPY requirements-py313.txt .
RUN pip install --no-cache-dir -U pip && pip install --no-cache-dir -r requirements-py313.txt
COPY . .
RUN python scripts/01_build_index.py
EXPOSE 8000 8501
CMD ["uvicorn", "app.fastapi_app:app", "--host", "0.0.0.0", "--port", "8000"]
