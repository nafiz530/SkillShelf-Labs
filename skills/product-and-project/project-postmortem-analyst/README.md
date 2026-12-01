<div align="center">

# 🔍 Project Postmortem Analyst

**Reviews a finished project and extracts lessons and process changes.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/product-and-project/project-postmortem-analyst/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/product-and-project/project-postmortem-analyst/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/product-and-project/project-postmortem-analyst/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Share the story of a finished project and get a structured, blameless postmortem. The skill compares plan and outcome, finds root causes with a simple five whys approach, and turns lessons learned into ranked process changes with owners. It suits project retrospectives, post-incident reviews, lessons-learned reports and delivery improvement.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/product-and-project/project-postmortem-analyst/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe what was planned, what actually happened and where things went wrong. |

---

## 🧪 Example

**📨 Input**

```text
App update planned for 10 weeks, shipped in 16. Designs arrived in week 4 instead of week 1. Sales added 3 features in week 6. Testing found a major bug in week 14 because test devices were not available until then. Team was stressed but customers liked the result.
```

**📬 Output**

```text
Plan vs Outcome: Planned 10 weeks, delivered in 16 (6 weeks late, 60% over). Customers responded well, so quality of the result was good.
Root Causes:
- Late designs: no design deadline tied to the start date. Cause: design was not scheduled as a dependency.
- Added features: no change process after scope was set. Cause: no one owned scope decisions.
- Late bug: test devices arrived in week 14. Cause: test needs were not planned at kickoff (hypothesis: budget approval was slow).
Lessons: Keep the strong customer focus. Change how dependencies and scope are managed.
Process Changes:
1. Add a scope change rule with a named owner. Owner: product lead. Check: all changes logged next project.
2. Put design and test environment dates in the kickoff plan. Owner: project manager.
3. Start device testing by the midpoint. Owner: QA lead.
```

---

## 💡 Tips

- Include dates and numbers, not only feelings.
- Mention what went well, not just problems.
- Review the changes with the team before adopting.

---

## ⚠️ Limitations

- It only sees one side of the story you tell.
- Root causes are informed guesses until the team confirms.
- It cannot measure whether the changes worked.

---

## 🔗 Related skills

- 📡 [Stakeholder Communication Planner](../stakeholder-communication-planner/README.md) — Maps stakeholders and plans who hears what, when and how
- 🚦 [Release Readiness Reviewer](../release-readiness-reviewer/README.md) — Checks a release against a readiness list and gives a go or no-go
- ✅ [Action Item Extractor](../action-item-extractor/README.md) — Pulls owners, tasks and due dates out of notes or chats

---

<div align="center">

[⬅️ Back to Product & Project skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
