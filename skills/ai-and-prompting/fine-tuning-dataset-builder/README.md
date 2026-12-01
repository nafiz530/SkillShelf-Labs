<div align="center">

# 🗂️ Fine-Tuning Dataset Builder

**Plans and formats training examples with quality checks and splits.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/fine-tuning-dataset-builder/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/fine-tuning-dataset-builder/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/ai-and-prompting/fine-tuning-dataset-builder/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Plan and format a dataset for fine-tuning a language model. You get label counts, a sample record in JSONL, quality checks for duplicates, label errors and data leakage, and a train, validation and test split. Assumptions are listed so you know where the dataset may be weak.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/fine-tuning-dataset-builder/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe the task, labels, how much data you have and the format your tool needs. |

---

## 🧪 Example

**📨 Input**

```text
Fine-tune a model to label support tickets as billing, bug, feature_request or other. I have about 1,000 tickets. Need chat-style JSONL.
```

**📬 Output**

```text
Data Plan: 4 labels, about 250 examples each (1,000 total). If counts are uneven, add examples for the smallest label.
Format
{"messages": [{"role": "user", "content": "I was charged twice this month."}, {"role": "assistant", "content": "billing"}]}
Quality Checks
- Remove duplicate and near-duplicate tickets; have a second person relabel 50 random examples and compare.
- Remove names, emails and order numbers.
- Make sure test tickets are not copies of training tickets.
Splits
- Train 800, validation 100, test 100, balanced by label (200, 25, 25 each).
Assumptions
- Labels are mutually exclusive and tickets are in one language. Real ticket mix may differ from a balanced set.
```

---

## 💡 Tips

- Paste 3 sample records.
- Say how many examples each label has.
- Hold out a test set before you start editing data.

---

## ⚠️ Limitations

- It cannot validate your actual data.
- Format rules differ between providers.
- Small datasets may not improve results.

---

## 🔗 Related skills

- 🤝 [Task Delegation Advisor](../task-delegation-advisor/README.md) — Decides which parts of a job suit AI, which need a human, and why
- 💰 [LLM Cost and Latency Planner](../llm-cost-and-latency-planner/README.md) — Estimates token cost and speed, and suggests cheaper designs
- 💬 [Chat Summarizer](../chat-summarizer/README.md) — Condenses a long AI or team chat into decisions, actions and open questions

---

<div align="center">

[⬅️ Back to AI & Prompting skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
