<div align="center">

# 🏢 Vendor Risk Assessor

**Scores a vendor's security answers and lists follow-up questions.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/vendor-risk-assessor/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/vendor-risk-assessor/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/security-and-privacy/vendor-risk-assessor/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Score a vendor's security answers and decide what to ask next. It rates areas like encryption, access control, incident response and certifications on a consistent scale, then lists strengths, gaps and evidence-based follow-up questions. It is built for vendor due diligence and third-party risk reviews.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/vendor-risk-assessor/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the vendor's security answers and say what data they will handle. |

---

## 🧪 Example

**📨 Input**

```text
Vendor will store customer names and emails. They say data is encrypted at rest and in transit, staff use shared admin logins, they have no written incident response plan, and they hold an independent security certification.
```

**📬 Output**

```text
Score
| Area | Score | Reason |
| Encryption | 4/5 | At rest and in transit, key handling unknown |
| Access control | 3/5 | Shared admin logins |
| Incident response | 2/5 | No written plan |
| Certifications | 4/5 | Independent certification, scope unverified |
Total 13 of 20 (65 percent).
Strengths
- Encryption and an independent certification.
Gaps
- No written incident response plan and shared admin logins.
Follow-up Questions
- Can you share the certificate and its scope? How are admin logins replaced with named accounts? What is your breach notice timeline?
Assumptions
- Equal weighting; data is moderately sensitive. Suggested decision is proceed with conditions, pending the follow-ups.
```

---

## 💡 Tips

- Include the questionnaire text, not just the summary.
- State how critical the vendor is.
- Ask for evidence such as certificates and policies.

---

## ⚠️ Limitations

- It cannot verify vendor claims.
- Scores are a guide and not a formal rating.
- It does not cover contract or legal terms.

---

## 🔗 Related skills

- 🧱 [Zero Trust Roadmap Planner](../zero-trust-roadmap-planner/README.md) — Plans a staged move toward zero trust with quick wins first
- 🌐 [Safe Browsing Checklist](../safe-browsing-checklist/README.md) — Gives a short checklist for safer browsing, downloads and extensions
- 🙈 [Social Media Privacy Audit](../social-media-privacy-audit/README.md) — Walks through privacy settings on a platform and what to switch off

---

<div align="center">

[⬅️ Back to Security & Privacy skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
