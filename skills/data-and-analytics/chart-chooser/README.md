<div align="center">

# 📊 Chart Chooser

**Picks the right chart for the data and the question, with do and don't notes.**

![Category](https://img.shields.io/badge/Category-Data%20%26%20Analytics-0e7490?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Beginner-brightgreen?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/chart-chooser/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/chart-chooser/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/data-and-analytics/chart-chooser/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Tell it your columns and your question, and it picks the chart: which comparison your question implies (trend, ranking, part-to-whole, relationship), the one chart that answers it, what to avoid with your data, and a title that states the takeaway rather than naming the axes. The chart-selection step done before any tool is opened.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/chart-chooser/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe your data (columns and types) and the question the chart must answer. |

---

## 🧪 Example

**📨 Input**

```text
Monthly revenue for 24 months, and I want to show we recovered after a dip.
```

**📬 Output**

> Your chart: a line chart of monthly revenue.
> Why it fits: a time trend with one line reads recovery instantly.
> Avoid: starting the y axis at a value that exaggerates the dip; a bar chart drowns in 24 labels.
> Setup: x = month, y = revenue, title: Revenue recovered to pre-dip levels by March.
> Alternative: quarterly bar totals for a slide-summary audience.

---

## 💡 Tips

- Say what the reader should see — that one sentence picks the chart.
- More than 4 categories in a pie is already a table's job.

---

## ⚠️ Limitations

- It picks and specs charts; it does not render them.
- Interactive dashboards need more context than one chart choice.

---

## 🔗 Related skills

- 🧽 [Data Cleaning Advisor](../data-cleaning-advisor/README.md) — a clean table first
- 📖 [Data Storyteller](../data-storyteller/README.md) — to narrate the chart in a report

---

<div align="center">

[⬅️ Back to Data & Analytics skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
