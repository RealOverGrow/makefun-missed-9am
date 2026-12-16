#!/usr/bin/env python3
"""Missed 9 AM call excuse: Priya's old link, an empty room, twelve loyal minutes.

Writes exactly one line to $OUTPUT_DIR/entry.txt (default /output).
Nothing else is written anywhere; the repo tree may be read-only.
"""
import os

ENTRY = (
    "Sorry — Priya's old link, 8:59: I updated an empty room "
    "and stayed 12 minutes in case you were all muted."
)


def main() -> None:
    # Gate: /output/entry.txt is UTF-8 text of 1 to 120 characters,
    # not only white space.
    assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars, gate is 1-120"
    assert ENTRY.strip() and "\n" not in ENTRY
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
