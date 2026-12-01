#!/usr/bin/env python3
"""Scaffold a new skill folder with both files and the correct raw links.

    python scripts/new_skill.py <category> <skill-name> [--title "My Title"] [--level Beginner]

Creates skills/<category>/<skill-name>/ with SKILL.md and README.md where every
link (raw link, GitHub page, badge buttons) is already correct, so the one
mistake the validator most often catches cannot happen. Standard library only.
"""
import argparse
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
    "video-and-media": ("🎬", "Video %26 Media", "purple"),
    "business": ("💼", "Business", "teal"),
    "data-and-analytics": ("🗄️", "Data %26 Analytics", "0e7490"),
    "career": ("🎯", "Career %26 Job Hunt", "b45309"),
    "marketing-and-seo": ("📈", "Marketing %26 SEO", "d946ef"),
    "teaching": ("🏫", "Teaching %26 Education", "7c3aed"),
    "developer-extras": ("🧰", "Developer Extras", "3f3f46"),
    "creative-and-story": ("🎨", "Creative %26 Story", "e11d48"),
    "money-and-admin": ("💰", "Money %26 Admin", "ca8a04"),
    "health-and-lifestyle": ("🧘", "Health %26 Lifestyle", "059669"),
    "documents": ("📑", "Documents %26 Legal-Lite", "9a3412"),
    "localization": ("🌍", "Localization", "0ea5e9"),
    "devops-and-cloud": ("☁️", "DevOps %26 Cloud", "0369a1"),
    "security-and-privacy": ("🔐", "Security %26 Privacy", "b91c1c"),
    "ai-and-prompting": ("🤖", "AI %26 Prompting", "4f46e5"),
    "design-and-ux": ("🖌️", "Design %26 UX", "db2777"),
    "product-and-project": ("🧭", "Product %26 Project", "0f766e"),
    "support-and-sales": ("🤝", "Support %26 Sales", "ea580c"),
}
LEVELS = {"Beginner": "brightgreen", "Intermediate": "orange", "Advanced": "red"}
SLUG_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")

SKILL_TEMPLATE = """---
name: {slug}
description: One sentence saying what this skill does and when to use it. Use when the user ...
---

# {title}

## Role
You are a [role]. Your job is to [one clear job].

## Input
The user will give you: [what the user provides].
[State your defaults here: tone, length, format if not given.]

## If the input is unclear
- If [the one thing that changes the answer most] is missing, ask one short question before starting.
- If the user pastes only part of the material, work with what is there and note what missing context could change the result.
- If the user says "just do it", pick sensible defaults, say them, and mark guesses as `(check this)`.

## Steps
1. [First thing to do]
2. [Second thing to do]
3. [Third thing to do]

## Output format
Respond with:
- [Section or format 1]
- [Section or format 2]

## Example
**Input:** [a one-line real example]
**Output:** [the shape of a good answer, in one or two lines]

## Rules
- Use simple, plain language.
- Do not invent facts. Say so if you are unsure.
- Keep the answer under [N] words unless asked for more.
"""

README_TEMPLATE = """<div align="center">

# {emoji} {title}

**[One sentence: what this skill does and who it helps.]**

![Category](https://img.shields.io/badge/Category-{cat_name}-{cat_color}?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-{level}-{level_color}?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
{raw_link}
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)]({raw_link}) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)]({blob_link})

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

[Two or three sentences in plain language, rich in the words a user would search for.]

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`]({raw_link}) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** [what to paste or type] |

---

## 🧪 Example

**📨 Input**

```text
(paste a real input here)
```

**📬 Output**

```text
(paste the real output you got here)
```

---

## 💡 Tips

- Tip 1
- Tip 2

---

## ⚠️ Limitations

- What this skill is not good at

---

## 👤 Author

[@your-github-username](https://github.com/your-github-username)

---

## 🔗 Related skills

- [Emoji] [A related skill](../<another-skill>/README.md) — one line on when to use it instead
- [Emoji] [Another related skill](../../<category>/<skill>/README.md) — one line on when they pair up

---

<div align="center">

[⬅️ Back to {cat_plain} skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("category", help="one of: " + ", ".join(sorted(CATEGORIES)))
    ap.add_argument("skill_name", help="lowercase-with-hyphens, e.g. meeting-notes-cleaner")
    ap.add_argument("--title", default=None, help="display title, e.g. 'Meeting Notes Cleaner'")
    ap.add_argument("--level", default="Beginner", choices=sorted(LEVELS), help="difficulty badge (default Beginner)")
    args = ap.parse_args()

    if args.category not in CATEGORIES:
        sys.exit(f"unknown category '{args.category}'. pick one of: {', '.join(sorted(CATEGORIES))}")
    if not SLUG_RE.match(args.skill_name):
        sys.exit(f"'{args.skill_name}' is not a valid slug: use lowercase letters, digits and hyphens.")

    folder = SKILLS / args.category / args.skill_name
    if folder.exists():
        sys.exit(f"{folder.relative_to(ROOT)} already exists.")

    title = args.title or args.skill_name.replace("-", " ").title()
    emoji, cat_name, cat_color = CATEGORIES[args.category]
    cat_plain = cat_name.replace(" %26 ", " & ")
    raw_link = RAW + f"skills/{args.category}/{args.skill_name}/SKILL.md"
    blob_link = f"https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/{args.category}/{args.skill_name}/SKILL.md"
    level_color = LEVELS[args.level]

    folder.mkdir(parents=True)
    (folder / "SKILL.md").write_text(
        SKILL_TEMPLATE.format(slug=args.skill_name, title=title), encoding="utf-8"
    )
    (folder / "README.md").write_text(
        README_TEMPLATE.format(
            emoji=emoji, title=title, cat_name=cat_name, cat_color=cat_color, cat_plain=cat_plain,
            level=args.level, level_color=level_color, raw_link=raw_link, blob_link=blob_link,
        ),
        encoding="utf-8",
    )

    rel = folder.relative_to(ROOT)
    print(f"Created {rel}/SKILL.md and {rel}/README.md (level: {args.level}).")
    print("\nNext steps:")
    print(f"  1. Fill in both files in {rel} (the raw links are already correct).")
    print("  2. Test it on a real example and paste the real output into the README.")
    print("  3. python scripts/validate_skills.py   # check")
    print("  4. python scripts/build_index.py        # update tables, catalog.json and the gallery site")


if __name__ == "__main__":
    main()
