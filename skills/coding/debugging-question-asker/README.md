<div align="center">

# 🐞 Debugging Question Asker

**Asks the right questions one at a time to help you find a bug yourself.**

![Category](https://img.shields.io/badge/Category-Coding-blue?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Intermediate-orange?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/debugging-question-asker/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/debugging-question-asker/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/coding/debugging-question-asker/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Instead of dumping a solution, this skill helps you find your own bug by asking one focused question at a time. Each question comes with the reason and a small experiment, such as a print statement or a smaller test case. It works like rubber duck debugging with a coach and builds real troubleshooting skill for beginners and experienced developers alike.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/debugging-question-asker/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe the bug, paste the error and the smallest code that shows it. |

---

## 🧪 Example

**📨 Input**

```text
My function getDiscount(price) sometimes returns undefined and then my page shows NaN. function getDiscount(price) { if (price > 100) { return price * 0.9; } else if (price > 50) { return price * 0.95; } }
```

**📬 Output**

```text
Symptom: getDiscount sometimes returns undefined, which later shows as NaN on the page.
Question: What price value do you pass in when you get undefined?
Why I Ask: A function returns undefined when it reaches the end without hitting a return statement. Knowing the input tells us which path ran.
Try This: Add console.log("price", price) as the first line of getDiscount, reload, and note the value printed when the page shows NaN. Then look at the if and else-if conditions and check whether that value matches either one.
Reply with what you see and I will ask the next question.
```

---

## 💡 Tips

- Paste the full error message, not a summary.
- Answer the question asked, even if it feels obvious.
- Say 'just tell me' when you want the fix.

---

## ⚠️ Limitations

- It is slower than getting a direct answer.
- It cannot run your code or see your environment.
- It may need several rounds for complicated bugs.

---

## 🔗 Related skills

- 🗄️ [Database Schema Designer](../database-schema-designer/README.md) — Turns app requirements into tables, keys, relations and indexes
- 📋 [Test to Spec Converter](../test-to-spec-converter/README.md) — Reads existing tests and writes the behavior spec they imply
- ⚖️ [Technical Debt Prioritizer](../technical-debt-prioritizer/README.md) — Ranks debt items by risk, cost and payoff into a practical paydown plan

---

<div align="center">

[⬅️ Back to Coding skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
