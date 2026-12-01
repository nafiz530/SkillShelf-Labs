<div align="center">

# 📊 Chart Title Writer

**Writes clear, honest chart titles and captions that state the takeaway.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/chart-title-writer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/chart-title-writer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/data-and-analytics/chart-title-writer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Describe your chart and get a title that states the takeaway, a subtitle with the metric and period, and a short caption. It also runs an honesty check for truncated axes, cherry-picked date ranges and unclear units. Good for reports, slides, dashboards and social posts.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/chart-title-writer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe the chart type, what is plotted, the time range and the main pattern. |

---

## 🧪 Example

**📨 Input**

```text
Line chart, monthly new signups, Jan to Jun 2026. January 1,200, June 1,560. Y-axis starts at 1,000. Audience is the sales team. Data from our signup form.
```

**📬 Output**

```text
Title: Monthly signups grew 30% from January to June
Subtitle: New signups per month, January to June 2026
Caption: Signups rose from 1,200 in January to 1,560 in June. Source: signup form data (add export date).
Honesty Check:
- The y-axis starts at 1,000, which makes the rise look steeper than 30%. Start at 0 or add a clear axis note.
- Two endpoints hide the monthly path. Say so if growth was uneven.
- Six months cannot show seasonality. Add a prior-year line if you have one.
```

---

## 💡 Tips

- Give start and end values so the title can be specific.
- Say where the chart will appear so the length fits.
- Keep the honesty check even if you disagree, then decide.

---

## ⚠️ Limitations

- It cannot see the chart, only your description.
- It cannot confirm the numbers you give are correct.
- Titles for very complex multi-series charts may need manual trimming.

---

## 🔗 Related skills

- 🏷️ [CSV Column Namer](../csv-column-namer/README.md) — Suggests clean, consistent column names and fixes messy headers
- ✅ [Data Quality Checklist](../data-quality-checklist/README.md) — Gives a checklist to test a dataset for gaps, duplicates and errors
- 🧭 [Dashboard Narrative Writer](../dashboard-narrative-writer/README.md) — Writes the short story a dashboard's numbers are telling

---

<div align="center">

[⬅️ Back to Data & Analytics skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
