<div align="center">

# 📈 Algorithm Complexity Analyzer

**Works out time and space complexity and suggests faster approaches.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/algorithm-complexity-analyzer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/algorithm-complexity-analyzer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/coding/algorithm-complexity-analyzer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste code or describe an algorithm and get its time complexity and space complexity in Big O notation, with the reasoning shown step by step. It also suggests faster approaches, such as using a hash set, sorting first or caching, and spells out the trade-offs. It is useful for interview preparation, code optimization and understanding why a loop gets slow on large data.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/algorithm-complexity-analyzer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the code or algorithm and say how large the input usually gets. |

---

## 🧪 Example

**📨 Input**

```text
def has_duplicates(items):
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if items[i] == items[j]:
                return True
    return False
```

**📬 Output**

```text
Complexity
Time O(n^2) worst case, O(1) best case (first two items match). Space O(1).

Reasoning
n is len(items). The inner loop runs n-1, n-2, ... 1 times, which sums to n(n-1)/2 comparisons. That is O(n^2). No extra structures are created.

Faster Approach
def has_duplicates(items):
    return len(set(items)) != len(items)
Time O(n) on average, space O(n).

Trade-offs
Uses O(n) extra memory, which matters for huge lists. Items must be hashable. Sorting first gives O(n log n) time with little extra space if you may reorder the list.

Assumptions
Hashing and equality checks cost O(1). Items are comparable with ==.
```

---

## 💡 Tips

- Mention realistic input sizes so trade-offs make sense.
- Say if memory is tight.
- Time the real code too, since Big O ignores constants.

---

## ⚠️ Limitations

- Big O ignores constant factors and real hardware effects.
- Complex recursion may need a closer manual check.
- It cannot measure actual runtime.

---

## 🔗 Related skills

- 🌍 [Language Migration Helper](../language-migration-helper/README.md) — Translates code between languages and flags idioms that do not carry over
- 🏛️ [Design Pattern Advisor](../design-pattern-advisor/README.md) — Recommends a fitting design pattern for a described problem, with trade-offs
- 💬 [Code Comment Writer](../code-comment-writer/README.md) — Adds clear, useful comments to uncommented code without stating the obvious

---

<div align="center">

[⬅️ Back to Coding skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
