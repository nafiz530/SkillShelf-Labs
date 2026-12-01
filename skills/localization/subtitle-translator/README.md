<div align="center">

# 🎬 Subtitle Translator

**Translates subtitles while respecting timing and line length.**

![Category](https://img.shields.io/badge/Category-Localization-0ea5e9?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Intermediate-orange?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/subtitle-translator/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/subtitle-translator/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/localization/subtitle-translator/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste subtitle cues and a target language and get translations that respect timing and line length. Each cue is checked for characters per line and reading speed, and any problem is flagged. It is useful for SRT subtitle translation, video localization and captions.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/localization/subtitle-translator/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste your SRT cues and the target language, plus any line or speed limits. |

---

## 🧪 Example

**📨 Input**

```text
Spanish, max 42 chars per line, 17 chars/sec.
1
00:00:01,000 --> 00:00:03,500
I told you not to open that door.
2
00:00:03,600 --> 00:00:06,000
Well, now we have to run!
```

**📬 Output**

```text
Translated Cues:
1
00:00:01,000 --> 00:00:03,500
Te dije que no abrieras esa puerta.
2
00:00:03,600 --> 00:00:06,000
¡Pues ahora tenemos que correr!
Timing Notes:
- Cue 1: 35 characters in 2.5 s, about 14 per second. Within limits.
- Cue 2: 31 characters in 2.4 s, about 13 per second. Within limits.
Flags: None. Both cues fit on one line, so no line break was needed.
```

---

## 💡 Tips

- Send the full scene so context is clear.
- State your platform's character limits.
- Mention if the speaker is formal or casual.

---

## ⚠️ Limitations

- It cannot watch the video, so visual jokes may be missed.
- Reading speed math is approximate.
- A native reviewer should check final subtitles.

---

## 🔗 Related skills

- 🧭 [Cultural Sensitivity Checker](../cultural-sensitivity-checker/README.md) — Flags images, colors and phrases that may land badly in a market
- ✅ [Locale QA Checklist](../locale-qa-checklist/README.md) — Builds a QA checklist for testing a product in a new locale
- 🧹 [Translation Memory Cleaner](../translation-memory-cleaner/README.md) — Cleans duplicates and conflicts from a translation memory

---

<div align="center">

[⬅️ Back to Localization skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
