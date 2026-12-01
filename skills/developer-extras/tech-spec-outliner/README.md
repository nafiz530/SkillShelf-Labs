<div align="center">

# 📐 Tech Spec Outliner

**Outlines a technical spec with goals, design, risks and open questions.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/tech-spec-outliner/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/tech-spec-outliner/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/developer-extras/tech-spec-outliner/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Describe the problem and your constraints, and get a technical spec outline you can discuss with your team. It includes goals, non-goals, a proposed design with one alternative, risks and open questions. It is a design doc and RFC outline helper for software engineers planning features.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/developer-extras/tech-spec-outliner/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe the problem, the systems involved and any constraints. |

---

## 🧪 Example

**📨 Input**

```text
Add rate limiting to our public REST API. 3 services behind one gateway. Redis is available. Peak about 200 requests per second.
```

**📬 Output**

```text
Goals:
- Limit each API key to a fixed number of requests per minute.
- Return 429 with a Retry-After header when exceeded.
- Add under 5 ms to request time (target).
Non-Goals: Per-endpoint pricing tiers, billing, bot detection.
Proposed Design: Enforce at the gateway using a Redis counter per key and time window. Alternative considered: in-memory counters per service, which are inaccurate across 3 services.
Risks:
- Redis outage. Mitigation: fail open with an alert.
- Bursts at window edges. Mitigation: consider a sliding window.
Open Questions:
- What limits per plan? (product)
- Should internal services be exempt? (platform team)
```

---

## 💡 Tips

- Include traffic or size numbers.
- Name tools you must use.
- Share the outline early.

---

## ⚠️ Limitations

- It does not know your codebase.
- The design is a starting point, not a decision.
- Capacity numbers need real testing.

---

## 🔗 Related skills

- 🔀 [Pull Request Description Writer](../pull-request-description-writer/README.md) — Writes a PR description with what, why, testing and risks
- 🚀 [Repo Onboarding Guide Writer](../repo-onboarding-guide-writer/README.md) — Writes a guide that gets a new contributor running in an hour
- 🚚 [Migration Guide Writer](../migration-guide-writer/README.md) — Writes a step-by-step migration guide between versions or tools

---

<div align="center">

[⬅️ Back to Developer Extras skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
