<div align="center">

# 🔍 Code Reviewer

**Reviews code like a senior teammate and tells you what to fix before you merge.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/code-reviewer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/code-reviewer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/coding/code-reviewer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste a function, a file, or a diff and get a review that reads like it came from a senior engineer who wants your code to ship. The Code Reviewer skill checks correctness first (bugs, edge cases, broken assumptions), then safety (injection, secrets, unsafe commands), and only then style. Every finding comes with a severity, the exact spot, why it matters, and a concrete fix, so you can work through the list top-down. It never invents problems to look busy: if the code is clean, it says so and gets out of your way. A verdict at the end tells you whether to merge, fix small things first, or rework.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/code-reviewer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** paste your code or diff, plus one line on what it is supposed to do. |

---

## 🧪 Example

**📨 Input**

```python
def average(numbers):
    return sum(numbers) / len(numbers)
```

**📬 Output**

```text
What this code does: returns the mean of a list of numbers.

Findings
| Severity | Where | Problem | Fix |
|----------|-------|---------|-----|
| 🔴 | len(numbers) when empty | ZeroDivisionError on an empty list | Guard first:
    if not numbers:
        return None  # or raise ValueError("empty list") |
| 🟡 | name "average" | Reads fine, but "mean" would be unambiguous in stats code | Rename if this is shared math code |

Verdict: Fix small things
Fix first:
1. Handle the empty list (the crash case)
2. Decide the contract: return None or raise, and write it in the docstring

Assumptions: plain Python 3, list input.
```

*(Example output from a real run; shortened to fit this page.)*

---

## 💡 Tips

- Say what the code is supposed to do: half of "wrong" code is actually correct code with a wrong description.
- Paste the whole function; reviews of fragments find fragment-shaped problems.
- For diffs with multiple files, add context (project, stakes) or step up to the Code Review Pipeline skill.

---

## ⚠️ Limitations

- It cannot see your repo; paste the relevant code, not the file name.
- It reviews what you give it, so it cannot judge the module boundaries around it.
- Always read a fix before applying it, especially anything touching security.

---

## 🔗 Related skills

- ⛓️ [Code Review Pipeline](../code-review-pipeline/README.md) — the multi-stage version for larger diffs and PR reviews
- 🧪 [Test Writer](../test-writer/README.md) — turn the findings into regression tests
- 🧾 [Commit Message Writer](../commit-message-writer/README.md) — write the commit message for the fixed code

---

<div align="center">

[⬅️ Back to Coding skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
