<div align="center">

# 🧮 Assessment Blueprint Designer

**Plans a test so coverage and difficulty match what was taught.**

![Category](https://img.shields.io/badge/Category-Teaching%20%26%20Education-7c3aed?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Advanced-red?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/teaching/assessment-blueprint-designer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/teaching/assessment-blueprint-designer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/teaching/assessment-blueprint-designer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

This skill creates a test blueprint, also called a table of specifications, before you write a single question. It weights topics by teaching time, splits items by difficulty and checks that totals add up. The result helps teachers build fair, balanced unit tests that match what students were taught.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/teaching/assessment-blueprint-designer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Type your topics, days taught per topic, total items and the difficulty mix you want. |

---

## 🧪 Example

**📨 Input**

```text
Grade 6 maths unit test, 30 items. Fractions taught 4 days, decimals 3 days, ratios 3 days. Use 40 percent easy, 40 percent medium, 20 percent hard.
```

**📬 Output**

```text
Blueprint Table:
| Topic | Days | Items | Easy | Medium | Hard |
|---|---|---|---|---|---|
| Fractions | 4 | 12 | 5 | 5 | 2 |
| Decimals | 3 | 9 | 4 | 3 | 2 |
| Ratios | 3 | 9 | 3 | 4 | 2 |
| Total | 10 | 30 | 12 | 12 | 6 |
Difficulty Mix: 12 easy (40 percent), 12 medium (40 percent), 6 hard (20 percent).
Coverage Check: Items follow teaching days (4/10 x 30 = 12, 3/10 x 30 = 9). Row and column totals both equal 30.
Assumptions: Teaching days reflect importance, all items are worth equal points, and hard items are spread evenly. Trade-off - nine items per smaller topic gives decent evidence but little room for extended problems.
```

---

## 💡 Tips

- Give honest days taught, not planned days.
- Ask for item types if mixing multiple choice and written.
- Check totals match the exam time.

---

## ⚠️ Limitations

- It cannot judge the quality of your final questions.
- Equal point values are assumed unless stated.
- It does not match a specific exam board format.

---

## 🔗 Related skills

- 🎒 [Substitute Teacher Plan Writer](../substitute-teacher-plan-writer/README.md) — Writes a clear one-day plan a substitute can follow
- 🛟 [Intervention Plan Builder](../intervention-plan-builder/README.md) — Builds a support plan for a struggling learner with tracking steps
- 🧊 [Icebreaker Activity Generator](../icebreaker-activity-generator/README.md) — Suggests quick icebreakers fitted to age, group size and time

---

<div align="center">

[⬅️ Back to Teaching & Education skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
