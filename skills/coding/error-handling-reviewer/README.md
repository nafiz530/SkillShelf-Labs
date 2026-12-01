<div align="center">

# 🛟 Error Handling Reviewer

**Reviews how code handles failures and suggests safer patterns.**

![Category](https://img.shields.io/badge/Category-Coding-blue?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Intermediate-orange?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/error-handling-reviewer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/error-handling-reviewer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/coding/error-handling-reviewer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste code and get a review of how it handles failure. It finds bare excepts, silent fallbacks, lost stack traces, missing cleanup and unchecked results, then rewrites the riskiest part with specific error types and clear messages. You also get test cases that trigger each failure path. It works for exceptions, error codes and promise rejections.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/error-handling-reviewer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the code, name the language and say what can fail. |

---

## 🧪 Example

**📨 Input**

```text
def load_config(path):
    try:
        f = open(path)
        return json.load(f)
    except:
        return {}
```

**📬 Output**

```text
Findings: 1) Bare except catches everything, even KeyboardInterrupt. 2) Any failure returns {} silently. 3) The file is never closed.
Risk: A typo in the JSON looks identical to a missing file, so the app runs with wrong defaults and nobody sees why.
Safer Pattern:
def load_config(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        logger.warning("No config at %s, using defaults", path)
        return {}
    except json.JSONDecodeError as err:
        raise ValueError(f"Invalid JSON in {path}: {err}") from err
Test Cases: a missing path returns {} and logs a warning; a file containing {oops raises ValueError that names the path.
```

---

## 💡 Tips

- Say whether a failure should stop or fall back.
- Include the calling code when you can.
- Run the suggested failure tests yourself.

---

## ⚠️ Limitations

- It reviews only the code you paste.
- It cannot see runtime behavior or real logs.
- Patterns differ by framework, so check your team conventions.

---

## 🔗 Related skills

- 📖 [Code Readability Scorer](../code-readability-scorer/README.md) — Scores how readable code is and lists quick wins
- 🔤 [Naming Convention Enforcer](../naming-convention-enforcer/README.md) — Checks names against a style and lists the fixes
- 🔁 [Loop and Condition Tutor](../loop-and-condition-tutor/README.md) — Explains loops and conditionals with small runnable examples

---

<div align="center">

[⬅️ Back to Coding skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
