#!/usr/bin/env python3
"""The Worst Sentence in a Code Review.

Writes exactly one line (1-280 UTF-8 characters) to /output/entry.txt.
Deterministic, Python 3.13 stdlib only, no network, no input files.
"""

import os
from pathlib import Path

LINE = "The only thing this PR refactors is my confidence in our hiring process."

def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if not (1 <= len(text) <= 280):
        raise ValueError(f"line is {len(text)} chars, must be 1-280")
    if not text.strip():
        raise ValueError("line is only whitespace")
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    # Round-trip check: what landed on disk must be exactly the line above.
    written = (out_dir / "entry.txt").read_text(encoding="utf-8")
    if written != text:
        raise ValueError("entry.txt round-trip mismatch")

if __name__ == "__main__":
    main()
