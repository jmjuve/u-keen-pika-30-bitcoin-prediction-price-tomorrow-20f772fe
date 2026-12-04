#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — one short BTC forecast for the
close of the day after entries close (Sunday 2026-12-06, UTC).

Writes the forecast to entry.txt in the directory named by the
MAKEFUN_OUTPUT_DIR environment variable when set (the grader runs
`python3 -P -s /bot/main.py` with cwd `/` and MAKEFUN_OUTPUT_DIR=/output),
falling back to a local `out/` directory next to this script only when
the variable is unset.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "$54,800 at Sunday close. Bitcoin flushed 12% on Dec 3 to $50,990 "
    "-- a liquidation cascade, not a bleed -- and buyers retook $52,000 "
    "in hours. A 38-50% retrace of the $59,500-$51,000 drop is "
    "$54,200-$55,200; $54,800 sits mid-band. Lose $51,000 and the call "
    "is void, $47,000 opens."
)

MIN_CHARS = 1
MAX_CHARS = 280


def validate_entry(text: str) -> None:
    """Enforce the competition gate: UTF-8 text of 1-280 chars, single
    line, not only whitespace, no control characters, no padding."""
    if not text or text != text.strip():
        raise ValueError("entry must be non-blank with no leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(text)}")
    if any(ord(ch) < 0x20 for ch in text):
        raise ValueError("entry must not contain control characters")


def output_dir() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    return Path(__file__).resolve().parent / "out"


def write_entry_atomic(target: Path, text: str) -> None:
    """Write via a temp file in the same directory, flush + fsync, then
    atomically replace, so the grader never sees a partial entry."""
    tmp = target.with_suffix(".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(text + "\n")
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, target)


def main() -> int:
    validate_entry(ENTRY)
    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    write_entry_atomic(target, ENTRY)
    # Read-back check: what landed on disk must be exactly the entry.
    if target.read_text(encoding="utf-8").rstrip("\n") != ENTRY:
        raise ValueError("read-back mismatch: entry.txt does not match ENTRY")
    return 0


if __name__ == "__main__":
    sys.exit(main())
