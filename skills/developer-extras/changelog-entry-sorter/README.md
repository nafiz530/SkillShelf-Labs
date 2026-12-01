<div align="center">

# 🗂️ Changelog Entry Sorter

**Sorts raw changes into clean changelog sections.**

![Category](https://img.shields.io/badge/Category-Developer%20Extras-3f3f46?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Intermediate-orange?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/changelog-entry-sorter/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/changelog-entry-sorter/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/developer-extras/changelog-entry-sorter/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Sorts raw commits, pull request titles and rough notes into clean changelog sections. It groups items under Added, Changed, Fixed and Removed, rewrites them in plain language, marks breaking changes and sets aside unclear items for review. It fits the Keep a Changelog style used for release notes and version updates.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/changelog-entry-sorter/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste your raw commits or change notes, with the version number if you have it. |

---

## 🧪 Example

**📨 Input**

```text
Version 2.4.0. Raw commits:
add csv export
fix crash when file is empty
bump lodash
rename --out to --output (old flag removed)
wip
typo in readme
drop node 14 support
```

**📬 Output**

```text
## 2.4.0
Added
- CSV export.
Changed
- BREAKING: Renamed the --out option to --output.
- Updated the lodash dependency.
Fixed
- Fixed a crash when the input file is empty.
Removed
- Removed the old --out option (use --output).
- Removed support for Node 14.
Needs Review
- "wip" has no clear meaning; ask the author.
- Skipped as internal: typo fix in readme.
Note: Dropping Node 14 may also be breaking; confirm and mark if so.
```

---

## 💡 Tips

- Include pull request titles for more context.
- Tell it who reads the changelog, users or developers.
- Check the Needs Review list before release.

---

## ⚠️ Limitations

- It only sees the text, not the code behind each change.
- It may misjudge whether a change is breaking.
- It does not publish or tag releases.

---

## 🔗 Related skills

- ✅ [Code Review Checklist Builder](../code-review-checklist-builder/README.md) — Builds a code review checklist for your stack and team
- 🧬 [API Versioning Strategy Advisor](../api-versioning-strategy-advisor/README.md) — Compares API versioning approaches and recommends one
- ⚙️ [Config File Explainer](../config-file-explainer/README.md) — Explains each setting in a config file and its risks

---

<div align="center">

[⬅️ Back to Developer Extras skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
