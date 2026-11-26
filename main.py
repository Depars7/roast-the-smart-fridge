#!/usr/bin/env python3
"""Roast the Smart Fridge: write one roast line to /output/entry.txt.

Stdlib-only. No network, no subprocess, no Pillow.
Honours MAKEFUN_OUTPUT_DIR when set, otherwise writes to /output.
The line is written exactly as-is: one line, no trailing newline.
"""

import os
import sys

LINE = (
    "My robot vacuum mapped my whole house in one day, "
    "then got stuck under the sofa and beeped for help "
    "like a tourist who lost its tour group."
)


def validate(line):
    """Mirror the sealed gate: 1-160 chars, one line, not only whitespace."""
    if not line or line.strip() == "":
        raise SystemExit("refusing to write an empty roast line")
    if "\n" in line or "\r" in line:
        raise SystemExit("refusing to write a multi-line roast line")
    if len(line) > 160:
        raise SystemExit("refusing to write a roast line over 160 characters")


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and verify byte-exact: what the grader reads must be LINE.
    with open(path, "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        raise SystemExit("verification failed: entry.txt does not match LINE")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    sys.stdout.write("wrote %d characters to %s\n" % (len(LINE), path))


if __name__ == "__main__":
    main()
