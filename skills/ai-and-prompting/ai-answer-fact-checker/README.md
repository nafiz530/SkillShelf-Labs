<div align="center">

# ✅ AI Answer Fact-Checker

**Lists the claims in an AI answer and marks which need checking.**

![Category](https://img.shields.io/badge/Category-AI%20%26%20Prompting-4f46e5?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Beginner-brightgreen?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/ai-answer-fact-checker/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/ai-answer-fact-checker/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/ai-and-prompting/ai-answer-fact-checker/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste an AI chatbot answer and get a list of its factual claims with a flag for each one that needs checking. The skill separates facts from opinions, highlights specific numbers, dates, names and quotes that are easy to get wrong, and shows what to search to verify them. It helps reduce AI hallucinations before you rely on an answer.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/ai-answer-fact-checker/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the AI answer and say how you plan to use it. |

---

## 🧪 Example

**📨 Input**

```text
The Eiffel Tower was completed in 1889 and is about 330 meters tall including antennas. It was designed by Gustave Eiffel personally, and it was the tallest structure in the world until 1950.
```

**📬 Output**

```text
Claims:
1. Completed in 1889 - Likely fine, a well-known date.
2. About 330 m tall with antennas - Check soon, height changes when antennas change.
3. Designed by Gustave Eiffel personally - Check first, it was designed by engineers at his company, so "personally" looks overstated.
4. Tallest structure in the world until 1950 - Check first, it seems wrong; I recall a taller building opening in 1930 (unverified).
Check First: Claims 3 and 4. Both are specific and seem doubtful.
How To Verify: Search the official tower site and a national encyclopedia for "design" and "height". For claim 4, search "tallest structure in the world 1930".
Note: These marks come from memory, not confirmation.
```

---

## 💡 Tips

- Check numbers, dates, names and quotes first.
- Use two independent sources for important facts.
- Ask for sources, then confirm they exist.

---

## ⚠️ Limitations

- It cannot browse the web or confirm facts.
- Its own memory can be wrong too.
- It does not judge opinions or writing quality.

---

## 🔗 Related skills

- 🧩 [Prompt Template Builder](../prompt-template-builder/README.md) — Turns a one-off prompt into a reusable template with fill-in fields
- 🎛️ [System Prompt Writer](../system-prompt-writer/README.md) — Drafts a system prompt with role, rules, tone and refusal behavior
- 🔬 [Skill Description Optimizer](../skill-description-optimizer/README.md) — Tightens a skill's description so it triggers at the right time

---

<div align="center">

[⬅️ Back to AI & Prompting skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
