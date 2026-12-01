<div align="center">

# 🔥 Performance Profile Interpreter

**Reads profiler output and points to the real bottleneck and likely fixes.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/performance-profile-interpreter/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/performance-profile-interpreter/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/coding/performance-profile-interpreter/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste output from a profiler, such as Python cProfile, a flame graph summary or timing logs, and get a plain explanation of where the time goes. It finds the real bottleneck, shows the evidence with numbers and suggests ranked fixes like batching queries, caching or adding an index. It helps with slow scripts, slow requests and performance tuning when you are not sure what to optimize.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/performance-profile-interpreter/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the profiler output and say what the program does. |

---

## 🧪 Example

**📨 Input**

```text
cProfile, total 4.81 s
ncalls  tottime  cumtime  function
1       0.002    4.810    main
1       0.010    4.790    load_report
1200    0.050    4.300    get_user
1200    4.200    4.200    {method 'execute' of 'sqlite3.Cursor'}
1       0.300    0.300    render
```

**📬 Output**

```text
Bottleneck
get_user running one database query per row. The 1200 execute calls take 4.2 s of 4.81 s, about 87% of runtime.

Evidence
- 1200 calls to get_user, each calling execute once. That is about 3.5 ms per query.
- Time is in execute itself (tottime 4.200), so the database is the cost, not Python code.
- render takes only 0.3 s, so it is not worth tuning yet.

Likely Fixes
1. Fetch all users in one query (WHERE id IN (...) or a JOIN). Expect close to 4 s saved.
2. Cache repeated user lookups if ids repeat.
3. Check the lookup column has an index.

Measure Next
Re-run the profile and check execute calls drop from 1200 to a handful. Compare total time against 4.81 s.
```

---

## 💡 Tips

- Include the total run time.
- Profile a realistic workload, not a tiny test.
- Fix one thing and profile again.

---

## ⚠️ Limitations

- It only sees the numbers you paste, not the code behind them.
- One profile run can be misleading.
- It cannot profile or run your program.

---

## 🔗 Related skills

- 🏛️ [Design Pattern Advisor](../design-pattern-advisor/README.md) — Recommends a fitting design pattern for a described problem, with trade-offs
- 💬 [Code Comment Writer](../code-comment-writer/README.md) — Adds clear, useful comments to uncommented code without stating the obvious
- 🔄 [Pseudocode to Code Converter](../pseudocode-to-code-converter/README.md) — Turns plain-language steps or pseudocode into working code in your chosen language

---

<div align="center">

[⬅️ Back to Coding skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
