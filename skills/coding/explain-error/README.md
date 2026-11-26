<div align="center">

# 🐞 Explain an Error

**Turns a confusing error message into a plain explanation and a step-by-step fix.**

![Category](https://img.shields.io/badge/Category-Coding-blue?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Beginner-brightgreen?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/explain-error/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/explain-error/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/coding/explain-error/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste an error and get four things: **what happened**, **why it happened**, **how to fix it**, and **how to confirm the fix**. Clear enough for newcomers, quick enough for experienced developers.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/explain-error/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste your error, plus the code that caused it if you have it. |

---

## 🧪 Example

**📨 Input**

```text
Traceback (most recent call last):
  File "app.py", line 3, in <module>
    print(user_name)
NameError: name 'user_name' is not defined
```

**📬 Output**

> **What happened**
> Python stopped on line 3 of `app.py` because it reached the name `user_name` and does not know what it is. The line that names the real problem is the last one: `NameError: name 'user_name' is not defined`. A "name" here just means a variable.
>
> **Why it happened**
> Most likely, `user_name` was never given a value before `print(user_name)` ran. Other possible causes:
> 1. It is spelled differently where you created it (for example `username` or `User_name`). Python treats capital letters as different letters.
> 2. It was created inside a function or another file, so line 3 cannot see it.
>
> **How to fix it**
> 1. Create the variable before you use it:
>    ```python
>    user_name = "Sam"
>    print(user_name)
>    ```
> 2. If you already create it somewhere, compare the spelling and capitals character by character.
> 3. If it lives inside a function, return it from the function or create it at the top level of the file.
>
> **How to check it worked**
> Run `python app.py` again. You should see `Sam` printed and no traceback.

---

## 💡 Tips

- Include the code around the error, not only the message.
- Mention your language and tool versions if you know them.

---

## ⚠️ Limitations

- It cannot see your files. Paste the relevant code.
- Always read a fix before running it, especially commands.

---

## 🔗 Related skills

- 🌿 [Git Helper](../git-helper/README.md) — when the error is a Git message, not a traceback
- 🔎 [Regex Explainer](../regex-explainer/README.md) — when the error came from a pattern you pasted
- 🧪 [Test Writer](../test-writer/README.md) — lock the fix in with a regression test

---

<div align="center">

[⬅️ Back to Coding skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
