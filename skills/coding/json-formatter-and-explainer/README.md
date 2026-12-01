<div align="center">

# 🧾 JSON Formatter and Explainer

**Cleans up messy JSON, explains each field and spots syntax errors.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/json-formatter-and-explainer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/json-formatter-and-explainer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/coding/json-formatter-and-explainer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste messy, minified or broken JSON and get it back formatted and valid, with every syntax error explained. It also gives a plain-language guide to each field, so you understand an API response or config file. Useful for debugging JSON parse errors, trailing commas, missing quotes and unbalanced brackets.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/json-formatter-and-explainer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the JSON text exactly as you have it. |

---

## 🧪 Example

**📨 Input**

```text
{name: "Ava", "age": "30", "tags": ["a", "b",],}
```

**📬 Output**

```text
Errors Found: 1) The key name needs double quotes. 2) A trailing comma after "b" in the array is not allowed. 3) A trailing comma after the array before the closing brace is not allowed.
Clean JSON:
{
  "name": "Ava",
  "age": "30",
  "tags": ["a", "b"]
}
Field Guide:
- name - text, the person's name.
- age - the person's age.
- tags - a list of short labels.
Watch Outs: age is the text "30" in quotes, not the number 30. Remove the quotes if your program expects a number.
```

---

## 💡 Tips

- Remove passwords and API keys before pasting.
- Paste the exact error message from your program too.
- For very large JSON, paste the part that fails.

---

## ⚠️ Limitations

- It cannot confirm that data matches a specific schema.
- Very large files may need to be pasted in pieces.
- Field meanings are inferred from names and may be wrong.

---

## 🔗 Related skills

- 🎨 [HTML and CSS Fixer](../html-and-css-fixer/README.md) — Finds why a page looks wrong and gives the smallest HTML or CSS fix
- 🔌 [API Endpoint Designer](../api-endpoint-designer/README.md) — Designs clear REST endpoints, methods, payloads and error responses
- 🐞 [Debugging Question Asker](../debugging-question-asker/README.md) — Asks the right questions one at a time to help you find a bug yourself

---

<div align="center">

[⬅️ Back to Coding skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
