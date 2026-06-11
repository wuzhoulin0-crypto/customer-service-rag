from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import os

ROOT = Path(__file__).resolve().parents[2]


def _load_dotenv(path: Path) -> None:
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        os.environ.setdefault(k.strip(), v.strip())


_load_dotenv(ROOT / ".env")


@dataclass(frozen=True)
class Settings:
    root: Path = ROOT
    data_dir: Path = ROOT / "data"
    index_dir: Path = ROOT / "indexes"
    output_dir: Path = ROOT / "outputs"
    backend: str = os.getenv("RAG_BACKEND", "local_py313")
    use_reranker: bool = os.getenv("USE_RERANKER", "true").lower() == "true"
    top_k_retrieve: int = int(os.getenv("TOP_K_RETRIEVE", "20"))
    top_k_context: int = int(os.getenv("TOP_K_CONTEXT", "5"))
    low_confidence_threshold: float = float(os.getenv("LOW_CONFIDENCE_THRESHOLD", "0.08"))


settings = Settings()
