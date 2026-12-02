#!/usr/bin/env python3
"""Deep audit: checks every skill against the skill-writing standard.

Goes beyond scripts/validate_skills.py: verifies that each description is a
proper trigger (what it does + when to use it), that all standard sections
exist, that the example is real input and output, and that descriptions are
not near-duplicates of each other.

    python scripts/deep_audit.py            print a report
    python scripts/deep_audit.py --check    exit 1 if anything fails (for CI)

Standard library only.
"""
import re
import sys
from collections import Counter
from difflib import SequenceMatcher
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"

SECTIONS = ["Role", "Input", "If the input is unclear", "Steps", "Output format", "Example", "Rules"]
TRIGGER_RE = re.compile(r"\buse\s+(when|for|if|at|after|before)\b")


def split_frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.DOTALL)
    if not m:
        return {}, text
    fm, body = {}, m.group(2)
    for line in m.group(1).split("\n"):
        if ":" in line:
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
    return fm, body


def audit_skill(path):
    issues = []
    name = path.name
    text = (path / "SKILL.md").read_text(encoding="utf-8")
    fm, body = split_frontmatter(text)
    desc = fm.get("description", "").strip().strip('"').strip("'")

    if fm.get("name", "") != name:
        issues.append("frontmatter name does not match the folder")
    if not desc:
        issues.append("missing description")
    else:
        if len(desc) > 1024:
            issues.append(f"description is {len(desc)} chars (over 1024)")
        if not TRIGGER_RE.search(desc.lower()):
            issues.append("description has no 'Use when/for/at' trigger")
        if not re.match(r"^[A-Z]", desc):
            issues.append("description does not start with a capital letter")

    for sec in SECTIONS:
        if not re.search(rf"^#+\s*{re.escape(sec)}", body, re.MULTILINE | re.IGNORECASE):
            issues.append(f"missing section: {sec}")

    ex = re.search(r"^#+\s*Example\s*$([\s\S]*?)(?=^#+\s|\Z)", body, re.MULTILINE | re.IGNORECASE)
    if ex:
        extext = ex.group(1).strip()
        if len(extext) < 60:
            issues.append(f"example is too thin ({len(extext)} chars)")
        if not re.search(r"\*\*Input|\*\*Output|Input:|Output:", extext):
            issues.append("example shows no input/output pair")

    rules = re.search(r"^#+\s*Rules\s*$([\s\S]*?)\Z", body, re.MULTILINE | re.IGNORECASE)
    if rules and len(rules.group(1).strip()) < 50:
        issues.append("rules section is too thin")

    readme = path / "README.md"
    if readme.exists():
        rt = readme.read_text(encoding="utf-8")
        if "raw.githubusercontent.com" not in rt:
            issues.append("README lacks the raw SKILL.md link")
        if len(rt) < 400:
            issues.append(f"README is too short ({len(rt)} chars)")
    else:
        issues.append("README.md is missing")

    return issues, desc


def main():
    strict = "--check" in sys.argv
    problems = {}
    firsts = []
    total = 0
    for catdir in sorted(SKILLS.iterdir()):
        if not catdir.is_dir():
            continue
        for sdir in sorted(catdir.iterdir()):
            if not (sdir / "SKILL.md").exists():
                continue
            total += 1
            issues, desc = audit_skill(sdir)
            if issues:
                problems[f"{catdir.name}/{sdir.name}"] = issues
            first = re.split(r"(?<=[.!?])\s", desc)[0].lower() if desc else ""
            firsts.append((f"{catdir.name}/{sdir.name}", first))

    dupes = []
    for i in range(len(firsts)):
        for j in range(i + 1, len(firsts)):
            a, b = firsts[i][1], firsts[j][1]
            if len(a) > 25 and len(b) > 25 and SequenceMatcher(None, a, b).ratio() > 0.82:
                dupes.append((firsts[i][0], firsts[j][0]))

    print(f"Deep audit: {total} skills checked")
    print(f"Skills with issues: {len(problems)}")
    counter = Counter(i for issues in problems.values() for i in issues)
    for k, v in counter.most_common():
        print(f"  {v:4d}  {k}")
    if dupes:
        print(f"Near-duplicate description pairs: {len(dupes)}")
        for a, b in dupes:
            print(f"  {a}  <->  {b}")

    if strict and (problems or dupes):
        sys.exit(1)
    print("Deep audit passed." if not (problems or dupes) else "Deep audit found problems.")


if __name__ == "__main__":
    main()
