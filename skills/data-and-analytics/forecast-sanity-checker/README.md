<div align="center">

# 🔮 Forecast Sanity Checker

**Reviews a forecast for unrealistic assumptions and missing risks.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/forecast-sanity-checker/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/forecast-sanity-checker/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/data-and-analytics/forecast-sanity-checker/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste a forecast and its assumptions to get a sanity check. The skill computes the implied growth, compares it with past results, rates each assumption and lists risks the forecast leaves out. It is useful for sales forecasts, budget projections, revenue plans and startup growth models before anyone relies on them.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/forecast-sanity-checker/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the forecast numbers, past actuals and the assumptions behind them. |

---

## 🧪 Example

**📨 Input**

```text
Revenue this year 500k. Forecast next year 900k. Last year we grew 25%. Assumes monthly churn falls from 4% to 1%, prices unchanged, no new sales hires.
```

**📬 Output**

```text
Verdict: Stretched. The forecast implies 80% growth (500k to 900k), more than three times last year's 25%, with no extra sales capacity.
Shaky Assumptions:
- Churn falling from 4% to 1% a month is a large, unexplained change. At 4% monthly, a customer base loses about 39% in a year.
- No new sales hires, yet more than 1.8 times the revenue is expected.
- Unchanged prices means all growth must come from volume.
Missing Risks: Slower new-customer demand, seasonality, support load as volume grows, and cost increases not shown.
Questions To Ask:
- What specific change would cut churn to 1%, and is there a pilot result?
- Where does the new demand come from, and at what cost?
- What does the forecast look like at 40% growth, as a downside case?
```

---

## 💡 Tips

- Include at least two years of actuals if you have them.
- State what the forecast will be used for.
- Ask for a downside and an upside case after the review.

---

## ⚠️ Limitations

- It cannot verify market facts or your data.
- It reviews logic, not the spreadsheet formulas.
- It is not a substitute for professional financial advice.

---

## 🔗 Related skills

- 🧭 [Dashboard Narrative Writer](../dashboard-narrative-writer/README.md) — Writes the short story a dashboard's numbers are telling
- 🗳️ [Survey Results Summarizer](../survey-results-summarizer/README.md) — Summarizes survey answers into themes, counts and cautions
- 🌳 [Metric Tree Builder](../metric-tree-builder/README.md) — Breaks a top metric into drivers so teams know what to move

---

<div align="center">

[⬅️ Back to Data & Analytics skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
