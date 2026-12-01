<div align="center">

# 🔒 Privacy Policy Gap Checker

**Checks a privacy policy against what your product actually does.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/documents/privacy-policy-gap-checker/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/documents/privacy-policy-gap-checker/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/documents/privacy-policy-gap-checker/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste your privacy policy and describe what your product really collects and shares, then get a gap table. It compares each policy claim with real behavior, flags missing disclosures and contradictions such as data sharing, analytics tools and retention periods, and ranks fixes by risk. It is useful for startups, app builders and website owners tidying up privacy documentation.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/documents/privacy-policy-gap-checker/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the policy text and list what data the product collects, shares and keeps. |

---

## 🧪 Example

**📨 Input**

```text
POLICY - We collect your email address only. We never sell your data. We delete data on request.
PRODUCT - Collects email, device ID and approximate location. Uses an analytics SDK. Shares device ID with an ad network. Keeps data 3 years. No deletion form exists yet.
```

**📬 Output**

```text
Gap Table
| Practice | Policy says | Status |
| Device ID and location | Email only | Missing |
| Analytics SDK | Not mentioned | Missing |
| Sharing with ad network | Never sell data | Contradicted or unclear |
| 3-year retention | Not mentioned | Missing |
| Deletion on request | Promised | Not backed by a process |
Missing Disclosures
Device ID, location, analytics tool, ad network sharing and retention period.
Priority Fixes
1. High - disclose ad network sharing and clarify the no-sell statement.
2. High - list all data types collected.
3. Medium - state the retention period; build the deletion process or edit the promise.
Assumptions
Sharing a device ID may count as selling in some places; no children are in the audience.
Informational only, not legal advice or a compliance audit.
```

---

## 💡 Tips

- List every third-party tool, even analytics and fonts.
- Include retention and deletion practices.
- Say which regions and audiences you serve.

---

## ⚠️ Limitations

- It is not legal advice or a compliance audit.
- It cannot inspect your code or network traffic.
- It only knows the practices you describe.

---

## 🔗 Related skills

- 🖊️ [Contract Redline Explainer](../contract-redline-explainer/README.md) — Explains tracked changes in a contract and what each shift means
- 🗄️ [Records Retention Policy Writer](../records-retention-policy-writer/README.md) — Drafts a retention schedule by record type with review rules
- 💌 [Formal Invitation Writer](../formal-invitation-writer/README.md) — Writes formal invitations for events, with all key details

---

<div align="center">

[⬅️ Back to Documents & Legal-Lite skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
