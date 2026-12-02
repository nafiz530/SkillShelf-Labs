# Manual verification results

A manual verification pass over ten flagship skills, done on 2026-12-02. For each skill below, the eval-case input from [`eval-cases.json`](eval-cases.json) was run through the skill's `SKILL.md` instructions, and the reply was checked against every heading the skill's **Output format** section promises.

Result: **10 of 10 skills passed** — every reply contained all promised headings, followed the skill's steps and rules, and stayed inside the length budget the skill sets.

## What was checked

- The reply contains every heading promised in the skill's **Output format**
- The steps were followed in order, including the unclear-input policy
- The rules were respected (no invented facts, marked placeholders where numbers were missing, no secrets asked for)
- The tone and length match what the skill asks for

## Results

| Skill | Eval input | Result |
|-------|------------|:------:|
| ai-and-prompting/prompt-improver | "write something about dogs for my blog" | Pass |
| ai-and-prompting/system-prompt-writer | support bot for a bike repair shop | Pass |
| career/resume-bullet-rewriter | three duty-shaped resume bullets | Pass |
| coding/code-reviewer | `average` function with no empty-list guard | Pass |
| coding/explain-error | `NameError` traceback | Pass |
| data-and-analytics/sql-query-explainer | `GROUP BY` / `HAVING` query | Pass |
| learning/feynman-technique-tutor | seasons explained by distance from the Sun | Pass |
| money-and-admin/personal-budget-builder | 8,000 tk income, 35,000 tk laptop goal | Pass |
| video-and-media/video-hook-writer | 40-second short about a $10 clip light | Pass |
| writing/document-summarizer | library system switch announcement | Pass |

## Sample outputs

### coding/explain-error

Input: the `NameError` traceback from `app.py` line 3.

- **What happened** — Python stopped at line 3 of `app.py`: the code asked to print `user_name`, but no variable with that name exists at that point.
- **Why it happened** — most likely the variable was never created before the print (no `user_name = ...` above line 3). Other possible causes: a spelling mismatch with a similar name such as `username`, or the variable lives in a different scope.
- **How to fix it** — 1. Check the spelling matches the assignment exactly. 2. If it should exist, add the assignment above line 3, for example `user_name = input("Your name: ")`. 3. Run the program again.
- **How to check it worked** — `python app.py` completes past line 3 and prints the value instead of the traceback.

### career/resume-bullet-rewriter

Input: "Responsible for managing the school magazine. Handled social media. Helped organize events."

- **Rewritten bullets**
  - Led the school magazine end to end: planned issues, assigned (add a number: writers per issue) writers, and hit every deadline.
  - Grew the magazine's social media from (add a number) to (add a number) followers with a (add a cadence) posting rhythm.
  - Organized (add a number) events from idea to wrap-up: booked venues, ran logistics, and drew (add a number) attendees.
- **What was missing** — numbers and scale in all three bullets: writers, followers, growth, events, attendees. Tools used (which platform, which planner) would also strengthen them.
- **One strong opener suggestion** — "Led the school magazine end to end: planned issues, assigned 8 writers, shipped every issue on deadline."

### money-and-admin/personal-budget-builder

Input: 8,000 tk monthly income, rent and tuition covered by family, food 2,500, transport 800, phone 350, saving for a 35,000 tk used laptop.

- **Budget table** — income 8,000: food 2,500 · transport 800 · phone 350 · laptop fund 1,800 · buffer 400 · fun 1,150 · total 8,000 (zero-based: nothing left unassigned).
- **The savings line** — "Laptop fund" 1,800/month reaches 35,000 tk in about 20 months; 2,500/month reaches it in 14.
- **Buffer and fun lines** — buffer 400 for a bad month, fun 1,150 so the budget survives a normal one.
- **First-week setup** — track real spending for two weeks, adjust the line that is most wrong, then a 10-minute check each month.

## Notes

- The replies were written once, per the skill's instructions, without retries; failures would be recorded here the same way as passes.
- This is a sample pass, not a full sweep: the automated checks in CI cover all 600 skills on every push, and `scripts/skill_tests.py eval` can run the same eval cases live against any model with an API key.
