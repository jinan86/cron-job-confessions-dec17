#!/usr/bin/env python3
"""Write the one-line cron-job confession entry to /output/entry.txt.

Cron confession: five asterisks turned "once a month" into every minute.
The apology itself is now on the same schedule: it repeats in 60 seconds.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry \u2014 I typed * * * * * for 'once a month,' so it ran "
    "1,440 times today. Even this apology repeats in 60 seconds."
)


def validate(entry: str) -> None:
    if not 1 <= len(entry) <= 140:
        raise ValueError("entry must be 1-140 characters")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in entry or "\r" in entry or "\t" in entry:
        raise ValueError("entry must be a single line without tabs")
    if entry != entry.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if entry.count("*") != 5:
        raise ValueError("entry must confess the five-asterisk crontab")
    if "1,440" not in entry:
        raise ValueError("entry must name the 1,440 extra runs")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
