<div align="center">

# 🧾 Privacy Impact Quick Check

**Screens a feature for personal-data risks and suggests safeguards.**

![Category](https://img.shields.io/badge/Category-Security%20%26%20Privacy-b91c1c?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Intermediate-orange?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/privacy-impact-quick-check/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/privacy-impact-quick-check/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/security-and-privacy/privacy-impact-quick-check/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Run a quick privacy impact check on a feature before you build or ship it. It maps the personal data involved, rates risk, and suggests safeguards like data minimization, consent, encryption and retention limits. It is a fast screening step to catch problems early, not a full privacy impact assessment.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/privacy-impact-quick-check/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe the feature, the personal data it uses, why, who sees it and how long you keep it. |

---

## 🧪 Example

**📨 Input**

```text
Feature: save running routes with exact GPS points, keep them forever, and share them with an ad partner to show local offers. Stored in our cloud database. Users are adults.
```

**📬 Output**

```text
Data Map
| Data | Purpose | Retention |
| Exact GPS route | Show route history | Forever (not set) |
| Route shared with ad partner | Local ads | Unknown |
Risk Level: High. Precise location can reveal home, work and habits, and sharing it for ads goes beyond the main purpose.
Safeguards
- Make ad sharing a separate opt-in, off by default.
- Trim route start and end points near home, and store coarse location for ads.
- Set a retention period and let users delete routes.
- Encrypt the stored routes and limit staff access.
Questions
- What does the partner do with the data, and is there a contract?
- Is a formal assessment needed under local rules? Ask your privacy lead.
```

---

## 💡 Tips

- List every data field, even minor ones.
- Say who receives the data, including vendors.
- Note if users can see, export or delete their data.

---

## ⚠️ Limitations

- It is a screening tool and not a formal assessment.
- It cannot judge local law.
- It relies on the details you provide.

---

## 🔗 Related skills

- 📣 [Data Breach Notice Drafter](../data-breach-notice-drafter/README.md) — Drafts a plain notice to affected users (informational, not legal advice)
- 🔄 [API Key Rotation Planner](../api-key-rotation-planner/README.md) — Plans how to rotate keys safely without breaking services
- 🧪 [Pen Test Report Reader](../pen-test-report-reader/README.md) — Explains a penetration test report and orders fixes by risk

---

<div align="center">

[⬅️ Back to Security & Privacy skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
