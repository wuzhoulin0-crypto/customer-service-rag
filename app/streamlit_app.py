from __future__ import annotations

import sys
from pathlib import Path
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from customer_service_rag.pipeline import CustomerServiceRAG

st.set_page_config(page_title="智能客服问答系统", layout="wide")
st.title("智能客服问答系统 · Customer Service RAG")
st.caption("BM25 + TF-IDF Vector + RRF + Rerank + Query Router + Citation")

@st.cache_resource
def load_rag():
    return CustomerServiceRAG()

rag = load_rag()
examples = [
    "PB100 支持 20W 快充吗？",
    "PB200 可以带上飞机吗？",
    "退货需要满足什么条件？",
    "订单 OD100001 到哪里了？",
    "PB300 现在有货吗？",
    "PB100 充不进去电怎么办？",
]
query = st.text_input("请输入客服问题", value=examples[0])
if st.button("提交问题"):
    res = rag.ask(query)
    st.subheader("回答")
    st.write(res["answer"])
    st.write({"intent": res["intent"], "route": res["route"], "trace_id": res["trace_id"], "latency_ms": res.get("latency_ms")})
    st.subheader("引用来源")
    st.json(res.get("sources", []))
