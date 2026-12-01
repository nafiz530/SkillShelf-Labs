<div align="center">

# 🐳 Docker Compose Builder

**Builds a docker-compose file for a described multi-service app.**

![Category](https://img.shields.io/badge/Category-DevOps%20%26%20Cloud-0369a1?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Intermediate-orange?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/docker-compose-builder/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/docker-compose-builder/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/devops-and-cloud/docker-compose-builder/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Describe your app's services and get a working docker-compose.yml with ports, environment variables, volumes, healthchecks and startup order. It explains each part and the commands to run the stack. Useful for local development environments with a web app, database and cache, and for learning Docker Compose.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/docker-compose-builder/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** List your services, the database you use and any ports or settings you need. |

---

## 🧪 Example

**📨 Input**

```text
Node app on port 3000, PostgreSQL 16 with persistent data, and Redis for caching. App is built from the current folder.
```

**📬 Output**

```text
Services: web (built from this folder) talks to db (PostgreSQL 16) and cache (Redis 7) over the default network.
Compose File:
services:
  web:
    build: .
    ports: ["3000:3000"]
    environment:
      DATABASE_URL: postgres://app:${DB_PASSWORD}@db:5432/app
      REDIS_URL: redis://cache:6379
    depends_on:
      db:
        condition: service_healthy
  db:
    image: postgres:16
    environment:
      POSTGRES_USER: app
      POSTGRES_PASSWORD: ${DB_PASSWORD}
      POSTGRES_DB: app
    volumes: ["dbdata:/var/lib/postgresql/data"]
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U app"]
      interval: 5s
      retries: 10
  cache:
    image: redis:7
volumes:
  dbdata:
Run It: put DB_PASSWORD=choose-a-password in a .env file, then docker compose up -d and docker compose ps.
Notes: dbdata keeps the database between restarts. Do not commit .env.
```

---

## 💡 Tips

- Say which versions of the database you need.
- Mention if data must survive restarts.
- Keep passwords in an .env file.

---

## ⚠️ Limitations

- It cannot test the file on your machine.
- Production hardening and orchestration are out of scope.
- Custom Dockerfiles are not written unless requested.

---

## 🔗 Related skills

- 🚨 [Uptime Alert Message Writer](../uptime-alert-message-writer/README.md) — Writes clear incident and status messages for outages and recoveries
- 🌐 [Nginx Config Explainer](../nginx-config-explainer/README.md) — Explains an Nginx config block by block and flags mistakes
- 💾 [Backup and Restore Planner](../backup-and-restore-planner/README.md) — Designs a backup schedule and a tested restore checklist

---

<div align="center">

[⬅️ Back to DevOps & Cloud skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
