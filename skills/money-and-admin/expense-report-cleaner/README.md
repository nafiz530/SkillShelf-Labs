<div align="center">

# 🧹 Expense Report Cleaner

**Cleans and categorizes an expense list for submission.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/money-and-admin/expense-report-cleaner/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/money-and-admin/expense-report-cleaner/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/money-and-admin/expense-report-cleaner/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste a messy list of expenses and get back a clean table with consistent descriptions, categories and totals. It flags vague items, missing details and possible duplicates so your expense report is not sent back. It suits business trips, reimbursements, freelancer expense logs and team claims. It is informational only and does not replace your finance team's rules.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/money-and-admin/expense-report-cleaner/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste your raw expense lines and, if you have one, your company's category list. |

---

## 🧪 Example

**📨 Input**

```text
12 Oct taxi to client 24.50
12 Oct lunch w client 38.20
12-14 Oct hotel 2 nights 180.00
13 Oct stuff 15.99
14 Oct train home 46.00
```

**📬 Output**

```text
Clean Table:
| Date | Description | Category | Amount |
| 12 Oct | Taxi to client | Transport | 24.50 |
| 12 Oct | Lunch with client | Meals | 38.20 |
| 12-14 Oct | Hotel, 2 nights | Lodging | 180.00 |
| 13 Oct | Unclear item | Needs Review | 15.99 |
| 14 Oct | Train home | Transport | 46.00 |
Flags: Line 4 'stuff' has no clear description, so ask what it was. Add receipts for the hotel and the lunch if your policy requires them.
Totals: Transport 70.50. Meals 38.20. Lodging 180.00. Needs Review 15.99. Grand total 304.69.
```

---

## 💡 Tips

- Include the currency if it is not obvious.
- Paste your policy limits so over-limit items get flagged.
- Keep receipts ready for flagged lines.

---

## ⚠️ Limitations

- It cannot see receipts or verify that expenses are real.
- It does not know your company's specific policy unless you paste it.
- Categories are a best guess when descriptions are short.

---

## 🔗 Related skills

- 📨 [Quote Follow-Up Writer](../quote-follow-up-writer/README.md) — Writes polite follow-ups after you send a price quote
- 🧮 [Budget Variance Analyzer](../budget-variance-analyzer/README.md) — Explains differences between budget and actual spending
- 🔍 [Fee Spotter](../fee-spotter/README.md) — Finds fees in a statement or price list and explains them

---

<div align="center">

[⬅️ Back to Money & Admin skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
