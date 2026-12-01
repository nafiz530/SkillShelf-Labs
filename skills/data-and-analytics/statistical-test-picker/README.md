<div align="center">

# 📐 Statistical Test Picker

**Chooses the right statistical test for the data and checks its assumptions.**

![Category](https://img.shields.io/badge/Category-Data%20%26%20Analytics-0e7490?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Advanced-red?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/statistical-test-picker/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/statistical-test-picker/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/data-and-analytics/statistical-test-picker/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Statistical Test Picker helps you choose the right statistical test for your data and check that it applies. Describe your variables, group counts, sample sizes and whether the data is paired, and it recommends a test such as t-test, Mann-Whitney, chi-square, ANOVA or correlation, with assumption checks and a backup option. It also gives a one-line code call in R or Python.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/statistical-test-picker/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe your question, the variable types, group sizes, and whether samples are paired. |

---

## 🧪 Example

**📨 Input**

```text
Compare satisfaction ratings (1-5) between two different groups of customers.
Group A n=18, group B n=22. Ratings are skewed toward 4-5. Using Python.
```

**📬 Output**

```text
Question type: Compare one ordinal outcome between two independent groups.
Recommended test: Mann-Whitney U test. Ratings on a 1-5 scale are ordinal and skewed, so comparing ranks is safer than comparing means.
Assumptions check: Independent groups, pass (different customers). Ordinal or continuous outcome, pass. Similar distribution shapes, check with a histogram, since this decides whether you can say medians differ. Normality needed for a t-test, risky at n=18 and 22 with skew and many ties.
Alternatives: Welch t-test if you accept treating ratings as numbers and the plots look roughly symmetric. A permutation test on the mean difference if you want means.
How to run: scipy.stats.mannwhitneyu(a, b, alternative="two-sided"). Report the U value, p-value and the median of each group.
```

---

## 💡 Tips

- State how the data was collected.
- Tell it your software for the exact code call.
- Plot the data first and describe what you see.

---

## ⚠️ Limitations

- It cannot inspect your raw data directly.
- It does not run the test for you.
- Complex designs like mixed models need an expert.

---

## 🔗 Related skills

- 🐼 [Pandas Code Helper](../pandas-code-helper/README.md) — Writes and explains pandas code for a described data task
- 👥 [Cohort Analysis Planner](../cohort-analysis-planner/README.md) — Designs cohort and retention analysis with the exact queries to run
- 🧮 [Pivot Table Guide](../pivot-table-guide/README.md) — Explains how to build the right pivot table for a question, click by click

---

<div align="center">

[⬅️ Back to Data & Analytics skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
