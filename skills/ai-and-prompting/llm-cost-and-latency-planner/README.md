<div align="center">

# 💰 LLM Cost and Latency Planner

**Estimates token cost and speed, and suggests cheaper designs.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/llm-cost-and-latency-planner/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/llm-cost-and-latency-planner/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/ai-and-prompting/llm-cost-and-latency-planner/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Estimate the cost and speed of an LLM feature before you build it. You enter request volume, token counts and prices, and get a daily and monthly cost, a rough latency per response and cheaper design options such as smaller models and shorter prompts. The math is shown so you can check each step.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/llm-cost-and-latency-planner/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Give requests per day, average input and output tokens, model prices and any speed target. |

---

## 🧪 Example

**📨 Input**

```text
10,000 requests per day. Each has about 1,500 input tokens and 300 output tokens. Example prices are 3 dollars per million input tokens and 15 per million output tokens. A smaller model costs 0.8 and 4. Want under 8 seconds.
```

**📬 Output**

```text
Assumptions: 30 days a month. Output speed about 60 tokens per second and about 1 second to first token (replace with your measurements).
Cost Estimate
- Input 10,000 x 1,500 = 15M tokens a day x 3 = $45.
- Output 10,000 x 300 = 3M tokens a day x 15 = $45.
- Total $90 a day, $2,700 a month.
Latency: 300 / 60 = 5 s plus 1 s = about 6 s, within your 8 s target.
Cheaper Options
- Smaller model: 15M x 0.8 = $12 plus 3M x 4 = $12, which is $24 a day or $720 a month. Test quality on your own samples.
- Trim the prompt from 1,500 to 900 tokens: 9M x 3 = $27 plus $45 = $72 a day, $2,160 a month.
Start by testing the smaller model on 100 real requests.
```

---

## 💡 Tips

- Measure real token counts on 20 samples.
- Replace the example prices with your provider's.
- Test the cheaper option on real inputs before switching.

---

## ⚠️ Limitations

- Prices and speeds change often.
- Latency varies with load and network.
- It cannot measure quality differences for you.

---

## 🔗 Related skills

- 🗂️ [Fine-Tuning Dataset Builder](../fine-tuning-dataset-builder/README.md) — Plans and formats training examples with quality checks and splits
- 💥 [Prompt Robustness Tester](../prompt-robustness-tester/README.md) — Creates tricky and messy inputs to find where your prompt breaks
- 📜 [AI Use Policy Starter](../ai-use-policy-starter/README.md) — Drafts a simple, fair AI-use policy for a class, team or small company

---

<div align="center">

[⬅️ Back to AI & Prompting skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
