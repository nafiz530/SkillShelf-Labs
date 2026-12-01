<div align="center">

# 🔌 API Endpoint Designer

**Designs clear REST endpoints, methods, payloads and error responses.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/api-endpoint-designer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/api-endpoint-designer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/coding/api-endpoint-designer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Describe what your app needs and get a clean REST API design with endpoints, HTTP methods, status codes, JSON request and response examples and error handling. It follows common conventions so the API is easy to use and to document. Good for planning backend routes before you write code or for cleaning up inconsistent endpoints.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/api-endpoint-designer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe the feature, who uses the API and any rules like login or pagination. |

---

## 🧪 Example

**📨 Input**

```text
Design an API for a to-do app. Users sign in, create tasks with a title and due date, mark them done, and list their own tasks.
```

**📬 Output**

```text
Resources: users own many tasks. Only tasks need endpoints; the user comes from the token.
Endpoints:
| Method | Path | Purpose | Success |
| GET | /tasks?done=false&page=1 | List my tasks | 200 |
| POST | /tasks | Create a task | 201 |
| GET | /tasks/{id} | Get one task | 200 |
| PATCH | /tasks/{id} | Update title, due date or done | 200 |
| DELETE | /tasks/{id} | Delete a task | 204 |
Payloads: POST /tasks body {"title": "Pay rent", "dueDate": "2026-12-01"} returns {"id": 7, "title": "Pay rent", "dueDate": "2026-12-01", "done": false}.
Errors: {"error": {"code": "not_found", "message": "Task 7 does not exist"}}. Use 400 for invalid input, 401 for a missing token, 404 for an unknown or someone else's task.
Assumptions: bearer token auth, ISO 8601 dates, 20 tasks per page. Open question: should done tasks be deleted or archived?
```

---

## 💡 Tips

- Paste your existing endpoints if you want a review.
- Say if you need versioning such as /v1.
- Mention expected data volume so pagination is right.

---

## ⚠️ Limitations

- It does not generate server code or an OpenAPI file unless asked.
- It cannot test the design against real traffic.
- GraphQL and event-driven designs are out of scope.

---

## 🔗 Related skills

- 🧾 [JSON Formatter and Explainer](../json-formatter-and-explainer/README.md) — Cleans up messy JSON, explains each field and spots syntax errors
- 🗄️ [Database Schema Designer](../database-schema-designer/README.md) — Turns app requirements into tables, keys, relations and indexes
- 📋 [Test to Spec Converter](../test-to-spec-converter/README.md) — Reads existing tests and writes the behavior spec they imply

---

<div align="center">

[⬅️ Back to Coding skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
