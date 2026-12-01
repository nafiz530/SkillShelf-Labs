<div align="center">

# 🌐 Nginx Config Explainer

**Explains an Nginx config block by block and flags mistakes.**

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
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/nginx-config-explainer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/nginx-config-explainer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/devops-and-cloud/nginx-config-explainer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste an Nginx config and get a block-by-block explanation in plain language, a walkthrough of how a request flows, and a list of mistakes and risks. It helps with server blocks, location matching, reverse proxy settings, static files and redirects. Use it to understand inherited configs or review yours before deploying.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/nginx-config-explainer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste the Nginx config and say what the site should do. |

---

## 🧪 Example

**📨 Input**

```text
server {
  listen 80;
  server_name example.test;
  location / { proxy_pass http://127.0.0.1:3000; }
  location /static { root /var/www/app; autoindex on; }
}
```

**📬 Output**

```text
Block Guide: server listens on port 80 for example.test. location / sends requests to an app on 127.0.0.1:3000. location /static serves files from disk; root is added in front of the path, so /static/app.css reads /var/www/app/static/app.css.
Request Walkthrough: GET /static/app.css matches the longer /static prefix and is served from disk. GET /login matches / and is proxied to the app.
Issues:
1) Medium - autoindex on lists folder contents to anyone.
2) Medium - the Host header is not forwarded, so the app sees 127.0.0.1:3000 as the host.
3) Low - only HTTP, with no redirect to HTTPS.
Suggested Fixes: remove autoindex on; add proxy_set_header Host $host; inside location /; add a second server block on port 443 with a certificate and redirect port 80 with return 301 https://$host$request_uri;
```

---

## 💡 Tips

- Remove private keys and passwords first.
- Paste any error from nginx -t or the logs.
- Include included files if they matter.

---

## ⚠️ Limitations

- It cannot run nginx to test the config.
- Included files and modules it cannot see may change behavior.
- It is not a full security audit.

---

## 🔗 Related skills

- 🐳 [Docker Compose Builder](../docker-compose-builder/README.md) — Builds a docker-compose file for a described multi-service app
- 🪵 [Log Retention Planner](../log-retention-planner/README.md) — Plans what logs to keep, for how long, and what they cost
- 🚀 [Zero-Downtime Deploy Planner](../zero-downtime-deploy-planner/README.md) — Plans blue-green or rolling releases with checks and rollback triggers

---

<div align="center">

[⬅️ Back to DevOps & Cloud skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
