"""Entry: one comedy line, make.fun competition entry."""
import os
from pathlib import Path
LINE = """You pressed snooze nine times. I respected it. I want you to know that at press four, I stopped believing in you, and I kept going anyway. That is love."""
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
