"""Synchronize the shared renderer and extra sheets before packaging each skill."""
from pathlib import Path

root = Path(__file__).resolve().parent
for name in ("scripts/report.py", "assets/pages.html"):
    shared = (root / "ai-quit" / name).read_bytes()
    for edition in ("ai-praise", "ai-roast"):
        (root / edition / name).write_bytes(shared)
