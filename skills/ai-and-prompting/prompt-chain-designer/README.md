<div align="center">

# ⛓️ Prompt Chain Designer

**Splits a big task into a chain of smaller prompts with hand-offs.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/prompt-chain-designer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/prompt-chain-designer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/ai-and-prompting/prompt-chain-designer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Break a big task into a chain of smaller prompts that hand results to each other. You get the stages, a short prompt for each, the format passed between stages, and checks to catch errors early. It suits reports, research, data cleaning and content pipelines where one big prompt fails.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/prompt-chain-designer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe the full task, your input data and the final result you want. |

---

## 🧪 Example

**📨 Input**

```text
I have 200 customer reviews in a spreadsheet. I want a one-page monthly report with top complaints, top praise and 3 recommendations. One big prompt gives vague results.
```

**📬 Output**

```text
Chain Overview
1. Clean: remove duplicates and empty rows. 2. Tag: label each review with themes and sentiment. 3. Count: total each theme. 4. Write: produce the report.
Step Prompts
- Tag: For each review, return a theme from this list and a sentiment (positive, neutral, negative). Do not invent themes.
- Write: Using only the counts table, write a one-page report with top 3 complaints, top 3 praise points and 3 recommendations.
Hand-offs
- Stage 2 outputs a table with review id, theme, sentiment. Stage 3 outputs a counts table. Stage 4 gets only the counts and 5 sample quotes.
Failure Checks
- Theme counts must add up to the number of reviews, and a person should read the report before it is shared.
```

---

## 💡 Tips

- Paste a small sample of your data.
- Say what went wrong with a single prompt.
- Run each stage alone first, then chain them.

---

## ⚠️ Limitations

- It cannot run the chain for you.
- Each added stage adds cost and delay.
- Results depend on the model you use.

---

## 🔗 Related skills

- 🎭 [Persona Prompt Builder](../persona-prompt-builder/README.md) — Builds a role prompt that gives an AI a consistent voice and boundaries
- 🛡️ [Hallucination Guardrail Writer](../hallucination-guardrail-writer/README.md) — Adds source, uncertainty and refusal rules to cut made-up answers
- 🤝 [Task Delegation Advisor](../task-delegation-advisor/README.md) — Decides which parts of a job suit AI, which need a human, and why

---

<div align="center">

[⬅️ Back to AI & Prompting skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
