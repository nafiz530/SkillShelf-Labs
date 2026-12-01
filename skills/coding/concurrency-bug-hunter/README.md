<div align="center">

# 🔀 Concurrency Bug Hunter

**Reviews code for race conditions, deadlocks and unsafe shared state.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/concurrency-bug-hunter/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/concurrency-bug-hunter/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/coding/concurrency-bug-hunter/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste threaded or async code and get a review focused on race conditions, deadlocks, lost updates and unsafe shared state. Each finding comes with the exact sequence of events that triggers it, a severity rating and the smallest practical fix. It is meant for flaky tests, intermittent bugs and code reviews where thread safety matters.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/concurrency-bug-hunter/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the code, name the language and describe the symptom you see. |

---

## 🧪 Example

**📨 Input**

```text
import threading
counter = 0
def worker():
    global counter
    for _ in range(100000):
        counter += 1
threads = [threading.Thread(target=worker) for _ in range(4)]
[t.start() for t in threads]; [t.join() for t in threads]
print(counter)  # expected 400000, sometimes less
```

**📬 Output**

```text
Shared State: the global counter, written by all 4 threads. Nothing protects it.
Findings: HIGH - lost update on counter += 1. This is read, add, write as three steps, not one atomic step. Interleaving: thread A reads 10, thread B reads 10, A writes 11, B writes 11, so one increment is lost.
Fixes: guard the update with a lock.
lock = threading.Lock()
def worker():
    global counter
    for _ in range(100000):
        with lock:
            counter += 1
Trade-off: the lock makes threads wait on each other, so it is slower. Faster option is a local count per thread, then add each total under the lock once.
Assumptions: CPython, where the global interpreter lock does not make += atomic. Test by running 20 times and asserting the result is 400000.
```

---

## 💡 Tips

- Say how many threads or workers run at once.
- Include the code that creates the threads or tasks.
- Mention any locks or queues already used.

---

## ⚠️ Limitations

- It cannot prove code is thread-safe.
- It cannot reproduce timing bugs by running code.
- Findings depend on the runtime and may not apply elsewhere.

---

## 🔗 Related skills

- 📋 [Test to Spec Converter](../test-to-spec-converter/README.md) — Reads existing tests and writes the behavior spec they imply
- ⚖️ [Technical Debt Prioritizer](../technical-debt-prioritizer/README.md) — Ranks debt items by risk, cost and payoff into a practical paydown plan
- 💡 [Beginner Project Idea Generator](../beginner-project-idea-generator/README.md) — Suggests small, finishable coding projects matched to your skills and interests

---

<div align="center">

[⬅️ Back to Coding skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
