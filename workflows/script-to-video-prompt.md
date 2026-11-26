# 🎬 Script to Video Prompt

**Chain: Video Script Writer → AI Video Prompt Builder.** Turn one video idea into a generated clip set.

| | |
|:-|-:|
| **Skills** | [Video Script Writer](../skills/video-and-media/video-script-writer/README.md) → [AI Video Prompt Builder](../skills/video-and-media/ai-video-prompt-builder/README.md) |
| **Best at** | Going from a topic to a stack of ready-to-paste generation prompts |
| **Time** | ~5 minutes plus generation |

---

## What it is for

You have a video idea; the generator needs prompts. The first skill writes the scenes (hook, beats, on-screen visuals, call to action). The second turns each scene into a single, specific generation prompt — subject, action, camera, style, avoid-list — one clip at a time. Together they close the gap between "an idea about X" and files you can feed a video generator.

## Steps

1. **Load the Video Script Writer skill.**

   Paste its raw link or attach its `SKILL.md`:

   ```text
   https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/video-and-media/video-script-writer/SKILL.md
   ```

2. **Give the topic, length, and audience.** You get a script table: scenes, timing, voiceover, and what appears on screen.

3. **Load the AI Video Prompt Builder skill** in the same chat:

   ```text
   https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/skills/video-and-media/ai-video-prompt-builder/SKILL.md
   ```

4. **Feed it one scene row at a time** ("turn scene 2 into a prompt"), naming your generator if you have one. One scene = one prompt = one clip.

5. **Keep voice and visuals consistent:** reuse the same style keywords in every prompt of the same video (for example "warm amber light, film grain") so the clips look related.

6. **Generate, review, iterate:** keep the best take per scene; if a clip misses the beat, change one thing (subject detail, light, or style) and regenerate.

## Sample run

**Input (step 2):** "how to keep sneakers white, 45 seconds, general audience".

**Script (step 2 output, abridged):**

> | Scene | Time | Voiceover | On screen |
> | 1 | 0-6s | "White sneakers look great for a week. Then this happens." | close-up: fresh white sneaker, then a scuffed one |
> | 2 | 6-18s | "First: a weatherproofing spray before you ever wear them." | hands spraying a new sneaker on newspaper |

**Handoff (step 4):** "Turn scene 1 into a prompt."

**Output (step 4):**

> Slow push-in on a pristine white leather sneaker on a light studio table, crisp morning light from the left; at mid-shot the same sneaker now shows scuffs and grey stains, no people, clean background, shallow depth of field, photorealistic, cool neutral palette. Avoid: text, logos, hands, extra shoes, distortions.

## Tips

- Lock the style words in step 5 once; changing style between scenes is what makes clip sets look random.
- Write the voiceover lines into your edit first; generated clips then have exact durations to match.
- Need a thumbnail still? Run one scene through the [Image Prompt Builder](../skills/video-and-media/image-prompt-builder/README.md) instead of the video builder.

---

[⬅️ All workflows](README.md) · [🏠 SkillShelf Labs](../README.md)
