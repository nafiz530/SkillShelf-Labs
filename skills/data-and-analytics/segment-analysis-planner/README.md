<div align="center">

# 🧩 Segment Analysis Planner

**Plans how to split users or customers into useful segments.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/segment-analysis-planner/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/segment-analysis-planner/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/data-and-analytics/segment-analysis-planner/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Tell it your business question and the customer data you have, and it plans a customer segmentation. You get named segments with clear rules, the data fields needed, the first comparison to run and the risks. Use it for user segmentation, cohort planning, RFM-style grouping and deciding who to target in marketing or retention.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/segment-analysis-planner/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe your business, the decision you want to make, and the data fields you have. |

---

## 🧪 Example

**📨 Input**

```text
We run a meal-kit subscription. We have signup date, orders per month, average order value, and cancel date. We want to cut cancellations.
```

**📬 Output**

```text
Goal: Find which customers cancel most so retention offers go to the right group.
Segments:
- New (under 3 months, any frequency).
- Regular (3+ months, 3-4 orders a month).
- Occasional (3+ months, 1-2 orders a month).
- High value (average order value in the top 20 percent).
Data Needed: signup date, orders per month, average order value, cancel date. Missing: reason for cancelling and plan type.
First Analysis: Compare the 90-day cancel rate across the four segments. Start with New vs Occasional.
Assumptions: Segments are large enough (aim for 100+ customers each). High value may overlap the others, so assign it only after the first three. Segments describe who cancels, not why.
```

---

## 💡 Tips

- Start with 3 or 4 segments, not 10.
- List your available fields exactly.
- Check segment sizes before drawing conclusions.

---

## ⚠️ Limitations

- It plans the analysis but does not run it on your data.
- Good segments depend on data quality you may not have.
- It cannot judge segment size without your counts.

---

## 🔗 Related skills

- 📉 [Trend Description Writer](../trend-description-writer/README.md) — Describes a trend in numbers in clear, careful words
- 🧪 [Causal Claim Checker](../causal-claim-checker/README.md) — Tests whether a data story really shows cause and effect
- 📈 [Simple Statistics Explainer](../simple-statistics-explainer/README.md) — Explains mean, median, spread and correlation using your numbers

---

<div align="center">

[⬅️ Back to Data & Analytics skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
