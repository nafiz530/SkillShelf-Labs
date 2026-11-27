<div align="center">

# 📟 Log Analyzer

**Reads log excerpts and surfaces the error chain and likeliest root cause.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/log-analyzer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/log-analyzer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/developer-extras/log-analyzer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste the excerpt and the rough time of trouble; get the incident shaped: the turning-point line, the chain from first warning to blast radius (symptoms separated from causes), timing oddities like retry storms or suspiciously-clean health checks, a best-guess root cause with a confidence level, and the exact next probes — what to grep and what to enable. The difference between scrolling logs and reading them.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/log-analyzer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the log excerpt and say when things went wrong. |

---

## 🧪 Example

**📨 Input**

```text
Excerpt: 02:14:01 INFO health ok; 02:14:03 WARN db pool 80%; 02:14:05 WARN db pool 95%; 02:14:06 ERROR connection timeout; 02:14:06 ERROR connection timeout; 02:14:06 ERROR connection timeout; 02:14:09 INFO health ok.
```

**📬 Output**

> Turning point: 02:14:03 — pool saturation is where ok ends.
> The chain: pool climbs 80 to 95% in 2s → three timeouts at 02:14:06 → health says ok 3s later while requests were still failing: a shallow check.
> Anomalies: three timeouts in one second; the 2-second pool climb suggests a burst query, not a slow leak.
> Root cause (best guess, medium): a burst of slow queries saturating the pool — likely a missing index on a new query pattern. Probe: the slow query log for 02:13-02:15, and pool metrics history.

---

## 💡 Tips

- Read backward from the crash; the cause walks in front of the noise.
- Timestamps are evidence — gaps and storms are clues.

---

## ⚠️ Limitations

- It reads what is pasted; more context can change the story.
- Correlation is not causation — its guesses say so.

---

## 🔗 Related skills

- 🐛 [Bug Repro Writer](../bug-repro-writer/README.md) — turn the finding into a report
- 🐞 [Explain an Error](../../coding/explain-error/README.md) — decode the specific error text

---

<div align="center">

[⬅️ Back to Developer Extras skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
