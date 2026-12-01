<div align="center">

# 🎯 Evaluation Rubric Designer

**Builds a scoring rubric to judge AI answers fairly.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/evaluation-rubric-designer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/evaluation-rubric-designer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/ai-and-prompting/evaluation-rubric-designer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Describe what a good AI answer looks like and get a ready-to-use scoring rubric. It sets weighted criteria, defines each score level, adds red flags and explains how to calculate the final score. Use it for LLM evaluation, grading chatbot answers, comparing prompts and setting quality gates.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/evaluation-rubric-designer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe the AI task, what good looks like, and who will score the answers. |

---

## 🧪 Example

**📨 Input**

```text
Task. AI answers customer questions about our 30-day return policy. Good means correct, complete, polite and short. Scored by support staff.
```

**📬 Output**

```text
Criteria: Accuracy (matches the policy text), Completeness (covers all conditions asked about), Tone (polite, no blame), Clarity (short, plain words).
Weights: Accuracy 50, Completeness 20, Tone 15, Clarity 15. Total 100. Accuracy is heaviest because wrong policy info causes real cost.
Scoring Scale (per criterion):
- 2 = fully meets, no edits needed.
- 1 = mostly meets, one small fix.
- 0 = fails or is missing.
Final score = sum of (score / 2 x weight). Example: 2, 1, 2, 2 gives 50 + 10 + 15 + 15 = 90.
Red Flags: Any invented policy, promised refund outside the policy, or rude wording fails the answer regardless of score.
Assumptions: Reviewers have the policy text open. The rubric does not measure speed or multilingual quality.
```

---

## 💡 Tips

- Score 5 real answers with it, then adjust vague levels.
- Have two people score and compare results.
- Put the costliest mistake in the red flags.

---

## ⚠️ Limitations

- It cannot score answers itself unless you give it them.
- Scores from different reviewers will still differ somewhat.
- The weights reflect your stated priorities, not a universal truth.

---

## 🔗 Related skills

- 🤖 [Multi-Agent Role Designer](../multi-agent-role-designer/README.md) — Designs roles, tools and hand-offs for several cooperating agents
- 📓 [Prompt Diary Keeper](../prompt-diary-keeper/README.md) — Logs prompts and results so you can see what works
- 📏 [Output Style Guide Writer](../output-style-guide-writer/README.md) — Writes a style guide so AI output stays consistent

---

<div align="center">

[⬅️ Back to AI & Prompting skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
