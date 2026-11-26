<div align="center">

# ✒️ Proofreader

**Finds typos and grammar slips, shows each fix, and returns a clean version.**

![Category](https://img.shields.io/badge/Category-Writing-green?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Beginner-brightgreen?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/writing/proofreader/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/writing/proofreader/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/writing/proofreader/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste the draft that has to be right — a cover letter, a blog post, a README — and the Proofreader skill does what a human proofreader does: finds the typos, the grammar slips, the missing words, and the punctuation errors, then checks consistency (headings, hyphens, US vs UK spelling, number style) across the whole text. Every fix is shown in a was → now table with a short reason, so you can accept or reject each one instead of trusting a black box. Sentences that parse but confuse get flagged for you rather than silently rewritten, and your voice survives the pass: a lively sentence stays lively. The output ends with the clean, corrected version, ready to paste.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/writing/proofreader/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** paste the finished draft, and say US or UK English if it matters. |

---

## 🧪 Example

**📨 Input**

```text
The teams roadmaps for Q3 are done, teh launch is planned
for july 14th and the color scheme is now final. Both the
old logo and the new one will stay in use, the old one in
legacy pages
```

**📬 Output**

```text
Fixes:
| Was | Now | Why |
|-----|-----|-----|
| teams roadmaps | team roadmaps | plural on the noun, not the modifier |
| teh | the | typo |
| july | July | months are capitalized |
| color / scheme | colour scheme | UK chosen: "colour" fits the rest? (only one spelling appears; flagged, not silently changed) |

Flagged, not changed: "Both the old logo and the new one will
stay in use, the old one in legacy pages" — comma splice plus
truncated ending; needs the author's decision.

Clean version:
The team roadmaps for Q3 are done, the launch is planned for
July 14th, and the colour scheme is now final. Both the old
logo and the new one will stay in use — the old one in legacy
pages [sentence flagged above, not silently extended].
```

*(Example output from a real run; spelling flagged because the draft gave only one data point.)*

---

## 💡 Tips

- Say the English variety (US or UK) up front to skip the flag step.
- Paste the whole document; consistency checks need the whole field.
- Code and markdown get reported, not edited; say if code fences should be left completely alone.

---

## ⚠️ Limitations

- It fixes language, not arguments; weak reasoning stays weak.
- Legal or trademark capitalization is flagged, not ruled on.

---

## 🔗 Related skills

- 🎭 [Tone Rewriter](../tone-rewriter/README.md) — changes the register, this skill fixes the errors
- ✉️ [Email Writer](../email-writer/README.md) — draft from notes first, then proofread the send button
- 📝 [README Writer](../../coding/readme-writer/README.md) — write the README, then proofread it

---

<div align="center">

[⬅️ Back to Writing skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
