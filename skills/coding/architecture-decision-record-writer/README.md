<div align="center">

# 🏛️ Architecture Decision Record Writer

**Writes ADRs with context, options, trade-offs and the decision.**

![Category](https://img.shields.io/badge/Category-Coding-blue?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Advanced-red?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/architecture-decision-record-writer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/architecture-decision-record-writer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/coding/architecture-decision-record-writer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Describe a technical choice and get a clear Architecture Decision Record (ADR) that captures the context, the options, the trade-offs and the decision. It records why you chose something, so future teammates do not reopen the same debate. Good for design docs, engineering handovers, technology selection and onboarding documentation.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/architecture-decision-record-writer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe the problem, the options you considered and what you decided or lean toward. |

---

## 🧪 Example

**📨 Input**

```text
We need a database for a new orders service. Data is relational (orders, items, customers) and we need transactions. Team knows SQL well, nobody knows MongoDB. Considering PostgreSQL or MongoDB. Leaning PostgreSQL.
```

**📬 Output**

```text
Title: Use PostgreSQL for the orders service
Status: Accepted (2026-11-28)
Context: The orders service stores orders, items and customers, which are related, and must update them in one transaction. The team is strong in SQL and has no MongoDB experience.
Options:
- PostgreSQL - pros: transactions, joins, team skills. Cons: schema changes need migrations; horizontal scaling is harder.
- MongoDB - pros: flexible documents, easy sharding. Cons: multi-document transactions are less natural here; team would need training.
Decision: We will use PostgreSQL for the orders service.
Consequences: Faster delivery and safer order updates. We accept migration work and a single main database. Revisit if write volume outgrows one primary or if the data becomes mostly unstructured.
```

---

## 💡 Tips

- Include constraints like budget or team skills.
- Mention who made the decision.
- Keep one decision per record.

---

## ⚠️ Limitations

- It cannot verify technical claims you provide.
- It does not know your organization's ADR template unless you paste it.
- It cannot decide for you; it only documents the reasoning.

---

## 🔗 Related skills

- ⚖️ [Technical Debt Prioritizer](../technical-debt-prioritizer/README.md) — Ranks debt items by risk, cost and payoff into a practical paydown plan
- 💡 [Beginner Project Idea Generator](../beginner-project-idea-generator/README.md) — Suggests small, finishable coding projects matched to your skills and interests
- 🧾 [JSON Formatter and Explainer](../json-formatter-and-explainer/README.md) — Cleans up messy JSON, explains each field and spots syntax errors

---

<div align="center">

[⬅️ Back to Coding skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
