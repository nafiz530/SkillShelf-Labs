<div align="center">

# 📉 Debt Payoff Planner

**Compares snowball and avalanche payoff plans for listed debts.**

![Category](https://img.shields.io/badge/Category-Money%20%26%20Admin-ca8a04?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Intermediate-orange?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/money-and-admin/debt-payoff-planner/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/money-and-admin/debt-payoff-planner/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/money-and-admin/debt-payoff-planner/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

List your debts and what you can pay each month, and this skill compares the snowball method (smallest balance first) with the avalanche method (highest interest first). You see the payoff order, the number of months and the total interest for each plan. It helps with credit card debt, student loans and personal loans when you are deciding how to tackle them, and it keeps the math visible.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/money-and-admin/debt-payoff-planner/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste each debt's balance, APR and minimum payment, and your total monthly payment. |

---

## 🧪 Example

**📨 Input**

```text
Card A: balance 1200, APR 24%, minimum 35
Card B: balance 3000, APR 18%, minimum 75
Loan C: balance 800, APR 6%, minimum 40
Total I can pay each month: 300
```

**📬 Output**

```text
Assumptions: interest is balance x APR / 12 each month, 300 is paid every month, freed-up minimums roll into the next debt.
Snowball plan (smallest balance first): C, then A, then B. Paid off by Loan C month 5, Card A month 10, Card B month 20. Debt-free in 20 months, interest about 825.
Avalanche plan (highest APR first): A, then B, then C. Paid off by Card A month 8, Card B month 19, Loan C month 20. Debt-free in 20 months, interest about 722.
Difference: avalanche saves about 103 in interest and 0 month(s). Snowball clears Loan C first, a quick win.
Pick: if you want the lowest cost, choose avalanche. If motivation matters most, snowball is close. Either works if you never miss a payment.
```

---

## 💡 Tips

- Check your APRs on your latest statements.
- Include every debt, even small ones.
- Rerun it when balances or rates change.

---

## ⚠️ Limitations

- It estimates; real interest compounding and fees differ.
- It does not model new spending or missed payments.
- It is not financial advice or a credit counseling service.

---

## 🔗 Related skills

- 💼 [Freelance Rate Calculator](../freelance-rate-calculator/README.md) — Works out a sensible hourly or project rate from costs and goals
- 📒 [Small Business Expense Tracker Setup](../small-business-expense-tracker-setup/README.md) — Designs a simple expense tracking sheet and monthly routine
- 📊 [Cash Flow Forecaster](../cash-flow-forecaster/README.md) — Builds a 6 to 12 month cash flow forecast from stated assumptions

---

<div align="center">

[⬅️ Back to Money & Admin skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
