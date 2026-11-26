<div align="center">

# 🖼️ Image Prompt Builder

**Builds detailed image prompts with subject, style, light, and camera, tuned to your model.**

![Category](https://img.shields.io/badge/Category-Video%20%26%20Media-purple?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Intermediate-orange?style=for-the-badge)
![Works with](https://img.shields.io/badge/Works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-181717?style=for-the-badge)

[⬇️ Get the Skill](#-get-this-skill) · [🚀 How to use](#-how-to-use) · [🧪 Example](#-example) · [💡 Tips](#-tips) · [🔗 Related skills](#-related-skills)

</div>

---

## 📥 Get this skill

> [!IMPORTANT]
> **Download the `SKILL.md` file and add it in the chat, _or_ copy this link and paste it in the chat:**

```text
https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/video-and-media/image-prompt-builder/SKILL.md
```

<div align="center">

[![Open raw SKILL.md](https://img.shields.io/badge/%F0%9F%93%A5%20Open%20raw%20SKILL.md-2ea44f?style=for-the-badge)](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/video-and-media/image-prompt-builder/SKILL.md) &nbsp; [![View on GitHub](https://img.shields.io/badge/%F0%9F%91%80%20View%20on%20GitHub-0969da?style=for-the-badge)](https://github.com/nafiz530/SkillShelf-Labs/blob/main/skills/video-and-media/image-prompt-builder/SKILL.md)

</div>

> 💡 **Tip:** To download, open the raw link, then right-click and choose *Save as…* (or press `Ctrl/Cmd + S`). In Claude you can also upload the whole folder as a skill.

---

## ✨ What it does

The gap between "a quiet bookstore" and an image you would actually use is about eight deliberate decisions, and this skill makes them with you. The Image Prompt Builder skill fixes the subject with specific detail ("cozy narrow bookstore interior, dust motes in the air"), sets scene and time of day, chooses a style direction by describing its qualities (medium, technique, palette — flat vector, cinematic photo, gouache) rather than lazily naming a living artist, adds lighting direction and color mood, and picks camera language where the model understands it (wide-angle, shallow depth of field, low angle). Then it assembles the prompt in the syntax your model actually speaks: Midjourney gets `--ar` parameters and weights, Stable Diffusion and SDXL get a separate negative prompt, DALL·E and similar get plain descriptive sentences. You get the main prompt, two variations, the negative prompt where supported, and the three dials to turn next.

---

## 🚀 How to use

| Step | What to do |
|:----:|------------|
| **1** | **Get the skill:** download [`SKILL.md`](https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/video-and-media/image-prompt-builder/SKILL.md) and attach it in the chat, or copy the link above and paste it in the chat. |
| **2** | **Start the chat:** send it as your first message so the AI loads the instructions. |
| **3** | **Send your input:** your idea, plus the model, aspect ratio, mood, and where the image will be used. |

---

## 🧪 Example

**📨 Input**

```text
Idea: a quiet bookstore for a website hero image
Model: any (suggest syntax for a few)
Aspect: wide (16:9)
Mood: warm, unhurried
```

**📬 Output**

```text
Assumptions: model-agnostic prompt + Midjourney/SD
variants; 16:9; warm mood.

Main prompt:
cozy narrow bookstore interior, golden late-afternoon
light through tall windows, dust motes in the air, warm
wood shelves overflowing with paperbacks, a single
reading lamp, soft warm color palette, wide-angle shot,
shallow depth of field, photorealistic, cinematic

Midjourney version: [main prompt] --ar 16:9 --style raw
Negative prompt (SD/SDXL/Flux):
text, watermark, signature, extra fingers, deformed
hands, blurry, oversaturated, neon lighting

Variations:
1. night version: rain on the windows, cool-blue outside
   vs amber inside
2. illustration version: warm gouache illustration, soft
   paper texture, no text

Tweak list: subject detail (one more prop), light (hour of
day), style (medium).
```

*(Example output from a real run.)*

---

## 💡 Tips

- Name the model: parameter syntax differs more than models admit.
- Say where the image will be used (hero, thumbnail, poster); composition follows the job.
- Change one dial at a time when iterating; three changes at once teach nothing.

---

## ⚠️ Limitations

- Prompts steer, they do not guarantee: models still surprise, and text inside images stays unreliable.
- Style-matching a specific living artist is refused on purpose; the qualities get described instead.

---

## 🔗 Related skills

- 🎥 [AI Video Prompt Builder](../ai-video-prompt-builder/README.md) — the moving-picture sibling
- 🏷️ [Video Title & Description Writer](../video-title-writer/README.md) — packaging the media you make
- 🖼️ [Image Prompt Builder workflow](../../../workflows/script-to-video-prompt.md) — from a script scene to its visuals

---

<div align="center">

[⬅️ Back to Video & Media skills](../README.md) · [🏠 All categories](../../../README.md#-categories) · [🤝 Contribute](../../../CONTRIBUTING.md)

<sub>Part of <a href="https://github.com/nafiz530/SkillShelf-Labs">SkillShelf Labs</a> · MIT License</sub>

</div>
