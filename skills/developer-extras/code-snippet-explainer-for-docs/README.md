<div align="center">

# 🧩 Code Snippet Explainer for Docs

**Explains a code snippet in plain words for documentation.**

![Category](https://img.shields.io/badge/Category-Developer%20Extras-3f3f46?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Beginner-brightgreen?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/code-snippet-explainer-for-docs/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/code-snippet-explainer-for-docs/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/developer-extras/code-snippet-explainer-for-docs/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste a short code snippet and get a plain-language explanation ready for your docs. You receive a summary, a line-by-line walk-through, a worked example and common pitfalls. It is a code explanation and documentation writing helper for README files, tutorials and API guides.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/code-snippet-explainer-for-docs/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the snippet and say the language and who will read the docs. |

---

## 🧪 Example

**📨 Input**

```text
JavaScript: const total = items.reduce((sum, i) => sum + i.price * i.qty, 0);
```

**📬 Output**

```text
Summary: Adds up price times quantity for every item and stores the result in total.
Line by Line:
- items.reduce goes through the list and keeps a running value.
- sum is the running total so far, starting at 0 (the last argument).
- i.price * i.qty is the cost of one item line.
- Each item's cost is added to sum, and the final sum becomes total.
Example Run: items = [{price: 2, qty: 3}, {price: 5, qty: 1}] gives 2*3 + 5*1 = 11.
Watch Out:
- An empty list returns 0 because of the starting value.
- A missing price or qty gives NaN.
- Decimal prices can show small rounding errors.
```

---

## 💡 Tips

- Keep snippets under 30 lines.
- Say what the reader should learn.
- Ask for a tone, such as friendly or formal.

---

## ⚠️ Limitations

- It cannot run the code to confirm results.
- Large snippets lose detail.
- It may miss project-specific behavior.

---

## 🔗 Related skills

- 🧼 [Commit Hygiene Checker](../commit-hygiene-checker/README.md) — Reviews a commit list for size, clarity and mixed changes
- 📝 [Issue Template Writer](../issue-template-writer/README.md) — Writes issue templates for bugs, features and questions
- 📐 [Tech Spec Outliner](../tech-spec-outliner/README.md) — Outlines a technical spec with goals, design, risks and open questions

---

<div align="center">

[⬅️ Back to Developer Extras skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
