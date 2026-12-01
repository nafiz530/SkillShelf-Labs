<div align="center">

# 🏷️ Variable Name Improver

**Suggests clearer names for variables, functions and classes, with reasons.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/variable-name-improver/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/variable-name-improver/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/coding/variable-name-improver/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste code with unclear variable, function or class names and get better ones with reasons. It helps with naming conventions, readable code and clean-code habits, and it works in any language. Each rename is explained, so you can learn what makes a name good.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/variable-name-improver/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the code and mention the language or naming style if you know it. |

---

## 🧪 Example

**📨 Input**

```text
def f(d, x):
    t = 0
    for i in d:
        if i[1] == x:
            t += i[2]
    return t
```

**📬 Output**

```text
Rename Table
| Old | New | Kind |
| f | total_for_category | function |
| d | orders | parameter |
| x | category | parameter |
| t | total | variable |
| i | order | loop variable |

Why
f says nothing, while total_for_category says what it returns. d holds many orders, so a plural noun fits. t and i are single letters with no meaning.

Watch Out
i[1] and i[2] are still unclear. Consider a small record type or named fields so the code reads order.category and order.amount. If f is called elsewhere, rename those calls too.
```

---

## 💡 Tips

- Say what the code is for so names can match the real domain.
- Keep short names for tiny loops if you like, and say so.
- Rename in one commit so the change is easy to review.

---

## ⚠️ Limitations

- It can only guess meaning from the code it sees.
- It cannot rename usages in files you did not paste.
- Team naming rules it does not know about may differ.

---

## 🔗 Related skills

- 💬 [Code Comment Writer](../code-comment-writer/README.md) — Adds clear, useful comments to uncommented code without stating the obvious
- 🔄 [Pseudocode to Code Converter](../pseudocode-to-code-converter/README.md) — Turns plain-language steps or pseudocode into working code in your chosen language
- 📝 [Docstring Generator](../docstring-generator/README.md) — Writes consistent docstrings with params, returns, raises and examples

---

<div align="center">

[⬅️ Back to Coding skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
