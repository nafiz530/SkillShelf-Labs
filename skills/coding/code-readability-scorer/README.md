<div align="center">

# 📖 Code Readability Scorer

**Scores how readable code is and lists quick wins.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/code-readability-scorer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/code-readability-scorer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/coding/code-readability-scorer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste a function and get a readability score out of 10, the top reasons it loses points, and three quick wins in priority order. You also get an improved version with the same behavior so you can compare. It is a quick code readability checker for naming, formatting, nesting and comments, not a bug finder.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/code-readability-scorer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the code and name the language. |

---

## 🧪 Example

**📨 Input**

```text
def f(a,b):
    x=0
    for i in a:
        if i>b: x+=1
    return x
```

**📬 Output**

```text
Score: 4/10. It works, but a reader must guess what every name means.
What Hurts: f, a, b, x and i say nothing about purpose. No spaces around operators. The if and its action share one line. No docstring.
Quick Wins:
1. Rename to count_above(values, limit), count, value.
2. Put the increment on its own line with spaces around operators.
3. Add a one-line docstring.
Improved Version:
def count_above(values, limit):
    """Return how many values are greater than limit."""
    count = 0
    for value in values:
        if value > limit:
            count += 1
    return count
```

---

## 💡 Tips

- Score small pieces such as one function at a time.
- Tell it your team style guide if you have one.
- Re-run on the improved version to see the score rise.

---

## ⚠️ Limitations

- Readability is partly subjective, so scores are a guide.
- It does not run or test the code.
- It cannot see how the snippet fits the rest of your project.

---

## 🔗 Related skills

- 🔁 [Loop and Condition Tutor](../loop-and-condition-tutor/README.md) — Explains loops and conditionals with small runnable examples
- 🛟 [Error Handling Reviewer](../error-handling-reviewer/README.md) — Reviews how code handles failures and suggests safer patterns
- 💧 [Memory Leak Investigator](../memory-leak-investigator/README.md) — Guides a step-by-step hunt for memory leaks from symptoms and traces

---

<div align="center">

[⬅️ Back to Coding skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
