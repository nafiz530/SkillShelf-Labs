<div align="center">

# 📝 Docstring Generator

**Writes consistent docstrings with params, returns, raises and examples.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/docstring-generator/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/docstring-generator/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/coding/docstring-generator/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste a function or class and get a clean docstring with parameters, return values, exceptions and a short usage example. It supports styles such as Google, NumPy, reStructuredText and JSDoc, so a whole codebase can read the same way. It is useful for API documentation, code reviews and onboarding new developers.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/docstring-generator/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the function or class and name the language and docstring style. |

---

## 🧪 Example

**📨 Input**

```text
Google style, Python:
def split_bill(total, people, tip_percent=0):
    if people < 1:
        raise ValueError("people must be at least 1")
    return round(total * (1 + tip_percent / 100) / people, 2)
```

**📬 Output**

```text
Docstring
"""Split a bill, with optional tip, evenly between people.

Args:
    total (float): Bill amount before tip.
    people (int): Number of people sharing the bill. Must be at least 1.
    tip_percent (float): Tip as a percentage, such as 10 for 10%. Defaults to 0.

Returns:
    float: Amount each person pays, rounded to 2 decimal places.

Raises:
    ValueError: If people is less than 1.

Example:
    >>> split_bill(90, 3, 10)
    33.0
"""

Assumptions
tip_percent is a percentage (the code divides it by 100). Currency is not specified.
```

---

## 💡 Tips

- Paste an existing docstring so the new ones match it.
- Mention units, such as seconds or dollars.
- Run the example in the docstring as a quick test.

---

## ⚠️ Limitations

- It cannot see behavior hidden in other files.
- Type information may be inferred, not verified.
- It does not generate full documentation sites.

---

## 🔗 Related skills

- 🧩 [Refactoring Planner](../refactoring-planner/README.md) — Breaks a messy function or module into small, safe refactoring steps
- 👃 [Code Smell Detector](../code-smell-detector/README.md) — Spots duplication, long functions and tangled logic, and ranks what to fix first
- 📈 [Algorithm Complexity Analyzer](../algorithm-complexity-analyzer/README.md) — Works out time and space complexity and suggests faster approaches

---

<div align="center">

[⬅️ Back to Coding skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
