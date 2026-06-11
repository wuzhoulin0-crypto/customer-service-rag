.PHONY: setup check index demo eval api ui test clean

setup:
	python -m pip install --upgrade pip
	pip install -r requirements-py313.txt

check:
	python scripts/00_check_env.py

index:
	python scripts/01_build_index.py

demo:
	python scripts/02_run_demo.py

eval:
	python scripts/03_eval_retrieval.py

api:
	uvicorn app.fastapi_app:app --reload --port 8000

ui:
	streamlit run app/streamlit_app.py

test:
	pytest -q

clean:
	rm -rf indexes outputs/demo_results.json outputs/retrieval_eval_results.csv outputs/retrieval_summary.json outputs/traces/*.json
