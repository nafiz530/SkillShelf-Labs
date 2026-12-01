<div align="center">

# 🔤 Naming Convention Enforcer

**Checks names against a style and lists the fixes.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/naming-convention-enforcer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/naming-convention-enforcer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/coding/naming-convention-enforcer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Give it code or a list of names plus a style guide, and it checks each name for snake_case, camelCase, PascalCase or UPPER_CASE rules. You get a clean table of old and new names, a list of names that already pass, and warnings about renames that could break other code. It is a quick naming convention linter in plain language.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/naming-convention-enforcer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the names or code and say which style to follow. |

---

## 🧪 Example

**📨 Input**

```text
Style: PEP 8 (Python)
Names: getUserName (function), MAX_retries (constant), user_profile (class), Total (variable), is_valid (function)
```

**📬 Output**

```text
Style Applied: PEP 8 - functions and variables in snake_case, constants in UPPER_SNAKE_CASE, classes in CapWords.
Fixes:
| Old name | Kind | New name |
|---|---|---|
| getUserName | function | get_user_name |
| MAX_retries | constant | MAX_RETRIES |
| user_profile | class | UserProfile |
| Total | variable | total |
Already Fine: is_valid
Watch Out: If getUserName or UserProfile are imported by other modules, rename them there too or keep an alias for a release.
```

---

## 💡 Tips

- Name the style guide so there are no guesses.
- Mark names that must stay for compatibility.
- Use your editor's rename tool to apply the fixes safely.

---

## ⚠️ Limitations

- It cannot search your whole project for usages.
- Team-specific rules must be spelled out.
- It checks form, not whether a name is a good description.

---

## 🔗 Related skills

- 🛟 [Error Handling Reviewer](../error-handling-reviewer/README.md) — Reviews how code handles failures and suggests safer patterns
- 💧 [Memory Leak Investigator](../memory-leak-investigator/README.md) — Guides a step-by-step hunt for memory leaks from symptoms and traces
- 📖 [Code Readability Scorer](../code-readability-scorer/README.md) — Scores how readable code is and lists quick wins

---

<div align="center">

[⬅️ Back to Coding skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
