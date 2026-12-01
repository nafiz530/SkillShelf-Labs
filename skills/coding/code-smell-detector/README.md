<div align="center">

# 👃 Code Smell Detector

**Spots duplication, long functions and tangled logic, and ranks what to fix first.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/code-smell-detector/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/code-smell-detector/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/coding/code-smell-detector/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste code and get a ranked list of code smells, such as duplicated code, long functions, magic numbers, deep nesting and unclear names. Each smell comes with where it is, why it costs you and a concrete fix, so you know what to tackle first. It works as a quick code quality check before a refactor or review.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/code-smell-detector/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the code you want checked and say which parts change often, if you know. |

---

## 🧪 Example

**📨 Input**

```text
def price_member(items):
    total = 0
    for i in items:
        total += i["price"] * i["qty"]
    return total * 0.9

def price_guest(items):
    total = 0
    for i in items:
        total += i["price"] * i["qty"]
    return total
```

**📬 Output**

```text
Smells Ranked
| Rank | Smell | Where | Fix |
| 1 | Duplicated loop | both functions | Extract subtotal(items) |
| 2 | Magic number 0.9 | price_member | Name it MEMBER_DISCOUNT = 0.9 |
| 3 | Vague name i | both loops | Rename to item |

Fix First
Extract the shared loop:
def subtotal(items):
    return sum(item["price"] * item["qty"] for item in items)
Then price_member returns subtotal(items) * MEMBER_DISCOUNT and price_guest returns subtotal(items). A pricing change now happens in one place.

Leave Alone
Two separate functions for member and guest are fine. They read clearly and a flag argument would not be better.
```

---

## 💡 Tips

- Paste whole functions, not single lines.
- Tell it which part causes pain so ranking fits.
- Fix one smell at a time and re-check.

---

## ⚠️ Limitations

- It judges code by reading, not by running tools or tests.
- It cannot see duplication across files you did not paste.
- Taste varies, so some smells are matters of opinion.

---

## 🔗 Related skills

- 📝 [Docstring Generator](../docstring-generator/README.md) — Writes consistent docstrings with params, returns, raises and examples
- 🌍 [Language Migration Helper](../language-migration-helper/README.md) — Translates code between languages and flags idioms that do not carry over
- 🏛️ [Design Pattern Advisor](../design-pattern-advisor/README.md) — Recommends a fitting design pattern for a described problem, with trade-offs

---

<div align="center">

[⬅️ Back to Coding skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
