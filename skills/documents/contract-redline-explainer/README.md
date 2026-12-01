<div align="center">

# 🖊️ Contract Redline Explainer

**Explains tracked changes in a contract and what each shift means.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/documents/contract-redline-explainer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/documents/contract-redline-explainer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/documents/contract-redline-explainer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste a contract with tracked changes or a redline and get an explanation of every edit. It numbers each change, restates it in plain language, explains the practical effect and rates who benefits. It also lists assumptions and ordered questions to ask, which makes contract redlines, markups and negotiation rounds easier to follow before you talk to a lawyer.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/documents/contract-redline-explainer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the redline with deletions and additions marked, and say which party you are. |

---

## 🧪 Example

**📨 Input**

```text
I am the client. Service agreement redline.
1. Liability is limited to [-twelve months of fees-][+three months of fees+].
2. Either party may terminate on [-60-][+30+] days notice.
3. [+This agreement renews automatically for 12 months unless cancelled 90 days before expiry.+]
```

**📬 Output**

```text
Overview
Three changes. The first and third favor the provider; the second is mixed. Treat change 1 as the priority.
Change Log
1. Liability cap drops from 12 months of fees to 3 months, so you could recover far less after a failure.
2. Termination notice drops from 60 to 30 days for both sides, so exit is faster but so is the provider's.
3. New auto-renewal for 12 months unless you cancel 90 days before expiry.
Who Benefits
1. Provider, high. 2. Mixed, medium. 3. Provider, medium (locks you in if you miss the date).
Assumptions
The cap covers all claims; no other clause overrides it; both parties can terminate without cause.
Questions
- Can the cap return to 12 months, or exclude data breaches?
- Can renewal require a reminder notice 120 days before expiry?
Informational only, not legal advice.
```

---

## 💡 Tips

- Mark deletions and additions clearly.
- Include the definitions the changes rely on.
- Say your top concern so the order of questions fits.

---

## ⚠️ Limitations

- It is not legal advice and cannot assess enforceability.
- It cannot see clauses you do not paste.
- Real negotiation strategy needs a qualified advisor.

---

## 🔗 Related skills

- ⚖️ [Contract Clause Comparer](../contract-clause-comparer/README.md) — Compares the same clause across drafts and shows the differences
- 🔒 [Privacy Policy Gap Checker](../privacy-policy-gap-checker/README.md) — Checks a privacy policy against what your product actually does
- 📝 [Meeting Minutes Formatter](../meeting-minutes-formatter/README.md) — Formats rough meeting notes into clean minutes with actions

---

<div align="center">

[⬅️ Back to Documents & Legal-Lite skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
