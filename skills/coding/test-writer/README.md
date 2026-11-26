<div align="center">

# 🧪 Test Writer

**Reads your code and writes unit tests that cover the normal path, edges, and errors.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/test-writer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/test-writer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/coding/test-writer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste a function or class and get back a test file that covers it: the normal path, the edge cases (empty, zero, one, many, null, unicode), and the error paths. The Test Writer skill first lists the behaviors it found — so you can see at a glance that nothing was missed — then writes one focused test per behavior, in arrange-act-assert shape, with names like `test_average_of_empty_list_raises` that explain themselves in a failure log. It defaults to the most common framework for your language (pytest, Jest, Vitest, JUnit, Go test) unless you name one, and it ends with the exact command to run the suite. Anything it genuinely cannot test from your paste is listed under "Not covered" instead of being papered over.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/test-writer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** paste your code and, if you like, name your test framework. |

---

## 🧪 Example

**📨 Input**

```python
def average(numbers):
    return sum(numbers) / len(numbers)
```

**📬 Output**

```text
Behaviors found: mean of a normal list, single item, and the empty-list error.

import pytest
from stats import average

def test_average_of_normal_list():
    assert average([2, 4, 6]) == 4

def test_average_of_single_item():
    assert average([9]) == 9

def test_average_of_empty_list_raises():
    with pytest.raises(ZeroDivisionError):
        average([])

How to run: pytest -q
Not covered: behavior when input is a generator (needs a list() call first).
```

*(Example output from a real run; the exception type matches the code as written.)*

---

## 💡 Tips

- Paste the code plus one line on how you run tests today; the output then drops in cleanly.
- Ask it to cover one more edge case you care about (negative numbers, unicode, big inputs) by name.
- Run the tests before trusting them; a test that fails for the wrong reason is a bug with a badge.

---

## ⚠️ Limitations

- It cannot run your code, so results depend on the code being logically correct.
- Tests for code that talks to the network or a database need your stubs or fixtures to run green.

---

## 🔗 Related skills

- 🔍 [Code Reviewer](../code-reviewer/README.md) — review the code first, then lock it in with tests
- ⛓️ [Code Review Pipeline](../code-review-pipeline/README.md) — the staged version that ends with a test checklist
- 🐞 [Explain an Error](../explain-error/README.md) — when a test fails and the traceback means nothing

---

<div align="center">

[⬅️ Back to Coding skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
