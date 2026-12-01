<div align="center">

# 📊 Cash Flow Forecaster

**Builds a 6 to 12 month cash flow forecast from stated assumptions.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/money-and-admin/cash-flow-forecaster/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/money-and-admin/cash-flow-forecaster/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/money-and-admin/cash-flow-forecaster/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Share your opening cash, expected income and costs, and any one-off payments, and this skill builds a month-by-month cash flow forecast for 6 to 12 months. It shows the lowest cash point, runs a downside scenario, and lists the risks to watch. It suits small business owners, freelancers, clubs and households planning for a lean stretch or a big purchase.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/money-and-admin/cash-flow-forecaster/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste opening cash, monthly cash in and out, one-off payments, and your forecast length. |

---

## 🧪 Example

**📨 Input**

```text
Opening cash 6000. Horizon: 6 months, Jan to Jun.
Cash in: Jan 9000, Feb 9000, Mar 10000, Apr 10000, May 11000, Jun 11000
Fixed costs 6500 a month. Variable costs are 25% of cash in.
One-off: 3000 equipment in March.
```

**📬 Output**

```text
Assumptions: cash basis, no payment delays, no tax or loan payments, variable costs 25% of cash in.
Forecast table (open | in | out | net | close):
Jan | 6000 | 9000 | 8750 | +250 | 6250
Feb | 6250 | 9000 | 8750 | +250 | 6500
Mar | 6500 | 10000 | 12000 | -2000 | 4500
Apr | 4500 | 10000 | 9000 | +1000 | 5500
May | 5500 | 11000 | 9250 | +1750 | 7250
Jun | 7250 | 11000 | 9250 | +1750 | 9000
Lowest point: 4500 in March, after the equipment purchase.
Downside case: if cash in is 10% lower every month, March falls to 2400 and June closes at 4500.
Next checks: actual cash in versus forecast each month, and whether the March purchase can be delayed or financed.
```

---

## 💡 Tips

- Use cash timing, not invoice dates, for cash in.
- Add a minimum buffer you want to keep.
- Update it with real numbers each month.

---

## ⚠️ Limitations

- It is only as accurate as your assumptions.
- It does not model tax, interest or complex payment terms unless you add them.
- It is not financial advice.

---

## 🔗 Related skills

- ✉️ [Late Payment Reminder Writer](../late-payment-reminder-writer/README.md) — Writes polite to firm payment reminders in escalating steps
- 🗃️ [Tax Prep Checklist Builder](../tax-prep-checklist-builder/README.md) — Builds a document checklist for tax time (information only, not tax advice)
- 🧾 [Expense Categorizer](../expense-categorizer/README.md) — Sorts a list of expenses into clear categories with totals

---

<div align="center">

[⬅️ Back to Money & Admin skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
