<div align="center">

# 📏 Output Format Enforcer

**Designs prompts that return reliable JSON, tables or fixed headings.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/output-format-enforcer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/output-format-enforcer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/ai-and-prompting/output-format-enforcer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Describe the structured output you need and get a prompt that makes an AI return reliable JSON, tables or fixed headings. The skill defines the schema, handles missing values, writes a retry message and supplies a test input that tries to break the format. It is useful when you parse AI output in code, spreadsheets or automations.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/output-format-enforcer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe the output fields or headings you need and paste a sample input. |

---

## 🧪 Example

**📨 Input**

```text
I want to extract vendor, invoice date, total and currency from pasted invoice text. The result is read by code, so it must always be JSON.
```

**📬 Output**

```text
Prompt:
Extract data from the invoice text below. Return only one JSON object with exactly these keys and no other text, no code fences. If a value is missing or unclear, use null. Do not guess. Example: {"vendor": "Acme Ltd", "invoice_date": "2026-03-14", "total": 120.5, "currency": "EUR"}
Schema:
- vendor: string or null
- invoice_date: string in YYYY-MM-DD, or null
- total: number (no symbols), or null
- currency: three-letter code, or null
Failure Handling: Parse the reply as JSON and check all four keys. If parsing fails, retry once with "Your last reply was not valid JSON. Return only the JSON object." After a second failure, log the input for a person to review.
Test: An invoice with no date and a total written as "$1,200.00". Expect invoice_date null, total 1200, currency "USD".
```

---

## 💡 Tips

- Show one complete valid example in the prompt.
- Validate the output in code every time.
- Test with messy or incomplete inputs.

---

## ⚠️ Limitations

- No prompt guarantees perfect format; validation is still needed.
- Some models offer built-in structured output that may be more reliable.
- It cannot test against your actual model.

---

## 🔗 Related skills

- 🔬 [Skill Description Optimizer](../skill-description-optimizer/README.md) — Tightens a skill's description so it triggers at the right time
- 🧪 [Prompt Eval Test Builder](../prompt-eval-test-builder/README.md) — Builds a test set and scoring rubric to compare prompt versions fairly
- ✂️ [RAG Chunking Advisor](../rag-chunking-advisor/README.md) — Suggests chunk sizes, metadata and retrieval settings for a document set

---

<div align="center">

[⬅️ Back to AI & Prompting skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
