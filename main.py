#!/usr/bin/env python3
"""Grandma's Funniest One-Liner entry writer.

Writes the final one-line entry to entry.txt in MAKEFUN_OUTPUT_DIR
(falling back to /output), then reads it back and verifies it is
byte-identical and within the 1-120 character gate.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "I made your favorite soup. It's in the freezer labeled "
    "DO NOT TOUCH, which is how your uncle knows it's yours."
)


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"

    payload = ENTRY.encode("utf-8")
    entry_path.write_bytes(payload)

    # Read-back verification: bytes must match exactly.
    written = entry_path.read_bytes()
    if written != payload:
        print("error: entry.txt read-back mismatch", file=sys.stderr)
        return 1

    text = written.decode("utf-8")
    if "\n" in text or "\r" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 120:
        print(
            f"error: entry length {len(text)} outside gate 1-120",
            file=sys.stderr,
        )
        return 1

    print(f"wrote {entry_path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
