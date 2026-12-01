#!/usr/bin/env python3
"""Release Notes From Real Life — make.fun entry (program/v1).

Writes one brutally honest changelog line (1-160 chars) for an everyday
habit / minor life bug to /output/entry.txt. Stdlib only, deterministic:
the same line on every run, exit 0.
"""

import os

LINE = (
    "v2.0.1 — Removed 'quick 5-minute nap' (BUG-0317): users kept waking up "
    "3 hours later, in the dark, unsure what year it is."
)


def main() -> int:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, must be 1-160"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
