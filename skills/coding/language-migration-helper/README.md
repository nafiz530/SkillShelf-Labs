<div align="center">

# 🌍 Language Migration Helper

**Translates code between languages and flags idioms that do not carry over.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/language-migration-helper/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/language-migration-helper/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/coding/language-migration-helper/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste code in one language and get it translated into another, such as Python to JavaScript, Java to Go or JavaScript to TypeScript. It does not just copy syntax. It uses the target language's idioms and flags differences in string handling, number types, error handling and libraries. You also get a short list of checks to confirm the port behaves the same.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/language-migration-helper/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the code and name the source and target languages. |

---

## 🧪 Example

**📨 Input**

```text
Python to JavaScript:
def word_counts(text):
    counts = {}
    for w in text.lower().split():
        counts[w] = counts.get(w, 0) + 1
    return counts
```

**📬 Output**

```text
Translated Code
function wordCounts(text) {
  const counts = new Map();
  const words = text.toLowerCase().split(/\s+/).filter(Boolean);
  for (const w of words) {
    counts.set(w, (counts.get(w) || 0) + 1);
  }
  return counts;
}

Idioms That Changed
- Python's split() with no argument drops empty strings. JavaScript needs split(/\s+/) plus filter(Boolean).
- dict.get(w, 0) becomes (counts.get(w) || 0). A Map is used because a plain object breaks on words like "constructor".

Check After
wordCounts("") should be an empty Map. wordCounts("  a  A b ") should give a: 2, b: 1.
```

---

## 💡 Tips

- Include sample inputs and expected outputs for the checks.
- Mention the target version, such as Node 22 or Python 3.12.
- Port one function at a time for bigger projects.

---

## ⚠️ Limitations

- It cannot run either version to prove they match.
- Framework-heavy code may need manual redesign.
- Library equivalents change over time, so verify them.

---

## 🔗 Related skills

- 👃 [Code Smell Detector](../code-smell-detector/README.md) — Spots duplication, long functions and tangled logic, and ranks what to fix first
- 📈 [Algorithm Complexity Analyzer](../algorithm-complexity-analyzer/README.md) — Works out time and space complexity and suggests faster approaches
- 🔥 [Performance Profile Interpreter](../performance-profile-interpreter/README.md) — Reads profiler output and points to the real bottleneck and likely fixes

---

<div align="center">

[⬅️ Back to Coding skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
