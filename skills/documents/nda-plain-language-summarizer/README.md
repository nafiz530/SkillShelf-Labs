<div align="center">

# 🔏 NDA Plain-Language Summarizer

**Summarizes an NDA in plain words and flags unusual clauses.**

![Category](https://img.shields.io/badge/Category-Documents%20%26%20Legal-Lite-9a3412?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Intermediate-orange?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/documents/nda-plain-language-summarizer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/documents/nda-plain-language-summarizer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/documents/nda-plain-language-summarizer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste an NDA or its main clauses and get a plain-language summary of what you would be agreeing to. It highlights unusual, one-sided or very broad clauses such as long terms, missing exclusions and heavy penalties, and lists questions to raise. It is a reading aid for a confidentiality agreement, not legal advice.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/documents/nda-plain-language-summarizer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the NDA text, and say whether you are sharing or receiving the information. |

---

## 🧪 Example

**📨 Input**

```text
1. Confidential Information means any information disclosed by either party in any form. 2. The receiving party shall not disclose it for ten (10) years from the Effective Date. 3. Breach entitles the disclosing party to liquidated damages of $50,000 per incident.
```

**📬 Output**

```text
Plain summary: A mutual NDA. Each side promises to keep the other's information secret.

Key terms:
- What is covered: any information shared in any form.
- Duration: 10 years from the start date.
- Exclusions: none stated in these clauses.

Flags:
- "any information ... in any form" is very broad and has no exclusions for public or already-known information.
- 10 years is long; 2-5 years is common unless trade secrets are involved.
- $50,000 per incident as fixed damages may be a penalty and applies to every breach, however small.

Questions to ask: Can we add standard exclusions (public, already known, independently developed)? Can the term be shortened? Is the $50,000 per incident figure negotiable?

Informational only. This is not legal advice; have a lawyer review before signing.
```

---

## 💡 Tips

- Paste the whole document for better flags.
- Say what you will actually share.
- Take the question list to a lawyer.

---

## ⚠️ Limitations

- It is not legal advice and cannot judge enforceability.
- It cannot know your jurisdiction's rules.
- It sees only the text you paste.

---

## 🔗 Related skills

- 📋 [SOP Writer](../sop-writer/README.md) — Writes standard operating procedures with roles, steps and checks
- 🔀 [Document Version Comparer](../document-version-comparer/README.md) — Compares two versions of a document and lists every meaningful change
- 📘 [Employee Handbook Drafter](../employee-handbook-drafter/README.md) — Drafts handbook sections with clear policies and plain language

---

<div align="center">

[⬅️ Back to Documents & Legal-Lite skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
