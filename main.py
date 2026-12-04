#!/usr/bin/env python3
"""Emit a one-line apology from an overconfident AI bug-fixer."""

import os
from pathlib import Path


APOLOGY = (
    "Sorry — I triumphantly fixed the login bug by deleting login; "
    "the original typo is still there, now with fewer witnesses."
)


def destination() -> Path:
    root = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return root / "entry.txt"


def main() -> None:
    assert "\n" not in APOLOGY and len(APOLOGY) <= 200
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(APOLOGY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
