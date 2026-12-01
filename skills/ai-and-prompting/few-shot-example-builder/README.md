<div align="center">

# 🎯 Few-Shot Example Builder

**Creates varied input and output examples that teach a task by demonstration.**

![Category](https://img.shields.io/badge/Category-AI%20%26%20Prompting-4f46e5?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Intermediate-orange?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/few-shot-example-builder/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/few-shot-example-builder/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/ai-and-prompting/few-shot-example-builder/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Describe a task and get a set of few-shot prompting examples that teach an AI by demonstration. The skill writes varied input and output pairs, includes an edge case and explains what each example teaches. You also get a short prompt snippet showing how to place the examples. It suits classification, extraction, rewriting and formatting tasks.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/few-shot-example-builder/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe the task and output format, and paste any real examples you have. |

---

## 🧪 Example

**📨 Input**

```text
Task: classify customer messages as Billing, Bug or Other. Return only the label. I want 4 examples.
```

**📬 Output**

```text
Examples:
Message: "I was charged twice this month." -> Billing
Message: "The app crashes when I open settings." -> Bug
Message: "Do you have a student discount?" -> Other
Message: "I got charged after the app froze during checkout." -> Bug
Coverage:
- Ex 1 shows a plain Billing case; Ex 2 a plain Bug; Ex 3 shows that questions without a problem are Other.
- Ex 4 is the edge case: money is mentioned, but the root problem is a bug, so Bug wins. State this rule in the prompt.
Prompt Snippet: "Classify each message as Billing, Bug or Other. If both apply, choose the root cause. Return only the label." Then paste the four examples and end with: Message: "{{new_message}}" ->
```

---

## 💡 Tips

- Include the mistakes your AI usually makes.
- Use 3 to 6 examples, not 20.
- Shuffle the label order.

---

## ⚠️ Limitations

- Examples may not cover every real-world case.
- More examples cost more tokens and may not help.
- It cannot test how your model responds.

---

## 🔗 Related skills

- 🎛️ [System Prompt Writer](../system-prompt-writer/README.md) — Drafts a system prompt with role, rules, tone and refusal behavior
- 🔬 [Skill Description Optimizer](../skill-description-optimizer/README.md) — Tightens a skill's description so it triggers at the right time
- 🧪 [Prompt Eval Test Builder](../prompt-eval-test-builder/README.md) — Builds a test set and scoring rubric to compare prompt versions fairly

---

<div align="center">

[⬅️ Back to AI & Prompting skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
