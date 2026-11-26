#!/usr/bin/env python3
"""Check that every SKILL.md stays a healthy size.

Skills are instructions, not books: a SKILL.md that grows too big stops being
read by the model properly and stops being maintained by anyone. This check
fails the build over the hard limits and warns over the soft ones.

Hard limits (fail):  more than 500 lines, or more than 30,000 characters.
Soft limits (warn):  more than 200 lines, or more than 12,000 characters.

    python scripts/check_sizes.py           check all skills
    python scripts/check_sizes.py --strict   treat warnings as failures
Standard library only.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HARD_LINES, HARD_BYTES = 500, 30_000
SOFT_LINES, SOFT_BYTES = 200, 12_000


def main():
    strict = "--strict" in sys.argv
    failed = warned = count = 0
    for skill_md in sorted((ROOT / "skills").glob("*/*/SKILL.md")):
        count += 1
        text = skill_md.read_text(encoding="utf-8")
        lines = text.count("\n")
        size = len(text.encode("utf-8"))
        rel = skill_md.relative_to(ROOT)
        problems = []
        if lines > HARD_LINES:
            problems.append(f"{lines} lines (hard limit {HARD_LINES})")
        if size > HARD_BYTES:
            problems.append(f"{size:,} bytes (hard limit {HARD_BYTES:,})")
        warns = []
        if lines > SOFT_LINES:
            warns.append(f"{lines} lines (soft limit {SOFT_LINES})")
        if size > SOFT_BYTES:
            warns.append(f"{size:,} bytes (soft limit {SOFT_BYTES:,})")
        if problems or (strict and warns):
            failed += 1
        elif warns:
            warned += 1
        for p in problems:
            print(f"FAIL {rel}: {p}")
        for w in warns:
            print(f"WARN {rel}: {w}")

    print(f"\n{count} SKILL.md file(s) checked: {failed} failed, {warned} warned.")
    if failed:
        sys.exit(1)
    if strict and warned:
        print("Failing because --strict was set and warnings exist.")
        sys.exit(1)


if __name__ == "__main__":
    main()
