# Explain an Error

> Turns a confusing error message into a plain explanation and a step-by-step fix.

**Category:** Coding
**Level:** Beginner
**Designed for:** Claude, ChatGPT, Gemini and other AI assistants (tested on: add yours)

## What it does

Paste an error and get four things: what happened, why, how to fix it, and how to confirm the fix. Clear enough for newcomers, quick enough for experienced developers.

## How to use

1. Copy the contents of [`SKILL.md`](SKILL.md) (or upload this folder as a skill in Claude).
2. Paste it at the start of a new chat.
3. Paste your error, plus the code that caused it if you have it.

## Example

> Illustrative example. When you contribute or improve this skill, replace it with a real, tested output.

**Input**

```
Traceback (most recent call last):
  File "app.py", line 3, in <module>
    print(user_name)
NameError: name 'user_name' is not defined
```

**Output (shape of a good answer)**

- **What happened:** Python reached line 3 and found a name, `user_name`, that it has never seen.
- **Why it happened:** The variable was never created before being used, or it was spelled differently when created.
- **How to fix it:** Create it before line 3, for example `user_name = "Sam"`. Check for typos and capital letters.
- **How to check it worked:** Run `python app.py` again. The error should be gone.

## Tips

- Include the code around the error, not only the message.
- Mention your language and tool versions if you know them.

## Limitations

- It cannot see your files. Paste the relevant code.
- Always read a fix before running it, especially commands.
