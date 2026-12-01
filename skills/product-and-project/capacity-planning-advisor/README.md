<div align="center">

# ⚖️ Capacity Planning Advisor

**Matches team capacity to the plan and shows what must give.**

![Category](https://img.shields.io/badge/Category-Product%20%26%20Project-0f766e?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Advanced-red?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/product-and-project/capacity-planning-advisor/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/product-and-project/capacity-planning-advisor/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/product-and-project/capacity-planning-advisor/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Give your team size, time period, planned work and time off, and get a clear comparison of capacity against demand. It shows the gap in person-days and which work should be deferred or trimmed to fit. It is a team capacity planning and workload trade-off calculator for engineering managers and project leads.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/product-and-project/capacity-planning-advisor/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Provide team size, period, leave, focus time and each project estimate with priority. |

---

## 🧪 Example

**📨 Input**

```text
5 engineers, 6-week cycle (30 working days). 10 person-days of leave. 20% goes to support and meetings.
Project A 50 days (must ship)
Project B 40 days
Project C 35 days
Project D 25 days
```

**📬 Output**

```text
Capacity:
5 x 30 = 150 person-days. Minus 10 leave = 140. At 80% focus = 112 usable person-days.
Demand:
50 + 40 + 35 + 25 = 150 person-days.
Gap:
150 - 112 = 38 person-days over capacity (34% of capacity).
What Must Give:
Keep A (50) and B (40) = 90. Defer D (25) to the next cycle, so demand is 125 and the gap is 13. Trim C from 35 to 22 days by cutting scope, which gives 90 + 22 = 112, a perfect fit with no buffer. Better: trim C to about 15 days to keep 7 days of buffer.
Assumptions:
Estimates are accurate; 80% focus holds; leave is the only absence; no new urgent work arrives.
```

---

## 💡 Tips

- Use one unit, such as person-days, everywhere.
- Mark which work cannot move.
- Re-run the plan when estimates change.

---

## ⚠️ Limitations

- Output depends fully on your estimates.
- It does not model skills or who can do which work.
- It cannot predict unplanned work.

---

## 🔗 Related skills

- 🧭 [Product Strategy Memo Writer](../product-strategy-memo-writer/README.md) — Writes a strategy memo with vision, bets, risks and metrics
- 🚀 [Launch Checklist Orchestrator](../launch-checklist-orchestrator/README.md) — Builds a cross-team launch checklist with owners and timing
- 📝 [Meeting Decision Recorder](../meeting-decision-recorder/README.md) — Captures decisions, owners and dates from meeting notes

---

<div align="center">

[⬅️ Back to Product & Project skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
