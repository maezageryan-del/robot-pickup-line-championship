#!/usr/bin/env python3
"""The Robot Pickup Line Championship — one line, a robot vacuum's pickup.

Writes the entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Deterministic: same bytes on every run, no network, no input read.
"""

import os

LINE = "I'm a robot vacuum \u2014 I was programmed to cover every inch of this floor, but I keep circling back to you. My map calls it an error. I call it home."
# "I call it home" is the punchline and the last word on purpose: the line
# must end on warmth, not on the technical word "error".


def main() -> None:
    # The gate wants 1-200 characters of real text: fail loudly, never write
    # a blank or over-long file.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError("entry line fails the 1-200 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
