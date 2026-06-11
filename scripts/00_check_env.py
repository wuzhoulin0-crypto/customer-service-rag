from __future__ import annotations

import importlib.util
import platform
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

print("Python:", sys.version)
print("Platform:", platform.platform())
print("Project root:", ROOT)

required_files = [
    "data/products.json",
    "data/faq.jsonl",
    "data/policies/after_sales.md",
    "data/sop/troubleshooting.md",
]
for f in required_files:
    print("OK" if (ROOT / f).exists() else "MISSING", f)

for pkg in ["fastapi", "streamlit", "uvicorn", "pydantic"]:
    print(("OK" if importlib.util.find_spec(pkg) else "OPTIONAL-MISSING"), pkg)

print("Environment check finished.")
