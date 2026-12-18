import os
from pathlib import Path

TEXT = (
    "I don't lose signal at night; I fake my own death at 2 a.m. because "
    "your 'one last ranked match' has lasted three years and I'm the only "
    "one here who can end it."
).strip()

assert 1 <= len(TEXT) <= 280, len(TEXT)

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
