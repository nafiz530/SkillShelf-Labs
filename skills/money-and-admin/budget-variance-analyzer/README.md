<div align="center">

# 🧮 Budget Variance Analyzer

**Explains differences between budget and actual spending.**

![Category](https://img.shields.io/badge/Category-Money%20%26%20Admin-ca8a04?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Advanced-red?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/money-and-admin/budget-variance-analyzer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/money-and-admin/budget-variance-analyzer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/money-and-admin/budget-variance-analyzer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste your budget and actual figures and get a clear variance analysis. It calculates the difference and percentage for each line, highlights the material ones, explains likely drivers and suggests actions with open questions. It suits finance teams, project managers, small business owners and treasurers who do budget reviews, cost control and forecasting. It is informational only.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/money-and-admin/budget-variance-analyzer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste a table of budget and actual amounts by line item and any known events. |

---

## 🧪 Example

**📨 Input**

```text
Q3 budget vs actual (currency units).
Marketing 20,000 / 23,500
Software 8,000 / 7,200
Travel 6,000 / 6,900
Payroll 50,000 / 50,000
Note, a paid ad campaign ran a week longer than planned.
```

**📬 Output**

```text
Assumptions: Variance is actual minus budget, so positive means overspend. Material means over 10 percent. Data is for one quarter only.
Variance Table:
| Line | Budget | Actual | Variance | % |
| Marketing | 20,000 | 23,500 | +3,500 | +17.5% |
| Software | 8,000 | 7,200 | -800 | -10.0% |
| Travel | 6,000 | 6,900 | +900 | +15.0% |
| Payroll | 50,000 | 50,000 | 0 | 0.0% |
| Total | 84,000 | 87,600 | +3,600 | +4.3% |
Drivers: Marketing is explained by the longer ad campaign, which is a known cause. Travel is unexplained, so a possible driver is last-minute bookings, as a hypothesis. Software may be timing or a cancelled license.
Actions: Set an end date and cap for campaigns, review travel approval, and confirm whether the software saving is permanent.
Open Questions: Was the campaign cost planned for in Q4? What was the travel purpose? Which software license changed?
```

---

## 💡 Tips

- Tell it your sign convention to avoid confusion.
- Share known one-off events so drivers are accurate.
- Add last period's variances if you want a trend view.

---

## ⚠️ Limitations

- It cannot see the transactions behind each number.
- Drivers are hypotheses unless you confirm them.
- It does not replace a formal accounting review.

---

## 🔗 Related skills

- 🧹 [Expense Report Cleaner](../expense-report-cleaner/README.md) — Cleans and categorizes an expense list for submission
- 🪙 [Spending Review Prompter](../spending-review-prompter/README.md) — Asks guided questions that reveal where your money goes
- 📨 [Quote Follow-Up Writer](../quote-follow-up-writer/README.md) — Writes polite follow-ups after you send a price quote

---

<div align="center">

[⬅️ Back to Money & Admin skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
