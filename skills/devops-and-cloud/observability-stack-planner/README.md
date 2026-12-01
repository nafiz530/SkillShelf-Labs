<div align="center">

# 🔭 Observability Stack Planner

**Plans logs, metrics and traces for a system with sensible alerts.**

![Category](https://img.shields.io/badge/Category-DevOps%20%26%20Cloud-0369a1?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Advanced-red?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/observability-stack-planner/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/observability-stack-planner/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/devops-and-cloud/observability-stack-planner/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Describe your system and get an observability plan covering logs, metrics and distributed traces. It recommends tools for your budget and team size, defines the signals worth collecting, designs alerts that point at user-facing symptoms, and sets retention and sampling to keep costs under control. You also see what was skipped, so you can add it later.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/observability-stack-planner/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe your services, platform, traffic, team size and budget. |

---

## 🧪 Example

**📨 Input**

```text
Services - checkout, inventory, payments - on Kubernetes. Peak 200 req/s. Team of 4, one person on call at a time. Low budget. No monitoring yet except pod restarts.
```

**📬 Output**

```text
Assumptions: Single cluster, peak 200 req/s, no dedicated SRE, incidents mostly slow checkouts and failed payments.
Signals: Metrics - request rate, error rate, p95 latency per service, pod restarts. Logs - structured JSON with request ID and no card data. Traces - checkout to payments path, about 20 traces per second at 10% sampling.
Tooling Options:
1. Open source - Prometheus, Grafana, Loki, Tempo with OpenTelemetry. Cheapest, needs upkeep.
2. Managed backend with OpenTelemetry exporters. Less work, pay per volume.
Alerts: Page if checkout 5xx exceeds 2% for 5 minutes. Page if checkout p95 exceeds 800 ms for 10 minutes. Ticket only for restarts, disk and slow burns.
Trade-offs: No custom business dashboards yet, 15-day log retention and 30-day metrics, and no tracing of inventory until needed. Revisit after the first month of incidents.
```

---

## 💡 Tips

- Share a past incident so signals match real needs.
- Start with fewer alerts and add as you learn.
- Review the plan after the first month.

---

## ⚠️ Limitations

- Cost figures are rough and vendor pricing changes.
- It cannot inspect your actual systems.
- Compliance and data residency needs must be added by you.

---

## 🔗 Related skills

- ⏪ [Release Rollback Planner](../release-rollback-planner/README.md) — Plans a safe rollback with triggers, steps and checks
- 🌊 [Infrastructure Drift Analyzer](../infrastructure-drift-analyzer/README.md) — Explains why live infrastructure differs from code and how to reconcile it
- 💻 [Terminal Shortcut Coach](../terminal-shortcut-coach/README.md) — Teaches time-saving terminal shortcuts for your shell and tasks

---

<div align="center">

[⬅️ Back to DevOps & Cloud skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
