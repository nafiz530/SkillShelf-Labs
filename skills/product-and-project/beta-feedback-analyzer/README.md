<div align="center">

# 🧪 Beta Feedback Analyzer

**Sorts beta feedback into themes, severity and next steps.**

![Category](https://img.shields.io/badge/Category-Product%20%26%20Project-0f766e?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Intermediate-orange?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/product-and-project/beta-feedback-analyzer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/product-and-project/beta-feedback-analyzer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/product-and-project/beta-feedback-analyzer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste your beta feedback and get it sorted into themes with mention counts, severity ratings and clear next steps. It separates bugs from usability problems and feature requests, and flags feedback that conflicts. It is a beta tester feedback analysis and triage helper for product and QA teams.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/product-and-project/beta-feedback-analyzer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the beta comments, one per line, with platform if known. |

---

## 🧪 Example

**📨 Input**

```text
1. Could not log in on my iPhone, stuck on a spinner
2. Login spinner never ends (Android)
3. Search is hard to find
4. Where is the search box?
5. Love the dashboard, wish I could change colors
6. Spinner on login again after update
```

**📬 Output**

```text
Themes:
- Login spinner (comments 1, 2, 6) - 3 mentions, iPhone and Android, bug
- Search is hard to find (comments 3, 4) - 2 mentions, usability
- Dashboard colors (comment 5) - 1 mention, request
Severity:
- Login spinner: Blocker - users cannot enter the app, and it returned after an update.
- Search: Medium - users are confused but can still work.
- Dashboard colors: Low - single request, positive tone.
Next Steps:
- Login spinner: Fix now; engineering to reproduce on both platforms and check the latest update.
- Search: Investigate; design to test a more visible search box.
- Dashboard colors: Monitor; revisit if more testers ask.
```

---

## 💡 Tips

- Number the comments so they can be traced.
- Include how many testers there were.
- Say what the beta is meant to test.

---

## ⚠️ Limitations

- Small samples can mislead.
- It cannot reproduce bugs itself.
- Severity is a judgement from text alone.

---

## 🔗 Related skills

- 🔗 [Dependency Map Builder](../dependency-map-builder/README.md) — Maps tasks and teams that block each other and suggests an order
- 🧭 [Product Strategy Memo Writer](../product-strategy-memo-writer/README.md) — Writes a strategy memo with vision, bets, risks and metrics
- 🚀 [Launch Checklist Orchestrator](../launch-checklist-orchestrator/README.md) — Builds a cross-team launch checklist with owners and timing

---

<div align="center">

[⬅️ Back to Product & Project skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
