<div align="center">

# 📉 Churn Reason Analyzer

**Finds patterns in cancellation feedback and ranks fixes.**

![Category](https://img.shields.io/badge/Category-Support%20%26%20Sales-ea580c?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Advanced-red?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/support-and-sales/churn-reason-analyzer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/support-and-sales/churn-reason-analyzer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/support-and-sales/churn-reason-analyzer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste cancellation feedback and get the main reasons customers leave, counted and ranked, with representative quotes and suggested fixes. It weighs impact against effort so you can decide what to improve first, and it states the limits of the data. Useful for churn analysis, exit survey analysis, SaaS retention, voice of customer reviews and subscription cancellation feedback.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/support-and-sales/churn-reason-analyzer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the cancellation comments or your theme counts, and the total number of cancellations. |

---

## 🧪 Example

**📨 Input**

```text
20 cancellation answers. Summary of themes I tagged by hand:
Too expensive: 9
Missing integration with accounting tool: 6
Hard to set up: 3
Switched to a competitor: 2
Quotes: 'Not worth the price for how little we use it', 'We need it to sync with our accounting software'
```

**📬 Output**

```text
Reason Counts:
| Theme | Count | Share |
|---|---|---|
| Too expensive | 9 | 45% |
| Missing accounting integration | 6 | 30% |
| Hard to set up | 3 | 15% |
| Competitor | 2 | 10% |
Evidence: Price: 'Not worth the price for how little we use it'. Integration: 'We need it to sync with our accounting software'.
Ranked Fixes:
1. Add a lower-priced plan or usage tier. Impact High, effort Medium.
2. Build the accounting integration. Impact High, effort High.
3. Improve setup guide and onboarding. Impact Medium, effort Low (quick win).
Caveats: Only 20 responses, so percentages are rough. Price complaints may hide a value problem; check how much those customers used the product.
```

---

## 💡 Tips

- Anonymize names before pasting.
- Include plan type or tenure when you have it.
- Re-run each quarter to compare.

---

## ⚠️ Limitations

- Stated reasons are not always true reasons.
- It cannot see usage or billing data.
- Small samples give rough percentages only.

---

## 🔗 Related skills

- 🥋 [Objection Handling Coach](../objection-handling-coach/README.md) — Prepares honest responses to common buyer objections
- 📚 [Knowledge Base Architect](../knowledge-base-architect/README.md) — Designs a help center structure with article templates and tags
- 💬 [FAQ Answer Writer](../faq-answer-writer/README.md) — Writes short, friendly answers to common customer questions

---

<div align="center">

[⬅️ Back to Support & Sales skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
