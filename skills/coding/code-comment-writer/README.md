<div align="center">

# 💬 Code Comment Writer

**Adds clear, useful comments to uncommented code without stating the obvious.**

![Category](https://img.shields.io/badge/Category-Coding-blue?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Beginner-brightgreen?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/code-comment-writer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/code-comment-writer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/coding/code-comment-writer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste code that has no comments and get it back with clear, short comments added. It explains the why behind tricky lines, adds a one-line summary to each function and leaves obvious code alone. It is handy for documenting code, handing a project to a teammate or making your own old code readable again.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/code-comment-writer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the code you want commented and, if you like, say who will read it. |

---

## 🧪 Example

**📨 Input**

```text
def calc(p, r, n):
    return p * (1 + r / 100) ** n
```

**📬 Output**

```text
Commented Code
def calc(p, r, n):
    # Final amount after compound interest, compounded once per year.
    # p = starting amount, r = yearly rate in percent, n = number of years
    return p * (1 + r / 100) ** n  # r / 100 turns percent into a decimal

What Changed
Added a purpose comment and explained the percent conversion.

Skipped
No comments on the return itself. The formula is standard and the purpose comment covers it.
```

---

## 💡 Tips

- Mention the audience, such as a beginner or a new teammate.
- Paste whole functions so the comments have context.
- Rename unclear variables first if names are the real problem.

---

## ⚠️ Limitations

- It guesses intent from the code, so check the comments for accuracy.
- It cannot see code that is not pasted, such as imported helpers.
- Very long files may need to be done in parts.

---

## 🔗 Related skills

- 🔥 [Performance Profile Interpreter](../performance-profile-interpreter/README.md) — Reads profiler output and points to the real bottleneck and likely fixes
- 🏷️ [Variable Name Improver](../variable-name-improver/README.md) — Suggests clearer names for variables, functions and classes, with reasons
- 🧩 [Refactoring Planner](../refactoring-planner/README.md) — Breaks a messy function or module into small, safe refactoring steps

---

<div align="center">

[⬅️ Back to Coding skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
