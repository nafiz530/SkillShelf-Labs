<div align="center">

# 🔎 Sales Forecast Sanity Checker

**Checks a sales forecast for weak assumptions and gaps.**

![Category](https://img.shields.io/badge/Category-Business-teal?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Intermediate-orange?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/business/sales-forecast-sanity-checker/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/business/sales-forecast-sanity-checker/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/business/sales-forecast-sanity-checker/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

This skill acts as a sales forecast sanity check. It recomputes your totals and growth, reviews each assumption and points out missing pieces like costs, seasonality and capacity. You get three questions to answer before presenting the numbers to a boss, bank or investor. It helps catch compounding errors, over-optimistic growth rates and gaps in a revenue projection.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/business/sales-forecast-sanity-checker/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste your forecast figures and the assumptions behind them. |

---

## 🧪 Example

**📨 Input**

```text
Forecast: January sales 10,000. Growth 15% every month through June. Claimed Jan-Jun total 90,000. No change to marketing spend or staff.
```

**📬 Output**

```text
Math Check: Monthly sales are 10,000, 11,500, 13,225, 15,209, 17,490, 20,114 (rounded). The six-month total is about 87,537, not 90,000, so the claim is about 2,463 too high. June ends up about 2.0x January.
Weak Assumptions: 15% growth every month with no added marketing or staff is not supported. Compounding growth rarely holds for six months.
Missing Pieces: No costs, stock or capacity limits, no seasonality, no customer churn and no last year's actuals to compare.
Questions to Answer: 1) What drives a 15% monthly rise? 2) Can the team handle double the volume with no change? 3) What does the forecast look like at 5% growth?
This is an informational check, not financial advice.
```

---

## 💡 Tips

- Include last year's actual sales if you have them.
- State your growth and conversion assumptions in numbers.
- Ask for a low, base and high case next.

---

## ⚠️ Limitations

- It cannot verify your real market or customers.
- It tests logic and arithmetic, not whether the forecast will come true.
- Informational only, not financial advice.

---

## 🔗 Related skills

- 🧪 [Value Proposition Tester](../value-proposition-tester/README.md) — Tests a value proposition against customer needs and alternatives
- 🏗️ [Operating Model Designer](../operating-model-designer/README.md) — Designs how a small business delivers value across people, process and tools
- 😖 [Customer Pain Point Lister](../customer-pain-point-lister/README.md) — Lists and ranks customer pain points from notes or reviews

---

<div align="center">

[⬅️ Back to Business skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
