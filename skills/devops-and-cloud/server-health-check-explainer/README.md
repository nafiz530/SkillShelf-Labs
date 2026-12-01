<div align="center">

# 🩺 Server Health Check Explainer

**Explains CPU, memory, disk and network readings in plain words.**

![Category](https://img.shields.io/badge/Category-DevOps%20%26%20Cloud-0369a1?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Beginner-brightgreen?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/server-health-check-explainer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/server-health-check-explainer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/devops-and-cloud/server-health-check-explainer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste your server numbers and get a plain-language explanation of CPU load, memory and swap, disk space and network traffic. Each reading is marked OK, Watch or Problem, and you are told which issue to look at first and which safe command to run next. It is a beginner-friendly server monitoring explainer for Linux top, free, df and dashboard output.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/server-health-check-explainer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste your CPU, memory, disk and network numbers and the number of CPU cores. |

---

## 🧪 Example

**📨 Input**

```text
4 CPU cores. CPU 92%. Load average 6.1. Memory 7.2 GB used of 8 GB, swap 1.5 GB used. Disk / is 88% full. Network about 50 Mbps in. Site feels slow.
```

**📬 Output**

```text
Overall: The server is overloaded and short on memory.
Readings Explained:
| Metric | Meaning | Status |
|---|---|---|
| CPU 92% | Processors almost fully busy | Problem |
| Load 6.1 on 4 cores | About 1.5 jobs per core, so work is queuing | Problem |
| Memory 7.2/8 GB (90%) | Little free RAM, swap in use | Watch |
| Disk 88% | Fine today, but filling | Watch |
| Network 50 Mbps in | Looks like normal traffic | OK |
Biggest Concern: Load above the core count means requests wait, which explains the slowness. Swap use adds to it because disk is slower than RAM.
Next Check: Run top and press M to sort by memory to find the process using the most.
```

---

## 💡 Tips

- Include the core count so load can be judged.
- Paste raw command output if you are unsure what matters.
- Note when the problem started.

---

## ⚠️ Limitations

- It sees a snapshot, not trends over time.
- Thresholds are rules of thumb, not guarantees.
- It cannot connect to your server.

---

## 🔗 Related skills

- 🌊 [Infrastructure Drift Analyzer](../infrastructure-drift-analyzer/README.md) — Explains why live infrastructure differs from code and how to reconcile it
- 💻 [Terminal Shortcut Coach](../terminal-shortcut-coach/README.md) — Teaches time-saving terminal shortcuts for your shell and tasks
- ⏪ [Release Rollback Planner](../release-rollback-planner/README.md) — Plans a safe rollback with triggers, steps and checks

---

<div align="center">

[⬅️ Back to DevOps & Cloud skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
