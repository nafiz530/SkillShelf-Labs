<div align="center">

# 🧩 Prompt Template Builder

**Turns a one-off prompt into a reusable template with fill-in fields.**

![Category](https://img.shields.io/badge/Category-AI%20%26%20Prompting-4f46e5?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Beginner-brightgreen?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/prompt-template-builder/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/prompt-template-builder/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/ai-and-prompting/prompt-template-builder/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste a prompt that worked once and get back a reusable prompt template with fill-in-the-blank fields. The skill finds which details change from case to case, replaces them with named variables like {{name}} or {{topic}}, and keeps your wording that worked. It also gives a filled example so you can reuse the template for emails, reports, posts and more.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/prompt-template-builder/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the prompt that worked and say which details will change next time. |

---

## 🧪 Example

**📨 Input**

```text
Write a polite email to my landlord Mr. Ruiz asking him to fix the heating in apartment 4B. I have already asked twice and nothing happened.
```

**📬 Output**

```text
Template:
Write a {{tone}} email to {{recipient_name}} asking them to {{request}} for {{place}}. I have already asked {{times_asked}} times and {{what_happened}}. Include a clear deadline of {{deadline}} and keep it under {{word_limit}} words.
Fields:
- tone: polite, firm or friendly
- recipient_name: who the email is for
- request: what you need done
- place: unit, room or item
- times_asked, what_happened: your history
- deadline, word_limit: when and how long
Filled Example: Write a polite email to Mr. Ruiz asking him to fix the heating for apartment 4B. I have already asked 2 times and nothing happened. Include a clear deadline of Friday and keep it under 120 words.
```

---

## 💡 Tips

- Start from a prompt that already gave a good result.
- Keep fields to the few details that really change.
- Save the template in a notes app.

---

## ⚠️ Limitations

- It guesses which parts vary unless you say.
- It cannot test the template on your AI.
- Complex multi-step prompts may need several templates.

---

## 🔗 Related skills

- ✏️ [Prompt Improver](../prompt-improver/README.md) — Rewrites a weak prompt to be clear, specific and easier for an AI to follow
- ✅ [AI Answer Fact-Checker](../ai-answer-fact-checker/README.md) — Lists the claims in an AI answer and marks which need checking
- 🎯 [Few-Shot Example Builder](../few-shot-example-builder/README.md) — Creates varied input and output examples that teach a task by demonstration

---

<div align="center">

[⬅️ Back to AI & Prompting skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
