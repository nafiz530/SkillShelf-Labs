<div align="center">

# 🐛 Bug Repro Writer

**Turns a vague bug report into minimal, reproducible steps.**

![Category](https://img.shields.io/badge/Category-Developer%20Extras-3f3f46?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Intermediate-orange?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/bug-repro-writer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/bug-repro-writer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/developer-extras/bug-repro-writer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

It logs me out sometimes becomes a fixable report: expected vs actual stated, the user's experience interviewed into numbered repeatable steps, the reproduction minimized until only the needed steps remain, environment captured with gaps marked, and the missing pieces a fixer will ask for listed before they have to ask. Bug reports that get assigned rather than bounced.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/bug-repro-writer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe the bug as it happened to you; versions and traces help. |

---

## 🧪 Example

**📨 Input**

```text
The app keeps logging me out sometimes, like when I open it in the morning it just shows login again. Sometimes mid-day too.
```

**📬 Output**

> Title: Session expires early when the app was closed overnight.
> Steps: 1) Log in. 2) Close the app fully — not minimize. 3) Wait 8+ hours or overnight. 4) Open the app.
> Expected: still logged in (session length is 30 days per settings). Actual: login screen; session lost.
> Environment: Android 13, app v2.4.1 (add: phone model); the mid-day case is not yet minimized — the trigger still needs finding.
> Missing pieces: whether it happens without the overnight closure, and one logcat capture at step 4.

---

## 💡 Tips

- Timing patterns are clues — note when it happens and when it does not.
- One bug, one report; file the second case separately.

---

## ⚠️ Limitations

- It structures reports; it cannot run the reproduction.
- Disappearing bugs get an honest may-not-reproduce label.

---

## 🔗 Related skills

- 🐞 [Explain an Error](../../coding/explain-error/README.md) — when there is a trace to decode
- 📟 [Log Analyzer](../log-analyzer/README.md) — mine the logs for the trigger

---

<div align="center">

[⬅️ Back to Developer Extras skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
