<div align="center">

# ✅ Code Review Checklist Builder

**Builds a code review checklist for your stack and team.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/code-review-checklist-builder/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/code-review-checklist-builder/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/developer-extras/code-review-checklist-builder/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Builds a code review checklist for your language, framework and team. It turns past bugs and risks into short yes or no questions, adds stack-specific checks, and separates items that linters and CI should enforce. Use it to set up pull request templates, speed up reviews and onboard new reviewers.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/code-review-checklist-builder/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Tell it your stack, team size, review process and any recurring bugs. |

---

## 🧪 Example

**📨 Input**

```text
Stack: Python 3.12, FastAPI, Postgres, pytest. Team of 5, reviews by one approver. Past problems: slow queries from missing indexes, crashes from unhandled None, and secrets committed once. We use black and ruff in CI.
```

**📬 Output**

```text
Must Check:
- Does the change do what the ticket says, including edge cases?
- Are errors handled, and is the user shown a safe message?
- Is any secret, token or personal data logged or committed?
- Do new tests cover the main path and one failure?
Stack Checks: Can any value here be None, and is it handled? Does each new query filter on an indexed column, or is an index added in the migration? Are request models validated with Pydantic? Are database calls kept out of loops?
Team Habits: Reviews in 1 working day. Comment on code, not people. Mark comments as must fix or suggestion. Keep pull requests under 400 lines.
Automate Instead: Formatting (black), lint rules (ruff), a secret scanner in CI, type checking, and a test coverage gate. Reviewers skip these.
```

---

## 💡 Tips

- List the last three real bugs for a sharper checklist.
- Paste your lint rules so it avoids duplicates.
- Review the checklist every quarter.

---

## ⚠️ Limitations

- It cannot see your code base.
- A checklist does not replace tests or judgment.
- Items may need trimming for your team culture.

---

## 🔗 Related skills

- 📚 [Error Code Catalog Writer](../error-code-catalog-writer/README.md) — Writes a catalog of error codes with causes and fixes
- 🗂️ [Changelog Entry Sorter](../changelog-entry-sorter/README.md) — Sorts raw changes into clean changelog sections
- 🔍 [Developer Docs Audit Planner](../developer-docs-audit-planner/README.md) — Plans an audit of developer docs with tasks and success measures

---

<div align="center">

[⬅️ Back to Developer Extras skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
