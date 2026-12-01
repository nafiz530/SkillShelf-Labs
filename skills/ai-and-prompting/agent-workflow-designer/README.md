<div align="center">

# 🤖 Agent Workflow Designer

**Splits a big task into agent steps, tools, checks and hand-offs.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/agent-workflow-designer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/agent-workflow-designer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/ai-and-prompting/agent-workflow-designer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Describe a large task and get a plan for turning it into an AI agent workflow. The skill splits the job into small steps, chooses tools, adds validation checks and defines hand-offs between steps and to a human reviewer. It highlights failure modes and permissions so your automation, multi-agent system or RPA project is safer and easier to build.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/agent-workflow-designer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe the goal, inputs, outputs, available tools and what must never go wrong. |

---

## 🧪 Example

**📨 Input**

```text
I want an agent that reads vendor invoices arriving by email as PDFs, checks them against our purchase orders (POs) and flags mismatches for a human to approve. It must never pay anything.
```

**📬 Output**

```text
Steps:
1. Fetch new invoice emails (code). 2. Extract text from the PDF (OCR tool). 3. AI pulls vendor, PO number, lines and total into JSON.
4. Look up the PO (code). 5. Compare lines and totals (code). 6. Write a match or mismatch note (AI).
Tools: Email API, OCR library, PO database read-only access, ticket or chat tool for review.
Checks:
- Reject extraction output that fails the JSON schema or lacks a PO number.
- Totals are compared by code, not by the AI.
- Any mismatch above 1 percent or unknown PO goes to a human.
Hand-offs: Matches are labeled "ready for review"; mismatches create a ticket for the finance approver. The agent has no payment access.
Assumptions: The PO number appears on the invoice; PO data is readable by the agent; 1 percent is a placeholder tolerance to confirm.
```

---

## 💡 Tips

- Start with the smallest useful slice of the task.
- Say which actions are irreversible.
- Log every step so you can debug failures.

---

## ⚠️ Limitations

- It designs the workflow but does not build or test it.
- Real tool limits may force changes.
- It cannot judge your data quality or security setup.

---

## 🔗 Related skills

- 🧪 [Prompt Eval Test Builder](../prompt-eval-test-builder/README.md) — Builds a test set and scoring rubric to compare prompt versions fairly
- ✂️ [RAG Chunking Advisor](../rag-chunking-advisor/README.md) — Suggests chunk sizes, metadata and retrieval settings for a document set
- 🧩 [Prompt Template Builder](../prompt-template-builder/README.md) — Turns a one-off prompt into a reusable template with fill-in fields

---

<div align="center">

[⬅️ Back to AI & Prompting skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
