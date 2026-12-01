<div align="center">

# 🐼 Pandas Code Helper

**Writes and explains pandas code for a described data task.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/pandas-code-helper/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/pandas-code-helper/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/data-and-analytics/pandas-code-helper/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Pandas Code Helper writes and explains pandas code for the data task you describe. Tell it your DataFrame columns and what you want, such as groupby, merge, pivot, filter, clean or date handling, and it returns working Python with a plain-language walkthrough and a tiny test. It helps beginners and busy analysts get unstuck quickly.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/data-and-analytics/pandas-code-helper/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe your DataFrame columns and the task, and paste two sample rows if you can. |

---

## 🧪 Example

**📨 Input**

```text
df has columns region, month, revenue (number).
I want the top 3 regions by total revenue, biggest first, as a DataFrame.
```

**📬 Output**

```text
Code:
top3 = (df.groupby("region", as_index=False)["revenue"].sum()
          .sort_values("revenue", ascending=False)
          .head(3))
How it works: groupby adds up revenue for each region. as_index=False keeps region as a normal column. sort_values puts the biggest first. head(3) keeps three rows.
Quick test: df = pd.DataFrame({"region": ["N", "S", "N", "E"], "month": [1, 1, 2, 2], "revenue": [10, 5, 20, 7]}) gives N 30, E 7, S 5.
Watch out: NaN revenue is skipped by sum. If revenue is text, run pd.to_numeric(df["revenue"], errors="coerce") first. Ties at the third place are cut by head(3).
```

---

## 💡 Tips

- Paste the exact error if code fails.
- Say your pandas version for older environments.
- Ask for the SQL equivalent to compare.

---

## ⚠️ Limitations

- It cannot run your code on your real data.
- Very large datasets may need other tools.
- It focuses on pandas, not full ML workflows.

---

## 🔗 Related skills

- 🎯 [KPI Definition Writer](../kpi-definition-writer/README.md) — Defines each metric with formula, source, owner and caveats
- 📐 [Statistical Test Picker](../statistical-test-picker/README.md) — Chooses the right statistical test for the data and checks its assumptions
- 🛠️ [Data Pipeline Designer](../data-pipeline-designer/README.md) — Sketches a data pipeline with sources, steps, checks and failure handling

---

<div align="center">

[⬅️ Back to Data & Analytics skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
