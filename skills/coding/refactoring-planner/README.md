<div align="center">

# 🧩 Refactoring Planner

**Breaks a messy function or module into small, safe refactoring steps.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/refactoring-planner/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/refactoring-planner/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/coding/refactoring-planner/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste a messy function, class or module and get a step-by-step refactoring plan that keeps behavior unchanged. It spots long functions, mixed responsibilities and tangled logic, then orders small safe changes with tests first. It suits legacy code cleanup, technical debt and extract-function work where you want a plan before touching anything.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/refactoring-planner/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the messy code or describe it, and say whether you have tests. |

---

## 🧪 Example

**📨 Input**

```text
process_order() is about 120 lines. It validates fields, calculates tax with a long if/else per country, saves to the database, sends a confirmation email and prints a receipt. We have no tests. It is called from 3 places.
```

**📬 Output**

```text
Problems Found
- One function does five jobs: validate, tax, save, email, receipt.
- Country tax logic is a long if/else chain.
- Side effects (database, email) are mixed with calculation, so it is hard to test.

Tests First
Write 3 to 5 tests that call process_order with known orders and record today's results, including tax per country. Stub the database and email.

Safe Steps
1. Extract validate_order(order). Run the tests, commit.
2. Extract calculate_tax(order) and move the if/else into a country-to-rate lookup. Commit.
3. Extract save_order(order) and send_confirmation(order). Commit each separately.
4. Extract format_receipt(order).
5. Leave process_order as a short function that calls the pieces in order.

Risks
Tax rounding may change if you reorder arithmetic. Compare totals to the cent. Keep the email after the save so failures behave as before. Check all 3 callers.
```

---

## 💡 Tips

- Say how many places call the code.
- Mention any deadline so the plan can be trimmed.
- Do the steps one commit at a time.

---

## ⚠️ Limitations

- It cannot run your tests or confirm behavior stays the same.
- Plans from a summary alone are less precise.
- It does not cover large architecture changes across many services.

---

## 🔗 Related skills

- 🔄 [Pseudocode to Code Converter](../pseudocode-to-code-converter/README.md) — Turns plain-language steps or pseudocode into working code in your chosen language
- 📝 [Docstring Generator](../docstring-generator/README.md) — Writes consistent docstrings with params, returns, raises and examples
- 🌍 [Language Migration Helper](../language-migration-helper/README.md) — Translates code between languages and flags idioms that do not carry over

---

<div align="center">

[⬅️ Back to Coding skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
