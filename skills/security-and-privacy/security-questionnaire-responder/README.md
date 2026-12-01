<div align="center">

# 📋 Security Questionnaire Responder

**Drafts honest answers to vendor security questionnaires from your facts.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/security-questionnaire-responder/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/security-questionnaire-responder/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/security-and-privacy/security-questionnaire-responder/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste a vendor security questionnaire and your real security facts to get draft answers for due diligence and compliance requests. Each answer is honest and specific, with notes on supporting evidence, partial answers and gaps. It helps small companies reply to customer security reviews faster without overstating controls like SOC 2 or ISO 27001.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/security-questionnaire-responder/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the questionnaire questions and a bullet list of your true security practices. |

---

## 🧪 Example

**📨 Input**

```text
Facts: Staff use SSO with MFA. Data is encrypted in transit with TLS 1.2+ and at rest with the cloud provider default. No SOC 2 yet; audit planned next year. Backups run daily; restores have never been tested.
Questions: 1) Is MFA enforced? 2) Do you hold SOC 2? 3) Are backup restores tested?
```

**📬 Output**

```text
Answers:
1. MFA enforced: Yes. Staff sign in through SSO with MFA.
2. SOC 2: No. We do not hold a SOC 2 report. An audit is planned for next year.
3. Backup restores tested: No. Backups run daily, but restore tests have not been done yet.
Evidence Needed:
- Q1: SSO or MFA policy screenshot showing it is required.
- Q2: A written audit plan or readiness assessment, if one exists.
- Q3: None yet; a documented restore test would support this later.
Gaps: Restore testing has never been done. Confirm whether MFA covers contractors and shared accounts.
Assumptions: "Staff" includes all employees; the cloud default encryption applies to every datastore.
```

---

## 💡 Tips

- List certifications you do not have so answers are honest.
- Name an owner for each gap.
- Keep an answer library for next time.

---

## ⚠️ Limitations

- It can only answer from the facts you provide.
- It is not legal or compliance advice.
- Contract wording may need review from a legal or security lead.

---

## 🔗 Related skills

- 🗺️ [Threat Model Sketcher](../threat-model-sketcher/README.md) — Maps assets, entry points and threats for a system using a simple STRIDE pass
- 🔐 [Access Review Auditor](../access-review-auditor/README.md) — Reviews a list of roles and permissions for least-privilege problems
- 🎣 [Phishing Email Spotter](../phishing-email-spotter/README.md) — Checks a pasted message for phishing signs and says what to do next

---

<div align="center">

[⬅️ Back to Security & Privacy skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
