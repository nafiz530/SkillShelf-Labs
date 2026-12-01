<div align="center">

# 🏛️ Design Pattern Advisor

**Recommends a fitting design pattern for a described problem, with trade-offs.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/design-pattern-advisor/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/design-pattern-advisor/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/coding/design-pattern-advisor/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Describe a design problem in your code and get a recommended design pattern, such as Strategy, Factory, Observer, Adapter or Decorator, with a short code sketch. It explains why the pattern fits, what it costs and what simpler options exist. It helps with object-oriented design, extensibility and cleaning up large conditional logic.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/design-pattern-advisor/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe the problem, what the code does now and what you expect to change. |

---

## 🧪 Example

**📨 Input**

```text
Our send_notification(user, message, channel) function has a big if/else for email, SMS and push. Product wants WhatsApp and Slack next quarter. It is getting hard to test. Python, small team.
```

**📬 Output**

```text
Recommendation
Strategy pattern. Put each channel behind the same send(user, message) method and pick one at runtime.

Why It Fits
The behavior that varies is the sending method. The caller stays the same. Each channel can be tested alone and new ones need no edits to old code.

Sketch
class EmailSender:
    def send(self, user, message): ...
class SmsSender:
    def send(self, user, message): ...
SENDERS = {"email": EmailSender(), "sms": SmsSender()}
def send_notification(user, message, channel):
    SENDERS[channel].send(user, message)

Trade-offs
More small classes and one registry to maintain. Overkill if you only ever have 2 channels.

Alternatives
A plain dict of functions is lighter in Python and often enough. Keep the if/else if channels will not grow.
```

---

## 💡 Tips

- Say what changes most often, since that decides the pattern.
- Mention team size and how much complexity is acceptable.
- Ask for the simplest option first.

---

## ⚠️ Limitations

- It cannot see your whole codebase, only your description.
- Pattern fit is a judgment, not a proof.
- Sketches are outlines, not production code.

---

## 🔗 Related skills

- 📈 [Algorithm Complexity Analyzer](../algorithm-complexity-analyzer/README.md) — Works out time and space complexity and suggests faster approaches
- 🔥 [Performance Profile Interpreter](../performance-profile-interpreter/README.md) — Reads profiler output and points to the real bottleneck and likely fixes
- 🏷️ [Variable Name Improver](../variable-name-improver/README.md) — Suggests clearer names for variables, functions and classes, with reasons

---

<div align="center">

[⬅️ Back to Coding skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
