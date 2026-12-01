<div align="center">

# 🧪 Acceptance Criteria Tester

**Tests user story criteria for gaps and vague wording.**

![Category](https://img.shields.io/badge/Category-Product%20%26%20Project-0f766e?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Intermediate-orange?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/product-and-project/acceptance-criteria-tester/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/product-and-project/acceptance-criteria-tester/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/product-and-project/acceptance-criteria-tester/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste a user story and its acceptance criteria and get them tested for vague words, missing cases and untestable statements. The skill rewrites weak criteria as clear Given/When/Then or measurable checks and lists the open questions you must answer. It helps product owners, analysts and testers with backlog refinement and definition of ready.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/product-and-project/acceptance-criteria-tester/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the user story and its acceptance criteria. |

---

## 🧪 Example

**📨 Input**

```text
Story: As a user I want to reset my password so I can log in again.
Criteria: 1) Reset email arrives quickly. 2) The process is secure. 3) User can set a new password.
```

**📬 Output**

```text
Verdict: Needs work - 2 of 3 criteria cannot be tested.
Vague Wording: "quickly" has no time limit; "secure" has no checks.
Missing Cases: Unknown email address; expired link; reusing a used link; new password that breaks the password rules.
Rewritten Criteria:
1. Given a registered email, when the user requests a reset, then an email is sent within 60 seconds.
2. Given a reset link, when it is used once or after 30 minutes, then it is rejected with a message to request a new one.
3. Given a valid link, when the user enters a password that meets the rules, then it is saved and the user can log in.
4. Given an unknown email, when requested, then the same confirmation message is shown.
Open Questions: Is 60 seconds and 30 minutes acceptable to the business?
```

---

## 💡 Tips

- Include rules the system already has.
- Paste one story at a time.
- Confirm proposed numbers with the owner.

---

## ⚠️ Limitations

- It does not know your product's rules.
- It cannot run tests on the real system.
- Very large stories may need splitting first.

---

## 🔗 Related skills

- 🗺️ [Roadmap Update Writer](../roadmap-update-writer/README.md) — Writes a short roadmap update for stakeholders
- 🎤 [Stakeholder Q&A Prep](../stakeholder-q-a-prep/README.md) — Predicts tough stakeholder questions and drafts answers
- 🧭 [Product Discovery Planner](../product-discovery-planner/README.md) — Plans research steps to test an idea before building it

---

<div align="center">

[⬅️ Back to Product & Project skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
