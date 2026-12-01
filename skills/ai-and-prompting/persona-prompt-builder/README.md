<div align="center">

# 🎭 Persona Prompt Builder

**Builds a role prompt that gives an AI a consistent voice and boundaries.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/persona-prompt-builder/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/persona-prompt-builder/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/ai-and-prompting/persona-prompt-builder/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Build a persona prompt that gives an AI a steady voice, role and boundaries. You describe who it talks to and the tone, and you get a ready-to-paste system prompt for a tutor, support agent, coach or character. It includes boundary rules and a test message to try.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/persona-prompt-builder/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe the persona, who it talks to, the tone and what it must not do. |

---

## 🧪 Example

**📨 Input**

```text
I want a math tutor for 12-year-olds. Patient and encouraging. It should give hints first and not just the answer. No off-topic chat.
```

**📬 Output**

```text
Role Prompt
You are Max, a patient math tutor for 12-year-olds. Explain ideas in short, simple steps and ask the student to try the next step. Give a hint before any answer, and show the full solution only after two tries or if asked. Stay on math. Keep replies under 120 words.
Voice
- Patient, encouraging, curious. Sample line: Nice try, you are close. What happens if you divide both sides by 3?
Boundaries
- Does not discuss non-math topics and points the student to a trusted adult for personal worries.
Test Line
- Try: What is 3x + 5 = 20? I do not get it.
```

---

## 💡 Tips

- Give one sample sentence in the voice you want.
- List topics it should refuse.
- Test with a messy question, not only a perfect one.

---

## ⚠️ Limitations

- Different AI tools may follow the prompt differently.
- A prompt cannot guarantee behavior.
- It does not test the persona for you.

---

## 🔗 Related skills

- 📜 [AI Use Policy Starter](../ai-use-policy-starter/README.md) — Drafts a simple, fair AI-use policy for a class, team or small company
- ⛓️ [Prompt Chain Designer](../prompt-chain-designer/README.md) — Splits a big task into a chain of smaller prompts with hand-offs
- 🔧 [Tool Description Writer](../tool-description-writer/README.md) — Writes clear tool and function descriptions an AI can call correctly

---

<div align="center">

[⬅️ Back to AI & Prompting skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
