#!/usr/bin/env python3
"""Houseplant's One-Line Complaint: write the plant's text to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Day seven without water. I've stopped leaning toward the light. "
    "I've started leaning toward your bed."
)


def main() -> None:
    text = LINE + "\n"
    assert 1 <= len(text) <= 160, len(text)
    assert text.strip(), "entry must not be only whitespace"
    assert text.count("\n") == 1 and text.endswith("\n"), "exactly one line"
    assert LINE in text

    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    if not output_dir.exists():
        output_dir.mkdir(parents=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
