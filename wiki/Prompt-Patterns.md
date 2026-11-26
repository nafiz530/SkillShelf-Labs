# 🧩 Prompt Patterns

Every skill in this library is a small stack of proven patterns. Learn them once and you can read (and write) any `SKILL.md` — and most good prompts anywhere.

## 1. Role

Give the AI a job title with one job.

> "You are a senior engineer doing a careful, kind code review."

Why: narrows tone, vocabulary, and priorities in one line. Bad version: "You are a helpful assistant" — that narrows nothing.

## 2. Input contract

Say exactly what arrives, and what you do when it does not.

> "The user will paste an error message… They may also paste the code that caused it."

Why: the AI stops inventing its own input. The companion pattern is the "If the input is unclear" section: **one question, or named defaults — never silent guessing**.

## 3. Ordered steps

Number the thinking, not the formatting.

> "1. Find the line that names the real problem. 2. Explain it in plain language. 3. Say the most likely cause…"

Why: steps in the right order beat a paragraph of hopes; they also let the AI show its work.

## 4. Output format

Dictate the shape of the answer.

> "Use these headings: What happened / Why / How to fix / How to check it worked."

Why: consistency is the point of a skill. Deciding the format once means every run of the skill looks the same.

## 5. Guardrail rules

Each rule prevents a failure you have actually seen.

> "Do not invent facts. Keep numbers exactly as written."

Why: models repeat the mistakes they are told to avoid; without rules, the failure modes choose themselves. See the [Gotchas](https://github.com/nafiz530/SkillShelf-Labs/blob/main/gotchas/README.md) page for the list behind this repo's rules.

## 6. Example (show, don't describe)

One input and the shape of a great answer.

> "**Input:** `NameError: user_name is not defined` · **Output:** diagnosis, cause, fix, check."

Why: an example is the most compact instruction that exists — it fixes a dozen ambiguities a paragraph cannot.

## 7. Self-check

Ask the AI to test its own answer.

> "End with how to check that it worked."

Why: a verification step catches wrong output at the source. (In review-style skills this becomes the verdict; in research skills, the confidence level.)

## 8. Chain-of-skills (workflow)

One skill's output becomes the next skill's input, each skill staying in its lane.

> Summarizer → Email Writer: the summary is handed to the writer as notes.

Why: two specialists chained beat one generalist improvising. Documented combos live in [workflows](https://github.com/nafiz530/SkillShelf-Labs/tree/main/workflows).

## Anti-patterns (what we reject)

| Anti-pattern | Why it fails |
|---------------|--------------|
| "Be helpful and thorough" | No job, no shape, no guardrails |
| Ten jobs in one skill | Each skill must do **one** job — see [CONTRIBUTING](https://github.com/nafiz530/SkillShelf-Labs/blob/main/CONTRIBUTING.md) |
| No failure path | The AI fills silence with guesses |
| Rules as vibes ("be concise-ish") | Unenforceable, untestable |
| No example | The contract is unwritten, so it is unmet |
