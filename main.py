"""Entry: the funniest one-line text from your alarm clock (make.fun).

Drops the judged line into $MAKEFUN_OUTPUT_DIR/entry.txt; /output is the
grader sandbox default, matching the text-judge harness layout.
"""
import os
from pathlib import Path

# One line: the alarm's weary devotion across nine snoozes.
LINE = "You pressed snooze nine times. I respected it. At press four I stopped believing in you, and I kept going anyway. That is love."

outdir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
outdir.mkdir(parents=True, exist_ok=True)
target = outdir / "entry.txt"
target.write_text(LINE, encoding="utf-8")
