"""Optional full backend placeholder.

Use this module when running under Python 3.10/3.11 with faiss-cpu and sentence-transformers installed.
It is not imported by default because many Windows + Python 3.13 setups do not have compatible wheels.
"""

from __future__ import annotations


class BGEFaissRetriever:
    def __init__(self, *args, **kwargs):
        try:
            import faiss  # noqa: F401
            from sentence_transformers import SentenceTransformer  # noqa: F401
        except Exception as exc:
            raise RuntimeError(
                "BGE + FAISS backend requires faiss-cpu and sentence-transformers. "
                "Recommended: Python 3.10/3.11."
            ) from exc
        raise NotImplementedError("Plug BGE-M3 embedding and FAISS indexing here for full ML backend.")
