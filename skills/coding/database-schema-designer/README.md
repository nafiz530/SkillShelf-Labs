<div align="center">

# 🗄️ Database Schema Designer

**Turns app requirements into tables, keys, relations and indexes.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/database-schema-designer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/database-schema-designer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/coding/database-schema-designer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Describe your app in plain words and get a relational database schema with tables, primary and foreign keys, constraints and indexes. It explains the relationships and trade-offs so you can judge the design. A handy tool for planning SQL tables, entity relationships and normalization before you start building.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/coding/database-schema-designer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Describe what the app stores and the main questions it must answer. |

---

## 🧪 Example

**📨 Input**

```text
Library app. Members borrow books. I need to see what a member has borrowed and which books are overdue. Members have unique emails.
```

**📬 Output**

```text
Entities: members (1) to loans (many); books (1) to loans (many). A loan links one member to one book.
Schema SQL:
CREATE TABLE members (id SERIAL PRIMARY KEY, name TEXT NOT NULL, email TEXT NOT NULL UNIQUE);
CREATE TABLE books (id SERIAL PRIMARY KEY, title TEXT NOT NULL, author TEXT NOT NULL);
CREATE TABLE loans (id SERIAL PRIMARY KEY, member_id INT NOT NULL REFERENCES members(id), book_id INT NOT NULL REFERENCES books(id), loaned_on DATE NOT NULL, due_on DATE NOT NULL, returned_on DATE);
Indexes: CREATE INDEX idx_loans_member ON loans(member_id); for a member's history. CREATE INDEX idx_loans_open_due ON loans(due_on) WHERE returned_on IS NULL; for overdue lookups.
Trade-offs: books has no copy count, so two physical copies of one title cannot be lent separately. Add a copies table if that matters. Overdue is computed from due_on and returned_on, not stored.
```

---

## 💡 Tips

- List the 3 most common queries you expect.
- Say which database you will use.
- Mention rules like unique emails or soft deletes.

---

## ⚠️ Limitations

- It cannot measure real performance or tune a live database.
- It does not design migrations for existing data.
- NoSQL and document designs are not its focus.

---

## 🔗 Related skills

- 🔌 [API Endpoint Designer](../api-endpoint-designer/README.md) — Designs clear REST endpoints, methods, payloads and error responses
- 🐞 [Debugging Question Asker](../debugging-question-asker/README.md) — Asks the right questions one at a time to help you find a bug yourself
- 🔀 [Concurrency Bug Hunter](../concurrency-bug-hunter/README.md) — Reviews code for race conditions, deadlocks and unsafe shared state

---

<div align="center">

[⬅️ Back to Coding skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
