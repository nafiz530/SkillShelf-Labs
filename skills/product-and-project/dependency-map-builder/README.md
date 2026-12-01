<div align="center">

# 🔗 Dependency Map Builder

**Maps tasks and teams that block each other and suggests an order.**

![Category](https://img.shields.io/badge/Category-Product%20%26%20Project-0f766e?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Intermediate-orange?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/product-and-project/dependency-map-builder/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/product-and-project/dependency-map-builder/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/product-and-project/dependency-map-builder/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste a list of tasks, owners and what each one needs and get a dependency map you can act on. It finds the critical path, shows which tasks have slack, and proposes a start order that keeps teams from waiting on each other. It is a project dependency and task sequencing helper for project managers and team leads.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/product-and-project/dependency-map-builder/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste each task with owner, duration and what it depends on. |

---

## 🧪 Example

**📨 Input**

```text
A API design, backend, 2 days
B Checkout API, backend, 5 days, needs A
M Mock-ups, design, 3 days
C Checkout UI, frontend, 4 days, needs A and M
D Payment contract, legal, 6 days
E Integration test, QA, 3 days, needs B, C and D
```

**📬 Output**

```text
Dependencies:
- A none. M none. D none.
- B needs A. C needs A and M. E needs B, C and D.
Critical Path:
Two chains tie at 10 days. A -> B -> E (2+5+3) and M -> C -> E (3+4+3). E starts on day 7, when B and C finish, and ends on day 10.
Suggested Order:
Day 0 start A, M and D together. Day 2 start B as soon as A ends. Day 3 start C once A and M are done. Day 7 start E.
Risks: D takes 6 days, so it has 1 day of slack before E. Any slip in A delays both chains. Legal is the only team outside engineering, so confirm its date early.
```

---

## 💡 Tips

- Give durations in the same unit.
- Note any fixed external dates.
- Re-run it when a task slips.

---

## ⚠️ Limitations

- It cannot see dependencies you do not mention.
- It does not model resource limits or people being double-booked.
- Duration estimates are only as good as yours.

---

## 🔗 Related skills

- 🎯 [Sprint Goal Writer](../sprint-goal-writer/README.md) — Writes a single clear sprint goal from the backlog
- 🧪 [Beta Feedback Analyzer](../beta-feedback-analyzer/README.md) — Sorts beta feedback into themes, severity and next steps
- ⚖️ [Capacity Planning Advisor](../capacity-planning-advisor/README.md) — Matches team capacity to the plan and shows what must give

---

<div align="center">

[⬅️ Back to Product & Project skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
