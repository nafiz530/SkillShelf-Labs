<div align="center">

# 🧩 Document Template Standardizer

**Turns several similar documents into one consistent template.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/documents/document-template-standardizer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/documents/document-template-standardizer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/documents/document-template-standardizer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste several similar documents and get one consistent template. It compares headings and fields, finds the shared structure, merges near-duplicate section names and orders everything in a logical flow. It also gives a mapping from old headings to new ones, lists gaps and conflicts, and adds a short fill-in guide for document standardization, report formatting and form cleanup.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/documents/document-template-standardizer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste two to five similar documents, or just their headings, and say what they are for. |

---

## 🧪 Example

**📨 Input**

```text
Report A headings - Progress, Blockers, Next Steps. Report B headings - Status, Risks, Plan, Budget. Report C headings - Update, Issues, Next, Owner. All are weekly project status reports.
```

**📬 Output**

```text
Template
1. Status - [one-sentence overall status]
2. Progress - [what was done]
3. Risks and Blockers - [what could slow us]
4. Next Steps - [plan for next week]
5. Owner - [name]; Budget - [optional]
Field Mapping
- Progress, Status, Update -> Progress (Status holds the one-line summary)
- Blockers, Risks, Issues -> Risks and Blockers
- Next Steps, Plan, Next -> Next Steps
- Owner -> Owner; Budget -> Budget (optional)
Gaps
- Only report B has Budget and only report C has Owner; decide whether both are required.
- No report has a date field; consider adding one.
Fill-in Guide
Keep Status to one sentence, list at most five bullets under Progress, and give each risk an owner.
```

---

## 💡 Tips

- Include real examples, not only the headings.
- Say which sections are mandatory.
- Test the template on one new document before rolling out.

---

## ⚠️ Limitations

- It cannot judge which structure is best for your audience.
- It standardizes structure, not wording or tone.
- Very different documents may not fit one template.

---

## 🔗 Related skills

- 🏘️ [Lease Plain-Language Summarizer](../lease-plain-language-summarizer/README.md) — Explains a lease in plain words and flags clauses to ask about
- ⚖️ [Contract Clause Comparer](../contract-clause-comparer/README.md) — Compares the same clause across drafts and shows the differences
- 🔒 [Privacy Policy Gap Checker](../privacy-policy-gap-checker/README.md) — Checks a privacy policy against what your product actually does

---

<div align="center">

[⬅️ Back to Documents & Legal-Lite skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
