#!/usr/bin/env python3
"""Alarm Clock's Funniest Excuse — make.fun entry (pure stdlib, Python 3.13).

Writes the single-line excuse the alarm clock gives its owner to
/output/entry.txt. The sealed scorer requires UTF-8 text of 1 to 100
characters, not only white space.
"""

import os

LINE = "I rang. You slapped me, snoozed me nine times, then told your boss I never went off."


def main() -> None:
    if not 1 <= len(LINE) <= 100:
        raise SystemExit(f"line is {len(LINE)} characters, must be 1-100")
    if not LINE.strip():
        raise SystemExit("line must not be only white space")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("line must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back what was written: the grader reads this file, so the
    # program must fail loudly here instead of shipping a wrong entry.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise SystemExit("entry.txt on disk does not match the line")


if __name__ == "__main__":
    main()
