<div align="center">

# 🧹 Flashcard Deck Cleaner

**Fixes, merges and trims messy flashcards so each tests one idea.**

![Category](https://img.shields.io/badge/Category-Learning-yellow?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Beginner-brightgreen?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/learning/flashcard-deck-cleaner/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/learning/flashcard-deck-cleaner/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/learning/flashcard-deck-cleaner/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste a messy flashcard deck and get back a clean one. The skill splits cards that cram several facts together, merges duplicate flashcards, shortens rambling answers and rewrites vague questions. It is useful for Anki or any spaced repetition app, and for students who want faster, more effective review sessions.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/learning/flashcard-deck-cleaner/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste your flashcards as question and answer pairs, plus the subject if you like. |

---

## 🧪 Example

**📨 Input**

```text
Biology deck
Q: Photosynthesis? A: Plants make glucose from light, water and CO2 in chloroplasts, releasing oxygen, in two stages called light reactions and the Calvin cycle.
Q: Where does photosynthesis happen? A: In chloroplasts.
Q: Cells? A: Basic unit of life.
```

**📬 Output**

```text
Cleaned Cards:
1. Q: What does photosynthesis produce? A: Glucose and oxygen.
2. Q: What are the inputs of photosynthesis? A: Light, water and CO2.
3. Q: Where in a plant cell does photosynthesis happen? A: In chloroplasts.
4. Q: What are the two stages of photosynthesis? A: Light reactions and the Calvin cycle.
5. Q: What is the basic unit of life? A: The cell.
Changes Made:
- Split the first card into cards 1, 2 and 4, one fact each.
- Merged the duplicate location card into card 3.
- Reworded "Cells?" into a full question (card 5).
Flags:
- Card 5 is very basic. Keep it only if your course tests it.
```

---

## 💡 Tips

- Paste in small batches of 20 to 40 cards.
- Say the subject so wording stays accurate.
- Keep one language per deck.

---

## ⚠️ Limitations

- It cannot check facts against your textbook.
- It does not export to Anki or other app formats.
- It cannot judge which cards your exam will test.

---

## 🔗 Related skills

- 🧩 [Learning Portfolio Planner](../learning-portfolio-planner/README.md) — Plans projects that prove your new skills to others
- ☕ [Study Break Planner](../study-break-planner/README.md) — Plans short, useful breaks around your study blocks
- 🧠 [Active Recall Question Writer](../active-recall-question-writer/README.md) — Turns notes into questions that force you to remember, not reread

---

<div align="center">

[⬅️ Back to Learning skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
