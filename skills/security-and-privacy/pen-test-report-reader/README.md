<div align="center">

# 🧪 Pen Test Report Reader

**Explains a penetration test report and orders fixes by risk.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/pen-test-report-reader/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/pen-test-report-reader/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/security-and-privacy/pen-test-report-reader/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste a penetration test report and get a plain-language explanation and a prioritized fix plan. Findings are ranked by severity, exposure and effort, with quick wins highlighted and assumptions listed. It helps teams turn a long vulnerability report into a clear remediation order.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/pen-test-report-reader/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the pen test findings with severity and affected systems, plus which systems are internet-facing. |

---

## 🧪 Example

**📨 Input**

```text
Findings. 1) SQL injection in /login, Critical, production. 2) Default admin password on staging server, High. 3) TLS 1.0 enabled, Medium, production. 4) Server version shown in error pages, Low. Team of 3 developers.
```

**📬 Output**

```text
Summary
Four findings. One lets an attacker read or change database data through the login form. The rest are weaker but cheap to fix.
Fix Order
| Rank | Finding | Risk | Effort |
| 1 | SQL injection in /login | Critical | Medium |
| 2 | Default admin password on staging | High | Low |
| 3 | TLS 1.0 enabled | Medium | Low |
| 4 | Server version in errors | Low | Low |
Do 2 and 3 today, since they are quick. Start 1 immediately and release the fix as soon as it is tested, using parameterized queries.
Assumptions
- Staging holds real or copied data, and is reachable from outside.
Open Questions
- Can the testers confirm what data was reachable through the injection?
```

---

## 💡 Tips

- Include the tester's severity ratings.
- Say what is internet-facing.
- Share your team size so effort estimates fit.

---

## ⚠️ Limitations

- It cannot verify findings or retest fixes.
- Ranking depends on the exposure details you give.
- It is not a replacement for the testing firm or your security lead.

---

## 🔗 Related skills

- 📝 [Security Awareness Quiz Maker](../security-awareness-quiz-maker/README.md) — Builds a short staff quiz on phishing, passwords and safe habits
- 🧱 [Zero Trust Roadmap Planner](../zero-trust-roadmap-planner/README.md) — Plans a staged move toward zero trust with quick wins first
- 🌐 [Safe Browsing Checklist](../safe-browsing-checklist/README.md) — Gives a short checklist for safer browsing, downloads and extensions

---

<div align="center">

[⬅️ Back to Security & Privacy skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
