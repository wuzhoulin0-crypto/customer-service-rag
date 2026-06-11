from __future__ import annotations

import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARTIFACTS = ROOT / "github_artifacts"


def main():
    ARTIFACTS.mkdir(exist_ok=True)
    for name in ["README.md", "docs/02_resume_bullets.md", "docs/04_interview_qna_rag.md"]:
        src = ROOT / name
        if src.exists():
            dst = ARTIFACTS / src.name
            shutil.copy2(src, dst)
            print("Copied", dst)
    print("Put demo screenshots into docs/images/ before pushing to GitHub.")

if __name__ == "__main__":
    main()
