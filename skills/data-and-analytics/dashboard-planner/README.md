<div align="center">

# 📊 Dashboard Planner

**Plans which metrics, charts and filters a dashboard needs for its audience.**

![Category](https://img.shields.io/badge/Category-Data%20%26%20Analytics-0e7490?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Intermediate-orange?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/dashboard-planner/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/dashboard-planner/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/data-and-analytics/dashboard-planner/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Dashboard Planner helps you decide what goes on a dashboard before you build it. Tell it who will use the dashboard and what decisions they make, and it proposes key metrics, the right chart for each, and useful filters. It works for Power BI, Tableau, Looker Studio, Excel and Google Sheets dashboards.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/dashboard-planner/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe who will use the dashboard, what decisions they make, and what data you have. |

---

## 🧪 Example

**📨 Input**

```text
Audience: support team lead, checks every morning.
Decision: do I need to move agents to the queue today?
Data: tickets with created_at, closed_at, agent, priority, channel. Tool: Looker Studio.
```

**📬 Output**

```text
Audience and question: Support lead, daily check. Question: is the queue under control today, and where is it not?
Metrics: 1) Open tickets now (headline). 2) Tickets created vs closed per day. 3) Median time to first close. 4) Tickets open over 48 hours. 5) Open tickets per agent.
Charts: Big number for open tickets. Line chart for created vs closed over 30 days to show whether the backlog grows. Bar for the 48-hour count by priority. Horizontal bar for tickets per agent, sorted high to low.
Filters: Date range (default last 30 days), priority, channel. Default view is all priorities.
Assumptions: closed_at is empty for open tickets. No first-reply timestamp exists, so time to close stands in for response time. Data refreshes daily. Left out on purpose: customer satisfaction, since there is no data for it.
```

---

## 💡 Tips

- Start from the decision, not the data you happen to have.
- Ask for a low-fidelity layout sketch in text.
- Review the plan with one real user before building.

---

## ⚠️ Limitations

- It plans only and does not build the dashboard.
- It cannot check that your data supports each metric.
- Tool-specific features may differ from what it suggests.

---

## 🔗 Related skills

- 📖 [Data Dictionary Builder](../data-dictionary-builder/README.md) — Documents every column in a dataset with type, meaning and allowed values
- 🧪 [A/B Test Result Reader](../ab-test-result-reader/README.md) — Explains test results in plain words and says whether to ship
- 🐼 [Pandas Code Helper](../pandas-code-helper/README.md) — Writes and explains pandas code for a described data task

---

<div align="center">

[⬅️ Back to Data & Analytics skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
