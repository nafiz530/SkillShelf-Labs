#!/usr/bin/env python3
"""Check every skill folder for the things the quality rules require.

For each skills/<category>/<skill>/ it checks:
  - the folder name is lowercase-with-hyphens and the category is known
  - SKILL.md starts with front matter whose `name` matches the folder
    and whose `description` is present
  - README.md has the "Get this skill" section with the exact raw link
    for this skill, a Level badge, and an example
Standard library only. Exit code 1 if anything fails.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
RAW = "https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/"
KEY_LINE = "Download the `SKILL.md` file and add it in the chat"
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def front_matter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    data = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            v = v.strip()
            if v.startswith('"') and v.endswith('"'):
                try:
                    v = json.loads(v)
                except ValueError:
                    pass
            data[k.strip()] = v
    return data


def check_skill(folder):
    errors = []
    rel = folder.relative_to(ROOT).as_posix()
    cat = folder.parent.name
    if not NAME_RE.match(folder.name):
        errors.append("folder name must be lowercase letters, numbers and hyphens")

    skill_md, readme = folder / "SKILL.md", folder / "README.md"
    for f in (skill_md, readme):
        if not f.exists():
            errors.append(f"missing {f.name}")
    if errors:
        return errors

    fm = front_matter(skill_md.read_text(encoding="utf-8"))
    if fm is None:
        errors.append("SKILL.md must start with --- front matter")
    else:
        if fm.get("name") != folder.name:
            errors.append(f"SKILL.md name is '{fm.get('name')}', expected '{folder.name}'")
        if not fm.get("description"):
            errors.append("SKILL.md needs a description")
        elif len(fm["description"]) > 1024:
            errors.append("SKILL.md description is longer than 1024 characters")

    text = readme.read_text(encoding="utf-8")
    expected = f"{RAW}{rel}/SKILL.md"
    if KEY_LINE not in text:
        errors.append("README is missing the 'Download the SKILL.md file and add it in the chat' line")
    if expected not in text:
        errors.append(f"README must contain this raw link: {expected}")
    wrong = {u for u in re.findall(r"https://raw\.githubusercontent\.com/[^\s)`]+SKILL\.md", text)} - {expected}
    if wrong:
        errors.append("README has a raw link for a different skill: " + ", ".join(sorted(wrong)))
    if not re.search(r"Level-(Beginner|Intermediate|Advanced)-", text):
        errors.append("README needs a Level badge (Beginner, Intermediate or Advanced)")
    if "## 🧪 Example" not in text:
        errors.append("README needs an '## 🧪 Example' section")
    return errors


def main():
    known = {
        "coding", "writing", "learning", "productivity", "video-and-media", "business",
        "data-and-analytics", "career", "marketing-and-seo", "teaching",
        "developer-extras", "creative-and-story", "money-and-admin",
        "health-and-lifestyle", "documents", "localization",
        "devops-and-cloud", "security-and-privacy", "ai-and-prompting", "design-and-ux",
        "product-and-project", "support-and-sales",
    }
    failed, count = 0, 0
    for cat in sorted(p for p in SKILLS.iterdir() if p.is_dir()):
        if cat.name not in known:
            print(f"FAIL skills/{cat.name}: unknown category folder")
            failed += 1
        for folder in sorted(p for p in cat.iterdir() if p.is_dir()):
            count += 1
            errs = check_skill(folder)
            if errs:
                failed += 1
                print(f"FAIL {folder.relative_to(ROOT).as_posix()}")
                for e in errs:
                    print(f"     - {e}")
            else:
                print(f"ok   {folder.relative_to(ROOT).as_posix()}")
    print(f"\n{count} skill(s) checked, {failed} problem(s).")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
