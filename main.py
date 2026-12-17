#!/usr/bin/env python3
"""Cron Job Confessions: a 140-character one-line excuse.

Writes exactly one line to entry.txt in $MAKEFUN_OUTPUT_DIR
(or /output when the variable is unset).
"""

import os
from pathlib import Path

LINE = (
    "Sorry, my monthly cron ran every minute instead\u2014consider this "
    "apology episode 1 of 43,200, now streaming all month."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
