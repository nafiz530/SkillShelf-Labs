<div align="center">

# 🧪 Prompt Eval Test Builder

**Builds a test set and scoring rubric to compare prompt versions fairly.**

![Category](https://img.shields.io/badge/Category-AI%20%26%20Prompting-4f46e5?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Advanced-red?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/prompt-eval-test-builder/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/prompt-eval-test-builder/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/ai-and-prompting/prompt-eval-test-builder/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Describe your task and the prompt versions you want to compare, and get a test set and a scoring rubric for evaluating prompts fairly. The skill designs typical, edge and adversarial cases, weights the criteria, and explains a blind, repeated-run method so you can compare prompt A and prompt B without guessing. It also warns about common LLM evaluation pitfalls.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/prompt-eval-test-builder/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe the task, paste the prompt versions and say what a good output looks like. |

---

## 🧪 Example

**📨 Input**

```text
I have Prompt A and Prompt B that summarize support tickets into exactly 2 sentences. I want to know which is better. I can run about 10 tests.
```

**📬 Output**

```text
Test Set (8 cases): 3 typical tickets, 2 very short tickets, 1 very long ticket, 1 ticket with several issues, 1 ticket with an angry tone and no clear problem.
Rubric (100 points):
- Accuracy of facts: 40
- No invented details: 30
- Exactly two sentences: 20
- Neutral, clear tone: 10
Scoring Method: Run both prompts on all 8 cases, 3 times each, with outputs shuffled and labels hidden. Score each output with the rubric, average per prompt, and compare totals out of 100. Treat a gap under 5 points as a tie.
Pitfalls: 8 cases is small, so add more before a big decision. Do not tune the prompt on these same cases. Use the same grader for both prompts.
```

---

## 💡 Tips

- Include failures you have seen before.
- Hide which prompt made each output when grading.
- Add new test cases whenever a bug appears.

---

## ⚠️ Limitations

- A small test set cannot prove a prompt is better in general.
- It cannot run the tests for you.
- Scores depend on the grader's judgment.

---

## 🔗 Related skills

- 📏 [Output Format Enforcer](../output-format-enforcer/README.md) — Designs prompts that return reliable JSON, tables or fixed headings
- 🤖 [Agent Workflow Designer](../agent-workflow-designer/README.md) — Splits a big task into agent steps, tools, checks and hand-offs
- ✏️ [Prompt Improver](../prompt-improver/README.md) — Rewrites a weak prompt to be clear, specific and easier for an AI to follow

---

<div align="center">

[⬅️ Back to AI & Prompting skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
