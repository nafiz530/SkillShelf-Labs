<div align="center">

# 📋 Task Planner

**Breaks a big goal into small ordered tasks with estimates and a first step for today.**

![Category](https://img.shields.io/badge/Category-Productivity-orange?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Beginner-brightgreen?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/productivity/task-planner/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/productivity/task-planner/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/productivity/task-planner/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

"Ship a portfolio site" becomes milestones, and milestones become tasks small enough to finish in one sitting. The Task Planner skill first pins the finish line — one observable end state, not a vibe — then splits the goal into three to five milestones in the order things must happen, and under each, lists small tasks with honest size guesses (S = 15-30 minutes, M = 30-60 minutes, L = 1-2 hours) and their dependencies, so the cheap blocking stuff floats to the top. The total load is checked against the hours you actually have: if it does not fit, scope gets cut and the cut is named, not hidden. And the plan ends with the most valuable line in productivity: a 10-15 minute first step you can start today, chosen to produce visible progress, because plans that start the same day they are made survive.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/productivity/task-planner/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** your goal, your deadline, and your honest available hours. |

---

## 🧪 Example

**📨 Input**

```text
Goal: ship a portfolio site to show my design work
Time: 3 weekends (plus maybe an evening or two)
Have: 4 finished projects, photos of 2, no site yet
```

**📬 Output**

```text
Finish line: a public link I'd send a hiring manager,
with 4 projects each one click deep.

The path:
| Milestone | Task | Size | Depends on |
| Pick direction | Shortlist 5 portfolios you like | S | — |
| Pick direction | Write the one sentence at the top | S | — |
| Build pages | Write 4 project blurbs (what+result) | M | direction |
| Build pages | Draft each project page (photos + blurb) | M | blurbs |
| Build pages | Home page: name, sentence, 4 links | M | blurbs |
| Polish & deploy | Pick a template / builder | S | direction |
| Polish & deploy | Mobile check + fix spacing | S | pages |
| Polish & deploy | Custom domain + deploy | M | polish |

This week's realistic load: milestone 1 + blurbs (≈4 h).

First step today (15 min): write the one sentence your home
page will say, under 20 words. It decides everything after.

Cut for now: a blog section — it does not serve the finish
line; add it after the site is live.
```

*(Example output from a real run.)*

---

## 💡 Tips

- State the finish line in the paste if you can; a measurable one beats "done".
- Give real available hours; the plan bends to your calendar, not to optimism.
- When a task keeps slipping, ask for it to be split rather than rescheduled.

---

## ⚠️ Limitations

- It plans your work; it cannot do the work or guard your calendar.
- Tasks that depend on other people are marked, not controlled.

---

## 🔗 Related skills

- ⚖️ [Decision Helper](../decision-helper/README.md) — when the plan forks and you must choose
- 🧹 [Meeting Notes Cleaner](../meeting-notes-cleaner/README.md) — feed its action items straight into a plan
- 🔄 [Weekly Review Workflow](../weekly-review-workflow/README.md) — the weekly checkpoint this plan deserves

---

<div align="center">

[⬅️ Back to Productivity skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
