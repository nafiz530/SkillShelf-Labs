<div align="center">

# 🤖 Multi-Agent Role Designer

**Designs roles, tools and hand-offs for several cooperating agents.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/multi-agent-role-designer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/multi-agent-role-designer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/ai-and-prompting/multi-agent-role-designer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Describe a multi-step task and get a design for a small team of AI agents. It assigns each agent one role, lists tools, defines the exact hand-offs between agents, and plans for failures and human review. Use it for agent orchestration, multi-agent workflow planning and splitting a big AI task into reliable parts.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/multi-agent-role-designer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe the task, the tools available, and where a human should review. |

---

## 🧪 Example

**📨 Input**

```text
Task. Produce a weekly digest of news about three named competitors for our sales team. Tools. Web search only. A human editor approves before sending. Keep it under 300 words.
```

**📬 Output**

```text
Agent Roles:
1. Researcher - finds up to 5 items per competitor from the last 7 days. Output is a list of title, link, date.
2. Summarizer - writes 2 lines per item using only the fetched text.
3. Checker - verifies every claim against its source and the 300-word limit.
Tools: Researcher has web search and page fetch. Summarizer and Checker have no tools.
Hand-offs: Researcher to Summarizer as a JSON list. Summarizer to Checker as a draft with source links. Checker to the human editor as the draft plus a pass/fail note per item.
Failure Points: No results for a competitor means write "no news" and continue. A claim not found in its source means drop it. Over 300 words means send back once, then escalate to the editor.
Assumptions: Three agents are used so checking is separate from writing. One agent would be cheaper but easier to bias toward its own errors.
```

---

## 💡 Tips

- List past failures so the design can guard against them.
- Start with fewer agents and split only when needed.
- Ask for a one-agent baseline to compare.

---

## ⚠️ Limitations

- It designs on paper and does not run or test the agents.
- Real tool behavior may differ from what is assumed.
- Cost and speed are estimated qualitatively only.

---

## 🔗 Related skills

- ⚖️ [Prompt Version Comparer](../prompt-version-comparer/README.md) — Compares two prompt versions and says which is stronger and why
- 🎯 [Evaluation Rubric Designer](../evaluation-rubric-designer/README.md) — Builds a scoring rubric to judge AI answers fairly
- 🔍 [Question Refiner](../question-refiner/README.md) — Turns a vague question into a sharp one an AI can answer well

---

<div align="center">

[⬅️ Back to AI & Prompting skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
