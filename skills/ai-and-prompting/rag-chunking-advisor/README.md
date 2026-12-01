<div align="center">

# ✂️ RAG Chunking Advisor

**Suggests chunk sizes, metadata and retrieval settings for a document set.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/rag-chunking-advisor/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/rag-chunking-advisor/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/ai-and-prompting/rag-chunking-advisor/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Describe your documents and the questions people ask, and get a RAG chunking and retrieval plan. The skill recommends chunk size and overlap, how to treat tables and headings, which metadata to store and filter on, and settings such as top-k, hybrid search and reranking for your vector database. It also provides a small test plan to compare settings with real questions.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/rag-chunking-advisor/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe your documents, how they are structured and the questions users will ask. |

---

## 🧪 Example

**📨 Input**

```text
400 product manuals as PDFs, 20 to 80 pages each, with spec tables. Users ask how-to questions ("how do I reset the X200") and spec lookups ("max load of the Y5"). New manual versions come out every few months.
```

**📬 Output**

```text
Chunking: Split by headings first, then to about 300 to 500 tokens with 10 to 15 percent overlap. Keep each table as its own chunk with its caption and heading. Keep numbered steps together.
Metadata: product, model, manual version, section path, page number, document type (how-to, spec), date. Add a "latest version" flag.
Retrieval: Hybrid search (keyword plus vector) because model names and spec codes match poorly by meaning alone. Filter by model when the question names one. Start with top-k of 6, then rerank to the best 3.
How To Test: Write 30 real questions with the correct page. Count how often it appears in the top 6 (hit rate). Compare chunk sizes of 300, 500 and 800 tokens and keep the best.
Assumptions: Text is extractable, not scanned images. Every number here is a starting point to tune against your own questions.
```

---

## 💡 Tips

- Bring 20 to 30 real user questions.
- Add version and date metadata early.
- Test chunk sizes before indexing everything.

---

## ⚠️ Limitations

- Best settings depend on your data and model; these are starting points.
- It cannot inspect your documents or run retrieval.
- Scanned or low-quality PDFs need OCR work first.

---

## 🔗 Related skills

- 🤖 [Agent Workflow Designer](../agent-workflow-designer/README.md) — Splits a big task into agent steps, tools, checks and hand-offs
- ✏️ [Prompt Improver](../prompt-improver/README.md) — Rewrites a weak prompt to be clear, specific and easier for an AI to follow
- ✅ [AI Answer Fact-Checker](../ai-answer-fact-checker/README.md) — Lists the claims in an AI answer and marks which need checking

---

<div align="center">

[⬅️ Back to AI & Prompting skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
