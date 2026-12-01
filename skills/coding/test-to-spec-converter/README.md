<div align="center">

# 📋 Test to Spec Converter

**Reads existing tests and writes the behavior spec they imply.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/test-to-spec-converter/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/test-to-spec-converter/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/coding/test-to-spec-converter/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste your unit tests and get a readable behavior specification of what the code is expected to do. Each test becomes a clear rule, with edge cases listed and untested areas flagged. It is useful for documenting legacy code, onboarding new team members, reviewing test coverage and writing requirements from existing tests.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/test-to-spec-converter/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the test code and tell us the name of the thing being tested. |

---

## 🧪 Example

**📨 Input**

```text
test('empty cart totals 0', () => expect(total([])).toBe(0));
test('sums price times qty', () => expect(total([{price: 5, qty: 2}, {price: 1, qty: 3}])).toBe(13));
test('negative qty throws', () => expect(() => total([{price: 5, qty: -1}])).toThrow());
```

**📬 Output**

```text
Behavior Rules (total):
- When the cart is empty, the total is 0.
- When items exist, the total is the sum of price times quantity for each item (5 x 2 + 1 x 3 = 13).
- When an item has a negative quantity, total throws an error.
Edge Cases: empty list; negative quantity; multiple items with different quantities.
Not Covered: zero quantity, negative or missing price, decimal rounding, tax or discounts, and what type of error is thrown.
Questions: none; all three tests are clear, but the error message for negative quantity is not specified.
```

---

## 💡 Tips

- Include test names; good names improve the spec.
- Paste related tests together so rules group well.
- Tell us who will read the spec.

---

## ⚠️ Limitations

- It only knows what the tests show, not the real code.
- Poorly named tests give vague rules.
- It does not measure code coverage.

---

## 🔗 Related skills

- 🐞 [Debugging Question Asker](../debugging-question-asker/README.md) — Asks the right questions one at a time to help you find a bug yourself
- 🔀 [Concurrency Bug Hunter](../concurrency-bug-hunter/README.md) — Reviews code for race conditions, deadlocks and unsafe shared state
- 🏛️ [Architecture Decision Record Writer](../architecture-decision-record-writer/README.md) — Writes ADRs with context, options, trade-offs and the decision

---

<div align="center">

[⬅️ Back to Coding skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
