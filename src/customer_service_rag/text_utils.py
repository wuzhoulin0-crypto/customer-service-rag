from __future__ import annotations

import math
import re
from collections import Counter

CJK_RE = re.compile(r"[\u4e00-\u9fff]")
TOKEN_RE = re.compile(r"[A-Za-z0-9_\-]+|[\u4e00-\u9fff]")

STOPWORDS = set("的 了 和 是 在 对 于 与 及 或 一个 一种 这个 那个 可以 是否 怎么 什么 如果 需要 支持".split())


def clean_text(text: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def tokenize(text: str) -> list[str]:
    tokens = []
    for m in TOKEN_RE.finditer(text.lower()):
        tok = m.group(0).strip()
        if not tok or tok in STOPWORDS:
            continue
        tokens.append(tok)
    return tokens


def cosine(a: dict[str, float], b: dict[str, float]) -> float:
    if not a or not b:
        return 0.0
    common = set(a).intersection(b)
    dot = sum(a[t] * b[t] for t in common)
    na = math.sqrt(sum(v*v for v in a.values()))
    nb = math.sqrt(sum(v*v for v in b.values()))
    if na == 0 or nb == 0:
        return 0.0
    return dot / (na * nb)


def term_counter(text: str) -> Counter:
    return Counter(tokenize(text))
