<div align="center">

# ⚖️ Prompt Version Comparer

**Compares two prompt versions and says which is stronger and why.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/prompt-version-comparer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/prompt-version-comparer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/ai-and-prompting/prompt-version-comparer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste two versions of a prompt and the goal, and it compares them on clarity, constraints, output format and risk. You get a clear verdict, a side-by-side list of differences, weak spots, and a suggested merged prompt. It is a quick prompt A/B review for people who tweak prompts and want to know whether a change really helped.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/ai-and-prompting/prompt-version-comparer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste Prompt A, Prompt B, and one line on what the prompt should achieve. |

---

## 🧪 Example

**📨 Input**

```text
Goal. Summarize meeting notes for busy managers.
Prompt A. Summarize these notes.
Prompt B. Summarize these notes in 5 bullets max. End with a list of action items with owners. Do not add information not in the notes.
```

**📬 Output**

```text
Verdict: Prompt B wins, medium-high confidence (untested on real outputs).
Differences:
- Length. A has no limit; B caps at 5 bullets.
- Structure. A is open; B asks for action items with owners.
- Honesty. Only B forbids adding information.
Risks:
- A may return a long, uneven summary.
- B never names the audience, and 5 bullets may drop detail on long meetings.
Suggested Merge: Summarize these notes for busy managers in 5 bullets max. End with action items and owners. Use only what is in the notes.
```

---

## 💡 Tips

- Paste real outputs from each prompt if you have them.
- Change only one thing between versions so the gain is clear.
- Re-test the merged prompt before you trust it.

---

## ⚠️ Limitations

- It cannot run the prompts, so results are predictions.
- Different AI models respond differently to the same wording.
- A winner on paper may still lose on your real data.

---

## 🔗 Related skills

- 📏 [Output Style Guide Writer](../output-style-guide-writer/README.md) — Writes a style guide so AI output stays consistent
- 🤖 [Multi-Agent Role Designer](../multi-agent-role-designer/README.md) — Designs roles, tools and hand-offs for several cooperating agents
- 📓 [Prompt Diary Keeper](../prompt-diary-keeper/README.md) — Logs prompts and results so you can see what works

---

<div align="center">

[⬅️ Back to AI & Prompting skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
