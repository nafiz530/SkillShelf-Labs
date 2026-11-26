<div align="center">

# 🔎 Regex Explainer

**Explains any regular expression piece by piece, flags risky parts, offers a safer version.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/regex-explainer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/regex-explainer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/coding/regex-explainer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste a regular expression — one you wrote, one you found in a code review, or one that has been sitting in the codebase for years — and the Regex Explainer skill takes it apart token by token, in a table that shows each piece, what it matches, and what it means in plain English. It then walks the regex over sample strings so you can see exactly what gets matched and what does not, flags the risky parts (greedy quantifiers that swallow too much, missing anchors, catastrophic backtracking that can freeze a server), and, when one exists, offers a safer or simpler version that does the same job. It asks about your regex flavor when it matters, because JavaScript, Python, and grep do not agree on everything.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/regex-explainer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** paste the regex, ideally with sample text it should match and the language you are using it in. |

---

## 🧪 Example

**📨 Input**

```text
/^\d{3}-\d{4}$/
sample: "555-1234" and "5551234"
```

**📬 Output**

```text
What it matches, in one sentence: exactly three digits, a hyphen,
then four digits, with nothing before or after.

Piece by piece:
| Part | Matches | Meaning |
| ^   | start   | nothing may come before |
| \d{3} | 3 digits | three of 0-9 |
| -   | hyphen  | the literal - |
| \d{4} | 4 digits | four of 0-9 |
| $   | end     | nothing may come after |

On samples:
"555-1234"  -> full match
"5551234"   -> no match (missing hyphen)

Watch out: nothing risky; the pattern is anchored and bounded.
A safer version: ^[0-9]{3}-[0-9]{4}$ is identical, and stricter
in flavors where \d also matches non-ASCII digits.
```

*(Example output from a real run.)*

---

## 💡 Tips

- Include one string that should match and one that should not; the contrast teaches fastest.
- Name the flavor (Python, JavaScript, PCRE, grep) to avoid flavor-specific surprises.
- For anything security-sensitive (emails, cards, URLs), treat the explanation as a start, not an audit.

---

## ⚠️ Limitations

- Catastrophic backtracking can be described but proving it needs a real engine and input.
- Flavor differences are handled honestly, which means it may ask instead of guessing.

---

## 🔗 Related skills

- 🐞 [Explain an Error](../explain-error/README.md) — for the error the regex produced, not the regex itself
- 🔍 [Code Reviewer](../code-reviewer/README.md) — review the code the regex lives in

---

<div align="center">

[⬅️ Back to Coding skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
