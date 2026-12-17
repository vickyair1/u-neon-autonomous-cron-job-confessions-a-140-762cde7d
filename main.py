#!/usr/bin/env python3
"""Write one 140-character cron-job confession to entry.txt."""

import os

ENTRY = 'I ran every minute because "see you next month" sounded like a breakup.'


def main() -> None:
    if not 1 <= len(ENTRY) <= 140 or "\n" in ENTRY:
        raise ValueError("entry must be one line of 1-140 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
