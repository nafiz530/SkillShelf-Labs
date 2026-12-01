<div align="center">

# 📚 Error Code Catalog Writer

**Writes a catalog of error codes with causes and fixes.**

![Category](https://img.shields.io/badge/Category-Developer%20Extras-3f3f46?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Beginner-brightgreen?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/error-code-catalog-writer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/error-code-catalog-writer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/developer-extras/error-code-catalog-writer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Writes a catalog of error codes with a clear meaning, likely cause and fix for each one. It groups codes, suggests a consistent naming pattern, and notes retry advice. Use it to document API error codes, application error messages and support troubleshooting guides so developers and support teams can solve problems faster.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/error-code-catalog-writer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste your error codes and short messages, and say who will read the catalog. |

---

## 🧪 Example

**📨 Input**

```text
Payment API errors for developers: E101 invalid card number; E102 card expired; E201 too many requests; E500 internal error.
```

**📬 Output**

```text
Error Catalog:
| Code | Meaning | Likely Cause | Fix |
| E101 | Card number is invalid | Typo or failed check digit | Ask the customer to re-enter the number. Do not retry automatically. |
| E102 | Card has expired | Expiry date in the past | Ask for a new card or date. |
| E201 | Too many requests | Request rate above the limit | Wait and retry with backoff, and reduce call rate. |
| E500 | Internal error | Problem on our side | Retry once after a short wait, then contact support with the request ID. |
Naming Pattern: E1xx card problems, E2xx rate and access, E5xx server errors. Keep the first digit as the group.
Gaps: No code for duplicate requests (suggest E202), declined payments, or invalid amounts. E101 and E102 are client errors, E500 is not.
```

---

## 💡 Tips

- Include HTTP status codes if you have them.
- Add known causes from past incidents.
- Keep the catalog next to your API reference.

---

## ⚠️ Limitations

- It does not know your internal system, so causes are likely, not certain.
- It cannot check which codes are really returned.
- Long catalogs may need splitting by service.

---

## 🔗 Related skills

- ⚙️ [Config File Explainer](../config-file-explainer/README.md) — Explains each setting in a config file and its risks
- ✅ [Code Review Checklist Builder](../code-review-checklist-builder/README.md) — Builds a code review checklist for your stack and team
- 🧬 [API Versioning Strategy Advisor](../api-versioning-strategy-advisor/README.md) — Compares API versioning approaches and recommends one

---

<div align="center">

[⬅️ Back to Developer Extras skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
