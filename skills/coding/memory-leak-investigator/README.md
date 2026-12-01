<div align="center">

# 💧 Memory Leak Investigator

**Guides a step-by-step hunt for memory leaks from symptoms and traces.**

![Category](https://img.shields.io/badge/Category-Coding-blue?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Advanced-red?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/memory-leak-investigator/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/memory-leak-investigator/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/coding/memory-leak-investigator/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Describe a memory growth problem and paste what you have, and get a structured investigation. It separates real memory leaks from normal caching, ranks likely causes using your heap snapshots, profiler output or metrics, and plans the measurements that will prove each one. You finish with a likely fix, a way to verify it, and the assumptions behind the advice.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/memory-leak-investigator/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe the memory growth, the runtime, and paste any snapshots, metrics or traces. |

---

## 🧪 Example

**📨 Input**

```text
Node 20 API service. RSS rises from 300 MB at start to 1.4 GB after 24 hours, then the container is OOM-killed. Restart resets it.
Growth tracks daytime traffic. Heap snapshot at hour 20 shows a Map named sessions with about 400k entries.
Sessions are added on login. I do not remember adding any removal on logout.
```

**📬 Output**

```text
Symptom Summary: About 1.1 GB growth in 24 hours, roughly 46 MB per hour, tracking traffic and reset by restart. That pattern fits a leak, not a one-off cache fill.
Hypotheses:
1. Sessions Map never evicts entries (strong - 400k entries, no removal on logout).
2. Abandoned sessions from users who never log out (likely a cause of 1).
3. Event listeners or timers per session (unconfirmed, check next).
Investigation Plan: Take snapshots at hour 2 and hour 8 under similar load. Compare retained size by constructor and confirm Map entries grow with logins. Count login events versus Map size over an hour.
Likely Fix: Add a TTL, for example evict entries idle over 30 minutes, with a size cap and delete on logout. Verify by watching RSS flatten over 24 hours.
Assumptions: Traffic is similar day to day, sessions are not meant to live forever, and no native addon is involved.
```

---

## 💡 Tips

- Give memory readings at several times, not just one.
- Capture snapshots under comparable load.
- Test fixes in staging before production.

---

## ⚠️ Limitations

- It cannot read raw heap dumps, only text summaries you paste.
- Without measurements, conclusions stay hypotheses.
- Native and third-party library leaks may need specialized tools.

---

## 🔗 Related skills

- 🔤 [Naming Convention Enforcer](../naming-convention-enforcer/README.md) — Checks names against a style and lists the fixes
- 🔁 [Loop and Condition Tutor](../loop-and-condition-tutor/README.md) — Explains loops and conditionals with small runnable examples
- 🛟 [Error Handling Reviewer](../error-handling-reviewer/README.md) — Reviews how code handles failures and suggests safer patterns

---

<div align="center">

[⬅️ Back to Coding skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
