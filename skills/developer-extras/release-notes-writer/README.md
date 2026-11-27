<div align="center">

# 🚀 Release Notes Writer

**Writes user-facing release notes from your changelog entry.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/release-notes-writer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/release-notes-writer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/developer-extras/release-notes-writer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

The changelog entry becomes the announcement: one headline change leading, a 3-5-line short version that stands alone for mobile skimmers, details grouped by what-it-means rather than what-was-refactored, a try-this action for each headline item, and breaking changes placed at the top where the upgrader's morning deserves them. For GitHub releases, store updates, and the what-we-shipped email.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/release-notes-writer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the changelog entry or PR list, and say where the notes go. |

---

## 🧪 Example

**📨 Input**

```text
GitHub release notes for v1.4: Added dark mode; Fixed login loop; Changed export path; Internal: new cache layer.
```

**📬 Output**

> Headline: Dark mode is here.
> Short version: dark mode for late nights; the login loop that ate some sessions is fixed; exports now land in /exports — move your scripts if they hardcode the old path; a new cache makes the app feel faster on second load.
> Grouped details: Nicer — dark mode, Settings → Appearance → Dark, follows your system setting. Fixed — the login loop; sessions stopped mid-redirect; if you were logged out recently, sign in once and it holds.
> Upgrade note: Changed — export path is now /exports (was /tmp/export); check scripts that reference the old path.

---

## 💡 Tips

- Write the short version first; if it works alone, the notes work.
- Breaking changes lead — burying them reads as burying them.

---

## ⚠️ Limitations

- It writes from your entry; it cannot test the new features.
- App-store review rules are platform law.

---

## 🔗 Related skills

- ⚙️ [Changelog Generator](../changelog-generator/README.md) — the structured entry these are built from
- 🗞️ [Headline Generator](../../writing/headline-generator/README.md) — more headline options

---

<div align="center">

[⬅️ Back to Developer Extras skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
