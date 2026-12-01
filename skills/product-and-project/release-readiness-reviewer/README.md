<div align="center">

# 🚦 Release Readiness Reviewer

**Checks a release against a readiness list and gives a go or no-go.**

![Category](https://img.shields.io/badge/Category-Product%20%26%20Project-0f766e?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Advanced-red?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/product-and-project/release-readiness-reviewer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/product-and-project/release-readiness-reviewer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/product-and-project/release-readiness-reviewer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste the state of your release and get a structured go or no-go review. The skill checks tests, open bugs, rollback plans, monitoring, support readiness and communication, then rates each as ready, risk or blocker. It is useful for release management, launch checklists, deployment reviews, change approval boards and product launches.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/product-and-project/release-readiness-reviewer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe the release and the status of tests, bugs, rollback, monitoring and communication. |

---

## 🧪 Example

**📨 Input**

```text
Releasing the new checkout flow Thursday to all users. Automated tests pass. One open bug: card payments fail on one older browser (about 4% of users). Rollback script exists but has not been tried. Alerts are set for errors. Support has not been told yet.
```

**📬 Output**

```text
Checklist:
| Area | Status | Evidence |
|---|---|---|
| Tests | Ready | Automated tests pass |
| Known bugs | Blocker | Card payments fail on an older browser, about 4% of users |
| Rollback | Risk | Script exists but untested |
| Monitoring | Ready | Error alerts set |
| Support and comms | Risk | Support not informed |
Blockers: The payment bug blocks checkout for about 4% of users on a revenue-critical path.
Decision: No-go for Thursday. Payments are broken for a known group and rollback is unproven.
To Reach Go:
1. Fix or hide the new flow for the affected browser (dev lead).
2. Run the rollback in a test environment (ops).
3. Brief support before release (support lead).
Assumptions: 4% figure is from the notes; no staged rollout is planned.
```

---

## 💡 Tips

- Paste your own checklist if you have one.
- Give numbers on affected users for bugs.
- Say if you can roll out to a small group first.

---

## ⚠️ Limitations

- It cannot verify any status you report.
- It does not know your company's release policy.
- It reviews readiness but does not run tests.

---

## 🔗 Related skills

- 🔍 [Project Postmortem Analyst](../project-postmortem-analyst/README.md) — Reviews a finished project and extracts lessons and process changes
- 📝 [User Story Writer](../user-story-writer/README.md) — Writes user stories with acceptance criteria from a plain request
- 📣 [Status Update Writer](../status-update-writer/README.md) — Writes a short project status update: progress, risks and next steps

---

<div align="center">

[⬅️ Back to Product & Project skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
