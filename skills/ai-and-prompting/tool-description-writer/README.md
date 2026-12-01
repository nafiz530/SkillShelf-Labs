<div align="center">

# 🔧 Tool Description Writer

**Writes clear tool and function descriptions an AI can call correctly.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/tool-description-writer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/tool-description-writer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/ai-and-prompting/tool-description-writer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Write tool and function descriptions that an AI model can understand and call correctly. You get a tool name, a clear description with when-to-use and when-not-to-use rules, typed parameters, return notes and an example call. It helps with function calling, agent tools and API integrations.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/tool-description-writer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe what your tool does, its inputs and outputs and when it should not be used. |

---

## 🧪 Example

**📨 Input**

```text
Tool looks up the shipping status of a customer order. Needs the order number (like ORD-10482) and optionally the customer's email to verify. Returns status and expected delivery date. Not for refunds.
```

**📬 Output**

```text
Tool Name: get_order_status
Description: Look up the shipping status and expected delivery date of an existing order. Use when a customer asks where their order is. Do not use for refunds, cancellations or changes.
Parameters
- order_number (string, required): format ORD- followed by digits, for example ORD-10482.
- email (string, optional): customer email used to verify the order.
Returns: status (processing, shipped, delivered) and delivery_date (YYYY-MM-DD). If not found, returns an error order_not_found.
Example Call
get_order_status(order_number="ORD-10482", email="sam@example.com")
```

---

## 💡 Tips

- Include allowed values for each parameter.
- Mention similar tools so the model can choose.
- Test the description with 5 real user requests.

---

## ⚠️ Limitations

- It cannot test calls against your real API.
- Behavior varies by model.
- It only knows what you describe.

---

## 🔗 Related skills

- 🛡️ [Hallucination Guardrail Writer](../hallucination-guardrail-writer/README.md) — Adds source, uncertainty and refusal rules to cut made-up answers
- 🤝 [Task Delegation Advisor](../task-delegation-advisor/README.md) — Decides which parts of a job suit AI, which need a human, and why
- 💰 [LLM Cost and Latency Planner](../llm-cost-and-latency-planner/README.md) — Estimates token cost and speed, and suggests cheaper designs

---

<div align="center">

[⬅️ Back to AI & Prompting skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
