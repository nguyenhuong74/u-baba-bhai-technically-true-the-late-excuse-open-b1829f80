#!/usr/bin/env python3
"""Write one technically true excuse for being late to /output/entry.txt.

The joke rests on a measured fact: the average intrinsic human circadian
period is about 24.18 hours (roughly 24 hours 11 minutes), slightly longer
than a solar day. Left to its own devices, the body clock drifts late.
"""

import os
import sys
import unicodedata

OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "Sorry I'm late: the average human body clock runs 24 hours "
    "11 minutes a day, so I'm not undisciplined—I'm on factory settings."
)


def validate(line: str) -> None:
    """Raise ValueError unless line satisfies the entry gate."""
    if not 1 <= len(line) <= 180:
        raise ValueError(f"line must be 1-180 characters, got {len(line)}")
    if line != line.strip():
        raise ValueError("line must not have leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    # Reject C0/C1 controls and other non-printable Unicode categories
    # (format/zero-width marks, unassigned code points, surrogates) so the
    # written file is exactly the one visible line the judge reads.
    if any(unicodedata.category(ch) in {"Cc", "Cf", "Cn", "Cs"} for ch in line):
        raise ValueError("line must not contain control characters")


def main() -> int:
    validate(LINE)
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
