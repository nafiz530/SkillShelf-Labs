<div align="center">

# 🎯 KPI Definition Writer

**Defines each metric with formula, source, owner and caveats.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/kpi-definition-writer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/kpi-definition-writer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/data-and-analytics/kpi-definition-writer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

KPI Definition Writer creates clear metric definitions your whole team can use. For each KPI you list, it writes the plain meaning, the exact formula, the data source, the owner, the refresh schedule and the caveats. Use it for a metrics glossary, a KPI dictionary, onboarding documents or a dashboard spec.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/kpi-definition-writer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** List the KPIs to define and describe your business and available data. |

---

## 🧪 Example

**📨 Input**

```text
KPI: Weekly Active Users (WAU).
Product: a note-taking mobile app. Events are logged in the events table with user_id, event_name, timestamp.
```

**📬 Output**

```text
Definition: WAU is the number of different people who actively used the app in a 7-day period.
Formula: count of distinct user_id with at least one qualifying event in the 7 days ending on the report date. Qualifying events: note_created, note_edited, note_opened. Not counted: app_opened alone, push received.
Source: events table in the analytics warehouse (to confirm table name with the data team).
Owner: Product Analytics lead. Refreshed daily at 06:00 UTC. Unit: users.
Caveats: Exclude internal and test accounts. Users with several devices count once only if they share a user_id. Do not compare to a monthly active number without a stable ratio. A holiday week can drop WAU without any product change.
```

---

## 💡 Tips

- Share your current formula so it can spot gaps.
- Define leading and lagging metrics separately.
- Ask it to add an example calculation with sample numbers.

---

## ⚠️ Limitations

- It does not know your actual data model.
- It cannot decide which KPIs your company should track.
- Owners and sources must be confirmed internally.

---

## 🔗 Related skills

- 🧪 [A/B Test Result Reader](../ab-test-result-reader/README.md) — Explains test results in plain words and says whether to ship
- 🐼 [Pandas Code Helper](../pandas-code-helper/README.md) — Writes and explains pandas code for a described data task
- 👥 [Cohort Analysis Planner](../cohort-analysis-planner/README.md) — Designs cohort and retention analysis with the exact queries to run

---

<div align="center">

[⬅️ Back to Data & Analytics skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
