#!/usr/bin/env python3
"""Toddler negotiation: one broccoli, presidency last."""
from pathlib import Path

PARTS = ("I'll eat ONE broccoli if you read two stories, and in the ",
         "second, a boy eats nothing green and becomes president.")


def build_line():
    line = "".join(PARTS).strip()
    assert "ONE broccoli" in line
    assert line.endswith("president.")
    assert "\n" not in line
    assert len(line) <= 120, len(line)
    return line


def emit():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build_line(), encoding="utf-8")


if __name__ == "__main__":
    emit()
