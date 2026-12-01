<div align="center">

# 🔀 Document Version Comparer

**Compares two versions of a document and lists every meaningful change.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/documents/document-version-comparer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/documents/document-version-comparer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/documents/document-version-comparer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste two versions of a document and get a clear list of what changed. It sorts differences into added, removed and changed text, separates meaningful edits like numbers and deadlines from cosmetic ones, and explains the impact. Useful for contract redlines, policy updates, essays and draft reviews.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/documents/document-version-comparer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the old version as A and the new version as B, and say which changes matter most. |

---

## 🧪 Example

**📨 Input**

```text
A: Payment is due within 30 days. Late fee 1% per month. Either party may cancel with 14 days notice.
B: Payment is due within 15 days. Late fee 1.5% per month. Either party may terminate with 14 days' written notice.
```

**📬 Output**

```text
Overall: Small edit with 3 meaningful changes, all about payment and notice.

Meaningful changes:
| Where | Old | New | Impact |
|---|---|---|---|
| Payment due | 30 days | 15 days | Payer has half the time; higher risk of late fees |
| Late fee | 1% per month | 1.5% per month | Fee is 50% higher |
| Notice | 14 days notice | 14 days' written notice | Notice must now be in writing |

Cosmetic changes: "cancel" became "terminate" (likely the same meaning, but confirm).

Check these: Whether "written" includes email, and whether the 15-day change was agreed.
```

---

## 💡 Tips

- Label the versions clearly.
- Paste plain text for best results.
- Tell it to focus on numbers or obligations.

---

## ⚠️ Limitations

- It compares only the text you paste, not formatting or images.
- It may miss changes in very long documents.
- It does not judge legal effect.

---

## 🔗 Related skills

- 🔏 [NDA Plain-Language Summarizer](../nda-plain-language-summarizer/README.md) — Summarizes an NDA in plain words and flags unusual clauses
- 🧾 [Freelance Agreement Outliner](../freelance-agreement-outliner/README.md) — Outlines the clauses a freelance agreement should cover (not legal advice)
- 🛡️ [Compliance Checklist Builder](../compliance-checklist-builder/README.md) — Builds a compliance checklist from a stated rule or standard

---

<div align="center">

[⬅️ Back to Documents & Legal-Lite skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
