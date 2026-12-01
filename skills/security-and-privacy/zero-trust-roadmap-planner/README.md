<div align="center">

# 🧱 Zero Trust Roadmap Planner

**Plans a staged move toward zero trust with quick wins first.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/zero-trust-roadmap-planner/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/zero-trust-roadmap-planner/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/security-and-privacy/zero-trust-roadmap-planner/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Build a staged zero trust roadmap tailored to your organization. It looks at identity, devices, network, applications and data, then orders the work with quick wins first and measurable goals for each phase. Trade-offs and assumptions are listed so you can plan time, cost and user impact.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/zero-trust-roadmap-planner/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe your organization size, sign-in methods, devices, main systems and known security gaps. |

---

## 🧪 Example

**📨 Input**

```text
60-person company, cloud apps plus an office server. Staff sign in with passwords only. Two shared admin accounts. Laptops are not managed. Office network is flat. One IT person part-time.
```

**📬 Output**

```text
Current State: Password-only sign-in, shared admin accounts, unmanaged laptops and a flat network. Identity is the weakest point.
Quick Wins
- Turn on multi-factor sign-in for all staff, admins first.
- Replace shared admin accounts with named accounts.
Phases
- Phase 1 (0-3 months) Identity: single sign-on and MFA. Measure: 100 percent of accounts on MFA.
- Phase 2 (3-9 months) Devices: enroll laptops, require updates and disk encryption. Measure: share of compliant devices.
- Phase 3 (9-18 months) Network and data: segment the office server, limit access by role. Measure: apps reached only by named users.
Trade-offs
- MFA adds a sign-in step. Device management needs admin time, which a part-time person lacks.
Assumptions
- Budget is modest and cloud apps support single sign-on.
```

---

## 💡 Tips

- Share team size, since it limits what is realistic.
- Name any compliance requirement.
- Tell it which incident or gap worries you most.

---

## ⚠️ Limitations

- It cannot assess your real environment.
- Timelines are estimates and need local judgment.
- It does not compare specific vendor products in depth.

---

## 🔗 Related skills

- 🧪 [Pen Test Report Reader](../pen-test-report-reader/README.md) — Explains a penetration test report and orders fixes by risk
- 🏢 [Vendor Risk Assessor](../vendor-risk-assessor/README.md) — Scores a vendor's security answers and lists follow-up questions
- 📶 [Public Wi-Fi Safety Guide](../public-wi-fi-safety-guide/README.md) — Explains the real risks of public Wi-Fi and simple ways to reduce them

---

<div align="center">

[⬅️ Back to Security & Privacy skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
