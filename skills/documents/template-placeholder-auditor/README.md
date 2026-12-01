<div align="center">

# 🔍 Template Placeholder Auditor

**Finds unfilled placeholders and inconsistent fields in a document.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/documents/template-placeholder-auditor/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/documents/template-placeholder-auditor/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/documents/template-placeholder-auditor/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste a letter, contract draft, email or form and get a list of every blank, placeholder and mismatch. It catches things like leftover [Client Name] tags, TBD and XXX markers, and a date or name that appears in two different versions. It works as a pre-send proofreading check for templates, mail merges and reused documents.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/documents/template-placeholder-auditor/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the full document text, and say which placeholder style you use if you know it. |

---

## 🧪 Example

**📨 Input**

```text
Dear [Client Name],
Thank you for choosing Harbor Lane Studio. Your project starts on 3 March 2027 and the first invoice of $1,200 is due {{due_date}}.
Mr. Patel, please confirm by TBD. Ms. Patel will be your contact.
Reminder, the start date is March 4, 2027.
Regards, XXX
```

**📬 Output**

```text
Unfilled Placeholders (4)
1. [Client Name] in the greeting
2. {{due_date}} in line 2
3. TBD after "confirm by"
4. XXX in the sign-off
Inconsistent Fields
- Start date is "3 March 2027" in line 2 but "March 4, 2027" in the last line (one day apart).
- "Mr. Patel" and "Ms. Patel" may be the same person or two people.
- Date formats mix day-first and month-first.
Suggested Fixes: Fill the 4 blanks; confirm the true start date (3 or 4 March); confirm Patel's title or use the full name; use one date format, such as 3 March 2027.
Ready To Send?: No - 4 placeholders and 3 conflicts remain.
```

---

## 💡 Tips

- Run it on the final version, not the first draft.
- Tell it which facts must match, such as price and dates.
- Re-run after fixing to confirm nothing is left.

---

## ⚠️ Limitations

- It cannot tell if a correct-looking value is actually true.
- It only sees the pasted text, not hidden fields or formatting.
- Tables and long documents may need to be pasted in parts.

---

## 🔗 Related skills

- 📋 [Policy Summary One-Pager](../policy-summary-one-pager/README.md) — Condenses a policy into a one-page summary for staff
- 🏠 [Rental Notice Letter Writer](../rental-notice-letter-writer/README.md) — Drafts a clear rental notice or request letter (not legal advice)
- 📄 [Cover Page Writer](../cover-page-writer/README.md) — Writes a clean cover page for a report or proposal

---

<div align="center">

[⬅️ Back to Documents & Legal-Lite skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
