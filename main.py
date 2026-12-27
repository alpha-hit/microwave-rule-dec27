#!/usr/bin/env python3
"""One Polite Rule for the Office Microwave.

Free make.fun bounty
u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816
($2.04, entry_fee null verified 2026-12-27, closes
2026-12-28T08:05:00Z). Brief: one short, clean, everyday-funny,
ultra-polite rule to tape onto a shared office microwave.
program/v1 harness: main.py at the repository root writes the
line to /output/entry.txt.

WIN METHOD — three original candidates drafted fresh in-session:

A. "With deepest respect: if your salmon needs reheating, please
   give the floor a two-minute evacuation warning and use a lid."
   (122 chars) CHOSEN: the most ultra-polite formal opening, the
   instantly recognised reheated-fish offence, and a concrete,
   actionable procedure (evacuation warning + lid) that reads
   exactly like a real taped sign — specific, fresh, tight.

B. "Kindly note: this microwave remembers every uncovered curry,
   so please use a lid, wipe the splatter, and spare us the
   archaeology." (130 chars) Rejected: 'archaeology' is a fresh
   twist, but it asks for two chores and lands softer than A.

C. "With gratitude: please cover your lunch, stop the timer at
   0:01 like a hero, and never let Tuesday's tuna become
   Wednesday's atmosphere." (136 chars) Rejected: specific and
   warm, but three rules in one line dilutes the single-rule
   punch the brief asks for.
"""

import os
import sys

LINE = (
    "With deepest respect: if your salmon needs reheating, please give "
    "the floor a two-minute evacuation warning and use a lid."
)
MAX_CHARS = 140


def check(line):
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 140 characters")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if len(line) != 122:
        raise ValueError("pinned length changed")


def write_entry(line):
    check(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        path = "entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    with open(path, encoding="utf-8") as fh:
        if fh.read() != line + "\n":
            raise IOError("entry.txt read-back mismatch")
    return path


def main():
    write_entry(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
