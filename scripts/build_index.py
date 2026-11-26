#!/usr/bin/env python3
"""Rebuild the skill tables in the root README and every category README.

Reads each skills/<category>/<skill>/README.md (title, tagline, level) and
writes the tables between the AUTO markers. Standard library only.

    python scripts/build_index.py           rewrite the tables
    python scripts/build_index.py --check   exit 1 if any table is out of date
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
RAW = "https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/"

CATEGORIES = {
    "coding": ("💻", "Coding", "blue"),
    "writing": ("✍️", "Writing", "green"),
    "learning": ("🎓", "Learning", "yellow"),
    "productivity": ("⚡", "Productivity", "orange"),
    "video-and-media": ("🎬", "Video & Media", "purple"),
    "business": ("💼", "Business", "teal"),
}
LEVEL_COLORS = {"Beginner": "brightgreen", "Intermediate": "orange", "Advanced": "red"}


def load_skills():
    found = []
    for readme in sorted(SKILLS.glob("*/*/README.md")):
        folder = readme.parent
        if not (folder / "SKILL.md").exists():
            continue
        text = readme.read_text(encoding="utf-8")
        h1 = re.search(r"^# (\S+) (.+)$", text, re.M)
        tag = re.search(r"^\*\*(.+)\*\*$", text, re.M)
        lvl = re.search(r"Level-(Beginner|Intermediate|Advanced)-", text)
        if not (h1 and tag and lvl):
            sys.exit(f"{readme.relative_to(ROOT)}: cannot read title, tagline or level badge")
        found.append({
            "category": folder.parent.name,
            "slug": folder.name,
            "emoji": h1.group(1),
            "title": h1.group(2).strip(),
            "tagline": tag.group(1).rstrip("."),
            "level": lvl.group(1),
            "raw": RAW + f"skills/{folder.parent.name}/{folder.name}/SKILL.md",
        })
    return found


def badge_level(level):
    return f"![{level}](https://img.shields.io/badge/{level}-{LEVEL_COLORS[level]})"


def category_table(items):
    if not items:
        return "| Skill | What it does | Level |\n|-------|--------------|:-----:|\n| _None yet_ | Be the first to add one | |"
    rows = ["| Skill | What it does | Level | Get it |", "|-------|--------------|:-----:|:------:|"]
    for s in items:
        rows.append(f"| {s['emoji']} **[{s['title']}]({s['slug']}/README.md)** | {s['tagline']} | {s['level']} | [📥 SKILL.md]({s['raw']}) |")
    return "\n".join(rows)


def root_table(items):
    rows = ["| Skill | Category | Level | Get it |", "|-------|----------|:-----:|:------:|"]
    for s in items:
        cat = CATEGORIES.get(s["category"], ("", s["category"], ""))[1]
        rows.append(f"| {s['emoji']} [{s['title']}](skills/{s['category']}/{s['slug']}/README.md) | {cat} | {badge_level(s['level'])} | [📥 SKILL.md]({s['raw']}) |")
    return "\n".join(rows)


def replace_block(text, name, body, path):
    start, end = f"<!-- {name}:START -->", f"<!-- {name}:END -->"
    if start not in text or end not in text:
        sys.exit(f"{path.relative_to(ROOT)}: missing {start} / {end} markers")
    head, rest = text.split(start, 1)
    _, tail = rest.split(end, 1)
    return f"{head}{start}\n{body}\n{end}{tail}"


def main():
    check = "--check" in sys.argv
    items = load_skills()
    outputs = {}

    root = ROOT / "README.md"
    text = replace_block(root.read_text(encoding="utf-8"), "SKILLS", root_table(items), root)
    text = re.sub(r"Starter%20skills-\d+-", f"Starter%20skills-{len(items)}-", text)
    outputs[root] = text

    for key, (_, _, color) in CATEGORIES.items():
        page = SKILLS / key / "README.md"
        if not page.exists():
            continue
        mine = [s for s in items if s["category"] == key]
        status = "Growing-brightgreen" if mine else "Open%20for%20contributions-lightgrey"
        badges = (f"![Skills](https://img.shields.io/badge/Skills-{len(mine)}-{color}?style=for-the-badge) "
                  f"![Status](https://img.shields.io/badge/Status-{status}?style=for-the-badge)")
        text = page.read_text(encoding="utf-8")
        text = replace_block(text, "BADGES", badges, page)
        text = replace_block(text, "SKILLS", category_table(mine), page)
        outputs[page] = text

    stale = [p for p, t in outputs.items() if p.read_text(encoding="utf-8") != t]
    if check:
        if stale:
            print("Out of date (run: python scripts/build_index.py):")
            for p in stale:
                print("  -", p.relative_to(ROOT))
            sys.exit(1)
        print(f"Index is up to date ({len(items)} skills).")
        return
    for p in stale:
        p.write_text(outputs[p], encoding="utf-8")
        print("updated", p.relative_to(ROOT))
    print(f"Done: {len(items)} skills indexed, {len(stale)} file(s) changed.")


if __name__ == "__main__":
    main()
