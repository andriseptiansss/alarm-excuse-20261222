#!/usr/bin/env python3
"""Funniest excuse for sleeping through your alarm.

Writes one line (1-140 characters) to
<MAKEFUN_OUTPUT_DIR>/entry.txt (default /output/entry.txt).
"""
import os
from pathlib import Path

LINE = (
    "i snoozed my 6:45 alarm in my dream and woke up at 9:12 "
    "genuinely thinking i'd handled it"
)


def main() -> None:
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        raise SystemExit(f"line is {len(LINE)} chars, gate is 1-140")
    if "\n" in LINE:
        raise SystemExit("entry has to stay one line")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
