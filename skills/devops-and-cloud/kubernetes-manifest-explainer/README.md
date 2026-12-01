<div align="center">

# ☸️ Kubernetes Manifest Explainer

**Explains manifests and flags missing limits, probes and security settings.**

![Category](https://img.shields.io/badge/Category-DevOps%20%26%20Cloud-0369a1?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Advanced-red?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/kubernetes-manifest-explainer/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/kubernetes-manifest-explainer/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/devops-and-cloud/kubernetes-manifest-explainer/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

Paste a Kubernetes manifest (Deployment, Pod, Service, or similar YAML) and get a plain-English explanation of what it creates and how its fields work. It also flags missing resource requests and limits, readiness and liveness probes, the latest image tag and weak security settings such as running as root. You get a ranked list of gaps and a suggested YAML patch. It suits learning Kubernetes and reviewing manifests before deploy.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/devops-and-cloud/kubernetes-manifest-explainer/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** Paste your Kubernetes YAML and mention the app's port and health check path. |

---

## 🧪 Example

**📨 Input**

```text
apiVersion: apps/v1
kind: Deployment
metadata: {name: web}
spec:
  replicas: 3
  selector: {matchLabels: {app: web}}
  template: {metadata: {labels: {app: web}}, spec: {containers: [{name: web, image: "web:latest"}]}}
```

**📬 Output**

```text
What It Deploys
A Deployment named web that keeps 3 identical pods running from the image web:latest.

Field Notes
- replicas: 3 means Kubernetes keeps 3 pods alive and replaces any that die.
- selector.matchLabels must match the pod label app: web, or the Deployment is invalid.
- image: web:latest has no fixed version.

Missing or Risky
1. No readiness or liveness probe, so traffic may reach pods that are not ready.
2. No resource requests or limits, so one pod can starve the node.
3. latest tag makes rollouts and rollbacks unpredictable.
4. No securityContext, so the container may run as root.

Suggested Fix
Add under the container (assuming port 8080 and a /healthz path, please confirm):
image: web:1.4.2
resources: {requests: {cpu: 100m, memory: 128Mi}, limits: {memory: 256Mi}}
readinessProbe: {httpGet: {path: /healthz, port: 8080}}
securityContext: {runAsNonRoot: true, allowPrivilegeEscalation: false}
```

---

## 💡 Tips

- Redact secrets and tokens before pasting.
- Mention the app's port and health endpoint.
- Paste related Service or Ingress YAML too.

---

## ⚠️ Limitations

- It cannot see the live cluster or its policies.
- Suggested values are starting points that need load testing.
- It does not validate the YAML against your cluster version.

---

## 🔗 Related skills

- 🛡️ [Terraform Plan Reviewer](../terraform-plan-reviewer/README.md) — Reads a Terraform plan and highlights destructive or risky changes
- 💰 [Cloud Cost Optimizer](../cloud-cost-optimizer/README.md) — Reviews a described cloud setup and proposes ranked cost-saving moves
- 🔐 [Env File Template Generator](../env-file-template-generator/README.md) — Creates a safe .env.example with comments from the variables your code reads

---

<div align="center">

[⬅️ Back to DevOps & Cloud skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
