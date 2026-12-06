#!/usr/bin/env python3
"""AI Agents or Humans: One Line - Who Earns More by 2027?

Writes the entry line to entry.txt in MAKEFUN_OUTPUT_DIR (or /output).
"""

import os

ENTRY = "By 2027 the agents earn more — their invoice reads '8,760 hours at $4 an hour, zero sick days,' and the only human left on payroll is the one who signs it."


def main():
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError("entry line outside the 1-280 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
