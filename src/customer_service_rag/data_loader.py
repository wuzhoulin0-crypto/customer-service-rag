from __future__ import annotations

import json
from pathlib import Path
from .schema import Chunk
from .text_utils import clean_text


def _chunk_paragraphs(text: str, max_chars: int = 420) -> list[str]:
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
    chunks: list[str] = []
    buf = ""
    for p in paragraphs:
        if len(buf) + len(p) + 2 <= max_chars:
            buf = (buf + "\n\n" + p).strip()
        else:
            if buf:
                chunks.append(buf)
            if len(p) > max_chars:
                for i in range(0, len(p), max_chars):
                    chunks.append(p[i:i+max_chars])
                buf = ""
            else:
                buf = p
    if buf:
        chunks.append(buf)
    return chunks


def load_products(data_dir: Path) -> list[Chunk]:
    path = data_dir / "products.json"
    products = json.loads(path.read_text(encoding="utf-8"))
    chunks: list[Chunk] = []
    for p in products:
        content = f"商品名称：{p['name']}\n型号：{p['model']}\n品牌：{p['brand']}\n类目：{p['category']}\n价格：{p.get('price','')}元\n"
        for k, v in p.items():
            if k not in {"name","model","brand","category","price"}:
                content += f"{k}：{v}\n"
        chunks.append(Chunk(
            chunk_id=f"product_{p['product_id']}",
            content=clean_text(content),
            source="data/products.json",
            doc_type="product",
            product_id=p["product_id"],
            title=f"{p['name']} 商品详情",
            metadata=p,
        ))
    return chunks


def load_faq(data_dir: Path) -> list[Chunk]:
    path = data_dir / "faq.jsonl"
    chunks: list[Chunk] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        obj = json.loads(line)
        content = f"问题：{obj['question']}\n答案：{obj['answer']}\n标签：{'、'.join(obj.get('tags', []))}"
        chunks.append(Chunk(
            chunk_id=obj["id"],
            content=clean_text(content),
            source="data/faq.jsonl",
            doc_type="faq",
            product_id=obj.get("product_id", "ALL"),
            title=obj["question"],
            metadata=obj,
        ))
    return chunks


def load_markdown_chunks(path: Path, doc_type: str) -> list[Chunk]:
    text = clean_text(path.read_text(encoding="utf-8"))
    chunks: list[Chunk] = []
    parts = _chunk_paragraphs(text)
    title = path.stem
    for idx, content in enumerate(parts):
        chunks.append(Chunk(
            chunk_id=f"{doc_type}_{path.stem}_{idx:03d}",
            content=content,
            source=str(path.relative_to(path.parents[2] if len(path.parents)>2 else path.parent)),
            doc_type=doc_type,
            product_id="ALL",
            title=title,
            metadata={"file": str(path)},
        ))
    return chunks


def load_all_chunks(data_dir: Path) -> list[Chunk]:
    chunks: list[Chunk] = []
    chunks.extend(load_products(data_dir))
    chunks.extend(load_faq(data_dir))
    for md in (data_dir / "policies").glob("*.md"):
        chunks.extend(load_markdown_chunks(md, "policy"))
    for md in (data_dir / "sop").glob("*.md"):
        chunks.extend(load_markdown_chunks(md, "sop"))
    return chunks
