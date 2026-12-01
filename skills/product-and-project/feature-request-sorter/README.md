<div align="center">

# 📥 Feature Request Sorter

**Groups and ranks incoming feature requests with reasons.**

![Category](https://img.shields.io/badge/Category-Product%20%26%20Project-0f766e?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Beginner-brightgreen?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/product-and-project/feature-request-sorter/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/product-and-project/feature-request-sorter/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/product-and-project/feature-request-sorter/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste your list of feature requests and get them sorted into themes with duplicates merged. It adds up how many people asked for each theme, ranks them, and explains each rank in plain words. It is a quick feature request triage and prioritization helper for product owners, founders and support teams.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/product-and-project/feature-request-sorter/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the requests, with counts if you have them. |

---

## 🧪 Example

**📨 Input**

```text
Dark mode (12 users)
Export to CSV (9 users)
Dark theme for night use (5 users)
Bulk delete old projects (3 users)
Export reports as spreadsheet (4 users)
Slack notifications (6 users)
```

**📬 Output**

```text
Groups:
- Appearance: dark mode (12) + dark theme for night use (5) = 17 requests
- Data export: CSV export (9) + spreadsheet export (4) = 13 requests
- Notifications: Slack notifications = 6 requests
- Cleanup: bulk delete old projects = 3 requests
Ranking:
1. Appearance - most requests, and the two items are the same idea.
2. Data export - second most, and the two items are likely one export feature.
3. Notifications - a steady single ask.
4. Cleanup - smallest demand.
Top Pick: Appearance. Check first whether the 17 users are mostly on mobile, since that changes the effort.
```

---

## 💡 Tips

- Include how many people asked for each item.
- Add one line about your product goal.
- Paste raw wording; do not rewrite requests first.

---

## ⚠️ Limitations

- Ranking is only as good as the counts you give.
- It cannot judge engineering effort accurately.
- It does not know your strategy unless you state it.

---

## 🔗 Related skills

- 🚀 [Launch Checklist Orchestrator](../launch-checklist-orchestrator/README.md) — Builds a cross-team launch checklist with owners and timing
- 📝 [Meeting Decision Recorder](../meeting-decision-recorder/README.md) — Captures decisions, owners and dates from meeting notes
- 📊 [Product Metrics Reviewer](../product-metrics-reviewer/README.md) — Reviews a metrics snapshot and highlights what changed and why it matters

---

<div align="center">

[⬅️ Back to Product & Project skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
