<div align="center">

# ✅ Document Approval Workflow Designer

**Designs who reviews and approves a document and in what order.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/documents/document-approval-workflow-designer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/documents/document-approval-workflow-designer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/documents/document-approval-workflow-designer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Describe the document you need approved and the people available, and get a complete approval workflow. It sets tiers by risk, picks reviewers and a final approver, adds time limits, and covers delays, absences and rejections. The output is a practical sign-off process design with listed assumptions and trade-offs for contracts, policies, reports and similar documents.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/documents/document-approval-workflow-designer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe the document type, who is involved, the risks, and what is slow today. |

---

## 🧪 Example

**📨 Input**

```text
Company of 40. Vendor contracts go to our CEO for every signature, even small ones, and it takes about two weeks. We have an office manager, a finance lead, a part-time lawyer and the CEO. Most contracts are under $5,000.
```

**📬 Output**

```text
Assumptions: about 10 contracts a month; most under $5,000; the lawyer is available two days a week; the CEO travels often.
Approval Stages:
| Tier | Value | Reviewers | Final approver | Time limit |
| Low | under $5,000 | Finance lead | Office manager | 2 days |
| Medium | $5,000 to $25,000 | Finance lead and lawyer in parallel | CEO | 5 days |
| High | over $25,000 or unusual terms | Finance lead then lawyer | CEO | 7 days |
Escalation Rules: No action after the time limit sends a reminder, then the finance lead steps in as fallback for Low and Medium. Rejections go back to the requester with written reasons and restart only the rejected stage.
Trade-offs: Moves about 80% of contracts off the CEO, which saves days, but gives the office manager signing power, so monthly spot checks are needed. Watch median days to sign after 30 days.
```

---

## 💡 Tips

- Give real approval values or risk levels.
- Name who is often absent.
- Ask for a lighter version if the team is small.

---

## ⚠️ Limitations

- It does not know your company rules or legal duties.
- It cannot set up the workflow in your tools.
- Numbers like tier limits are suggestions to confirm.

---

## 🔗 Related skills

- 🏠 [Rental Notice Letter Writer](../rental-notice-letter-writer/README.md) — Drafts a clear rental notice or request letter (not legal advice)
- 📄 [Cover Page Writer](../cover-page-writer/README.md) — Writes a clean cover page for a report or proposal
- 🔍 [Template Placeholder Auditor](../template-placeholder-auditor/README.md) — Finds unfilled placeholders and inconsistent fields in a document

---

<div align="center">

[⬅️ Back to Documents & Legal-Lite skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
