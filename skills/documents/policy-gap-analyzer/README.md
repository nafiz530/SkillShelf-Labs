<div align="center">

# 🔍 Policy Gap Analyzer

**Compares your policies to a standard and lists what is missing.**

![Category](https://img.shields.io/badge/Category-Documents%20%26%20Legal-Lite-9a3412?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Advanced-red?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/documents/policy-gap-analyzer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/documents/policy-gap-analyzer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/documents/policy-gap-analyzer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste your policy and the standard you want to measure it against, and get a gap analysis. Each requirement is marked Covered, Partial or Missing with the evidence found, then the gaps are ranked and fixes are proposed. Useful before an audit, a security review or a policy refresh.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/documents/policy-gap-analyzer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste your policy text and the standard or requirement list to compare against. |

---

## 🧪 Example

**📨 Input**

```text
Policy: Passwords must be at least 8 characters. Passwords are changed every 90 days. Standard to check: minimum length 12, MFA for admin accounts, no shared accounts, lockout after failed attempts.
```

**📬 Output**

```text
Coverage table:
| Requirement | Status | Policy evidence |
|---|---|---|
| Minimum length 12 | Partial | Says 8 characters; below 12 |
| MFA for admins | Missing | Not mentioned |
| No shared accounts | Missing | Not mentioned |
| Lockout after failed attempts | Missing | Not mentioned |

Top gaps:
1. MFA for admins (highest risk, low effort).
2. Shared accounts not prohibited.
3. Length below the standard.

Suggested fixes: Add "Administrator accounts must use multi-factor authentication." Add "Accounts are individual and must not be shared." Change 8 to 12. Add a lockout rule such as [N] failed attempts, value to be chosen.

Assumptions: Only the three policy lines were provided; other documents may cover lockout. Informational only; not an audit result.
```

---

## 💡 Tips

- Paste requirements as a list.
- Name your audit date.
- Include related documents if they exist.

---

## ⚠️ Limitations

- It is not an audit and cannot certify compliance.
- It only sees pasted text.
- Interpretation of a standard may need an expert.

---

## 🔗 Related skills

- 🛡️ [Compliance Checklist Builder](../compliance-checklist-builder/README.md) — Builds a compliance checklist from a stated rule or standard
- 📝 [Formal Letter Writer](../formal-letter-writer/README.md) — Writes clear formal letters for requests, applications and notices
- 📮 [Complaint Letter Writer](../complaint-letter-writer/README.md) — Writes firm, polite complaint letters with facts and a clear ask

---

<div align="center">

[⬅️ Back to Documents & Legal-Lite skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
