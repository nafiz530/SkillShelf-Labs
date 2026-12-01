<div align="center">

# 📋 Compliance Evidence Collector

**Lists the evidence an auditor will ask for and how to gather it.**

![Category](https://img.shields.io/badge/Category-Security%20%26%20Privacy-b91c1c?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Advanced-red?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/compliance-evidence-collector/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/compliance-evidence-collector/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/security-and-privacy/compliance-evidence-collector/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Give it a compliance framework and a control and get the list of evidence an auditor will ask for. Each item has a source system, an owner and a time period, with simple steps to export it with date stamps. You also see likely gaps before audit day. It is an audit readiness helper for SOC 2, ISO 27001 and similar frameworks.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/compliance-evidence-collector/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Name the framework, paste the control text and describe your tools and audit period. |

---

## 🧪 Example

**📨 Input**

```text
SOC 2 style. Control - user access is reviewed every quarter and access is removed within 1 business day of leaving. We use Google Workspace, a ticket system and an HR tool. Audit period is 12 months.
```

**📬 Output**

```text
Control Summary: Auditor must see that access reviews happened each quarter, were approved, and that leavers were removed within 1 business day.
Evidence List:
| Evidence | Source | Owner | Period |
|---|---|---|---|
| Four signed quarterly access reviews | Ticket system | Security lead | All 4 quarters |
| User lists at each review date | Google Workspace export | IT admin | Each quarter |
| Leaver list with end dates | HR tool | HR | 12 months |
| Deactivation timestamps for leavers | Google Workspace audit log | IT admin | 12 months |
How to Gather: Export each list as CSV with the date in the file name. Screenshot or export the audit log filtered to suspend events. Keep files in one folder per quarter.
Gaps and Risks: A review with no approver name or date, leavers removed after more than 1 business day, and users missing from exports.
Assumptions: 12-month period, one identity provider, and the auditor samples leavers rather than testing all.
```

---

## 💡 Tips

- Ask your auditor for their evidence request list.
- Collect evidence as you go, not at the end.
- Keep one folder per control and period.

---

## ⚠️ Limitations

- Auditors may ask for different evidence than the typical list.
- It cannot access your systems or verify evidence.
- It is not a substitute for a qualified auditor or consultant.

---

## 🔗 Related skills

- 🎲 [Incident Tabletop Exercise Builder](../incident-tabletop-exercise-builder/README.md) — Builds a tabletop exercise scenario to practice incident response
- 🔐 [Two-Factor Setup Guide](../two-factor-setup-guide/README.md) — Walks through turning on two-factor sign-in for key accounts
- 🔑 [Password Policy Writer](../password-policy-writer/README.md) — Drafts a clear password and access policy for a small team

---

<div align="center">

[⬅️ Back to Security & Privacy skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
