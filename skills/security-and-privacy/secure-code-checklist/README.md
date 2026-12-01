<div align="center">

# 🛡️ Secure Code Checklist

**Reviews code against common web-security mistakes and gives fixes.**

![Category](https://img.shields.io/badge/Category-Security%20%26%20Privacy-b91c1c?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Intermediate-orange?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/secure-code-checklist/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/secure-code-checklist/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/security-and-privacy/secure-code-checklist/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste a code snippet and get a security review focused on the mistakes that cause most web breaches. It checks for SQL injection, cross-site scripting (XSS), command injection, path traversal, weak authentication and leaked secrets. Each finding has a severity and a fix, and the main issues come back as corrected code.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/security-and-privacy/secure-code-checklist/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the code and say the language, framework and what user data it handles. |

---

## 🧪 Example

**📨 Input**

```text
@app.route("/user")
def user():
    name = request.args["name"]
    row = db.execute("SELECT * FROM users WHERE name = '" + name + "'").fetchone()
    return f"<h1>Hello {name}</h1>"
```

**📬 Output**

```text
Summary: High risk. Both findings are exploitable by any visitor.
Findings:
| Severity | Where | Issue | Fix |
| High | db.execute line | SQL injection, since name is joined into the query | Use a parameterized query |
| Medium | return line | Reflected XSS, since name is put into HTML unescaped | Escape the value before output |
Fixed Code:
from markupsafe import escape
row = db.execute("SELECT * FROM users WHERE name = ?", (name,)).fetchone()
return f"<h1>Hello {escape(name)}</h1>"
Not Checked: Authentication on this route, whether row is used safely, and the database driver's placeholder style (use %s for some drivers).
```

---

## 💡 Tips

- Include the function that reads input and the one that uses it.
- Mention whether the code is internet-facing.
- Remove real keys and passwords before pasting.

---

## ⚠️ Limitations

- It reviews only the code you paste, not the whole system.
- It can miss logic flaws that depend on your business rules.
- It does not run the code or scan dependencies.

---

## 🔗 Related skills

- 🆘 [Account Recovery Checklist](../account-recovery-checklist/README.md) — Walks through securing accounts after a suspected hack or lost device
- 📦 [Dependency Vulnerability Triage](../dependency-vulnerability-triage/README.md) — Ranks reported package vulnerabilities by real risk and upgrade effort
- 🚨 [Incident Response Checklist](../incident-response-checklist/README.md) — Builds a calm first-hour checklist for a suspected security incident

---

<div align="center">

[⬅️ Back to Security & Privacy skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
