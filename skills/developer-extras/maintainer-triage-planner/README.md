<div align="center">

# 🗂️ Maintainer Triage Planner

**Plans how an open-source maintainer triages issues and pull requests.**

![Category](https://img.shields.io/badge/Category-Developer%20Extras-3f3f46?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Advanced-red?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/maintainer-triage-planner/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/maintainer-triage-planner/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/developer-extras/maintainer-triage-planner/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Describe your project, backlog size and weekly hours, and get a triage plan that fits your time. It proposes labels, a weekly budget, a handling order and short reply templates for common cases. It helps open-source maintainers manage GitHub issues, pull requests and burnout.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/maintainer-triage-planner/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Type your backlog size, hours per week and the project type. |

---

## 🧪 Example

**📨 Input**

```text
Solo maintainer. 120 open issues, 15 open pull requests, 5 hours per week, no labels. Many issues lack details.
```

**📬 Output**

```text
Weekly Budget (5 hours): 1 h triage new items, 2 h review pull requests, 1.5 h fix bugs, 0.5 h close stale items.
Label Scheme: type (bug, feature, question), status (needs-info, ready, blocked), priority (high, normal).
Triage Order:
- Security and data-loss bugs first.
- Pull requests next, since contributors are waiting.
- Then new issues, labeled in under 2 minutes each.
Response Templates:
- Needs info: Thanks for the report. Could you share your version, steps and the error text?
- Stale: Closing for inactivity. Please reopen with new details.
Stop Doing: Answering questions in issues (point to docs or discussions), and replying in detail before reproducing the bug.
```

---

## 💡 Tips

- Start with the label scheme.
- Batch triage into one session.
- Ask contributors for help with first reviews.

---

## ⚠️ Limitations

- It cannot see your repository.
- Community norms vary by project.
- A plan helps, but it does not add hours.

---

## 🔗 Related skills

- 🧰 [SDK Usability Reviewer](../sdk-usability-reviewer/README.md) — Reviews an SDK's naming, errors and docs from a new user's view
- 🧼 [Commit Hygiene Checker](../commit-hygiene-checker/README.md) — Reviews a commit list for size, clarity and mixed changes
- 📝 [Issue Template Writer](../issue-template-writer/README.md) — Writes issue templates for bugs, features and questions

---

<div align="center">

[⬅️ Back to Developer Extras skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
