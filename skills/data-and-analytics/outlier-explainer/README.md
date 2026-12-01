<div align="center">

# 🔎 Outlier Explainer

**Looks at flagged outliers and lists likely causes and what to check.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/outlier-explainer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/outlier-explainer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/data-and-analytics/outlier-explainer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste the values your tool flagged as outliers along with some normal values and a bit of context. The skill explains how far each point is from normal, lists likely causes such as typos, outages, duplicates or real events, and suggests a check for each. It ends with a keep, correct or exclude recommendation for data cleaning and anomaly review.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/outlier-explainer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the flagged values, some normal values and any context about the period. |

---

## 🧪 Example

**📨 Input**

```text
Daily sales for a small shop, March. Normal days 200 to 300. Flagged: March 14 = 2,950 and March 3 = 0. Shop was open both days. No promotions that I know of.
```

**📬 Output**

```text
Outlier Summary:
- March 14 (2,950) is about 10 times the top of the normal range.
- March 3 (0) is below the normal range, and the shop was open.
Likely Causes:
- March 14. 1) Typo, since 295 fits the normal range. 2) A bulk or wholesale order. 3) Duplicate entries.
- March 3. 1) Missing data or a failed export. 2) Till or system outage. 3) Sales recorded under another date.
What To Check:
- March 14. Open the individual receipts and look for one large order or doubled lines.
- March 3. Check the till log and the neighboring dates for a missing day or a double day.
Keep or Remove: Investigate both first. If March 14 is a typo, correct to 295. If it is a real bulk order, keep it but report with and without it. If March 3 is missing data, exclude it from averages.
```

---

## 💡 Tips

- Say how the outliers were detected, such as a z-score or a chart.
- Mention known events like sales, outages or system changes.
- Report results with and without a questionable point.

---

## ⚠️ Limitations

- It cannot verify causes without access to your records.
- Statistical rules for flagging are not recomputed.
- It may miss subtle outliers that are inside the normal range.

---

## 🔗 Related skills

- ✅ [Data Quality Checklist](../data-quality-checklist/README.md) — Gives a checklist to test a dataset for gaps, duplicates and errors
- 🧭 [Dashboard Narrative Writer](../dashboard-narrative-writer/README.md) — Writes the short story a dashboard's numbers are telling
- 🗳️ [Survey Results Summarizer](../survey-results-summarizer/README.md) — Summarizes survey answers into themes, counts and cautions

---

<div align="center">

[⬅️ Back to Data & Analytics skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
