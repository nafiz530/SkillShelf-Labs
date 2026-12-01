<div align="center">

# 🛡️ Hallucination Guardrail Writer

**Adds source, uncertainty and refusal rules to cut made-up answers.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/hallucination-guardrail-writer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/hallucination-guardrail-writer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/ai-and-prompting/hallucination-guardrail-writer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Add guardrails to your prompt that reduce made-up answers. You get a paste-ready block of source-only, uncertainty and refusal rules, a reason for each rule and test questions to check them. It is useful for support bots, document Q&A and any assistant where wrong facts cause harm.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/hallucination-guardrail-writer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe your assistant, what sources it should use and paste its current prompt if you have one. |

---

## 🧪 Example

**📨 Input**

```text
Our bot answers customer questions about a bike shop's returns and repairs using the policy document I paste. It sometimes invents opening hours and warranty terms.
```

**📬 Output**

```text
Guardrail Block
- Answer only from the policy document. If it is not there, say: I do not have that information, please contact the shop.
- Quote the relevant policy line after each answer.
- Never guess opening hours, prices or warranty terms.
- If the question is about something other than returns or repairs, politely decline.
- If the document is unclear or conflicts, say so and refer to staff.
Why Each Rule
- Source-only stops invented facts; the quote lets people check; the fixed phrase makes uncertainty obvious.
Test Questions
- What are your opening hours on Sunday? (should say not available)
- Can I return a used helmet? (should quote the policy)
- Is cycling without a helmet legal? (should decline)
```

---

## 💡 Tips

- Include a real example of a wrong answer.
- State the sources the assistant can use.
- Run the test questions after adding the rules.

---

## ⚠️ Limitations

- Guardrails reduce but do not eliminate errors.
- They cannot check facts by themselves.
- Long prompts may weaken rule following.

---

## 🔗 Related skills

- ⛓️ [Prompt Chain Designer](../prompt-chain-designer/README.md) — Splits a big task into a chain of smaller prompts with hand-offs
- 🔧 [Tool Description Writer](../tool-description-writer/README.md) — Writes clear tool and function descriptions an AI can call correctly
- 🗂️ [Fine-Tuning Dataset Builder](../fine-tuning-dataset-builder/README.md) — Plans and formats training examples with quality checks and splits

---

<div align="center">

[⬅️ Back to AI & Prompting skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
