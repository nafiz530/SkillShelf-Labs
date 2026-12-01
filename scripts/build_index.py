#!/usr/bin/env python3
"""Rebuild the skill tables, catalog.json, and the gallery site data.

Reads each skills/<category>/<skill>/README.md (title, tagline, level) and the
SKILL.md front matter (description), then writes:
  - the skill tables in the root README and every category README
  - catalog.json: the machine-readable list of all skills
  - docs/index.html and docs/about.html: the skill and shelf counts in the
    page text, plus the gallery's embedded catalog (between CATALOG
    markers), so the site and the tables are generated from the same data

    python scripts/build_index.py           rewrite everything
    python scripts/build_index.py --check   exit 1 if anything is out of date

Standard library only.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
RAW = "https://raw.githubusercontent.com/nafiz530/SkillShelf-Labs/refs/heads/main/"
REPO = "https://github.com/nafiz530/SkillShelf-Labs"
CATALOG_PATH = ROOT / "catalog.json"
SITE_PATH = ROOT / "docs" / "index.html"
ABOUT_SITE_PATH = ROOT / "docs" / "about.html"

CATEGORIES = {
    "coding": ("💻", "Coding", "blue"),
    "writing": ("✍️", "Writing", "green"),
    "learning": ("🎓", "Learning", "yellow"),
    "productivity": ("⚡", "Productivity", "orange"),
    "video-and-media": ("🎬", "Video & Media", "purple"),
    "business": ("💼", "Business", "teal"),
    "data-and-analytics": ("🗄️", "Data & Analytics", "0e7490"),
    "career": ("🎯", "Career & Job Hunt", "b45309"),
    "marketing-and-seo": ("📈", "Marketing & SEO", "d946ef"),
    "teaching": ("🏫", "Teaching & Education", "7c3aed"),
    "developer-extras": ("🧰", "Developer Extras", "3f3f46"),
    "creative-and-story": ("🎨", "Creative & Story", "e11d48"),
    "money-and-admin": ("💰", "Money & Admin", "ca8a04"),
    "health-and-lifestyle": ("🧘", "Health & Lifestyle", "059669"),
    "documents": ("📑", "Documents & Legal-Lite", "9a3412"),
    "localization": ("🌍", "Localization", "0ea5e9"),
    "devops-and-cloud": ("☁️", "DevOps & Cloud", "0369a1"),
    "security-and-privacy": ("🔐", "Security & Privacy", "b91c1c"),
    "ai-and-prompting": ("🤖", "AI & Prompting", "4f46e5"),
    "design-and-ux": ("🖌️", "Design & UX", "db2777"),
    "product-and-project": ("🧭", "Product & Project", "0f766e"),
    "support-and-sales": ("🤝", "Support & Sales", "ea580c"),
}

CATEGORY_BLURBS = {
    "coding": "Explain errors, review code, write tests, refactor, document, work with Git",
    "writing": "Summaries, emails, rewriting, proofreading, headlines, blogs, speeches, style guides",
    "learning": "Study plans, simple explanations, quizzes, spaced repetition, exam prep, roadmaps",
    "productivity": "Meeting notes, task planning, decisions, weekly reviews, OKRs, time audits",
    "video-and-media": "Video scripts, AI prompts, titles, storyboards, shot lists, podcast notes",
    "business": "Product descriptions, research briefs, customer replies, SWOT, pricing, go-to-market",
    "data-and-analytics": "SQL walkthroughs, formulas, cleaning, charts, KPIs, A/B tests, pipelines",
    "career": "Resume bullets, cover letters, interviews, outreach, negotiation, career changes",
    "marketing-and-seo": "Meta tags, landing pages, social calendars, A/B tests, content briefs, email sequences",
    "teaching": "Lesson plans, rubrics, feedback, syllabi, differentiation, curriculum maps",
    "developer-extras": "API docs, changelogs, bug repros, log analysis, upgrades, release notes",
    "creative-and-story": "Story premises, character voices, worldbuilding, plot structure, novel outlines",
    "money-and-admin": "Budgets, invoices, quotes, savings goals, debt plans, cash-flow forecasts",
    "health-and-lifestyle": "Meal prep, workouts, habits, sleep, stretching, event and trip planning",
    "documents": "Plain-language terms, red-flag scans, policies, SOPs, letters, handbooks",
    "localization": "Translation passes, glossaries, README localization",
    "devops-and-cloud": "Cron, Dockerfiles, CI workflows, runbooks, postmortems, Terraform and Kubernetes reviews",
    "security-and-privacy": "Password hygiene, phishing checks, secure code, secrets, threat models, access reviews",
    "ai-and-prompting": "Better prompts, system prompts, few-shot examples, prompt tests, agent and RAG design",
    "design-and-ux": "Palettes, fonts, UX copy, accessibility checks, wireframes, design systems, audits",
    "product-and-project": "User stories, PRDs, retros, risk registers, roadmaps, status updates, release checks",
    "support-and-sales": "Support macros, ticket triage, sales sequences, objections, churn, help centers, proposals",
}
LEVEL_COLORS = {"Beginner": "brightgreen", "Intermediate": "orange", "Advanced": "red"}
LEVEL_DOTS = {"Beginner": "🟢", "Intermediate": "🟠", "Advanced": "🔴"}


def front_matter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    data = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            v = v.strip()
            if v.startswith('"') and v.endswith('"'):
                try:
                    v = json.loads(v)
                except ValueError:
                    pass
            data[k.strip()] = v
    return data


def load_skills():
    found = []
    for readme in sorted(SKILLS.glob("*/*/README.md")):
        folder = readme.parent
        if not (folder / "SKILL.md").exists():
            continue
        text = readme.read_text(encoding="utf-8")
        h1 = re.search(r"^# (\S+) (.+)$", text, re.M)
        tag = re.search(r"^\*\*(.+)\*\*$", text, re.M)
        lvl = re.search(r"Level-(Beginner|Intermediate|Advanced)-", text)
        if not (h1 and tag and lvl):
            sys.exit(f"{readme.relative_to(ROOT)}: cannot read title, tagline or level badge")
        fm = front_matter((folder / "SKILL.md").read_text(encoding="utf-8")) or {}
        found.append({
            "category": folder.parent.name,
            "slug": folder.name,
            "emoji": h1.group(1),
            "title": h1.group(2).strip(),
            "tagline": tag.group(1).rstrip("."),
            "level": lvl.group(1),
            "description": fm.get("description", ""),
            "raw": RAW + f"skills/{folder.parent.name}/{folder.name}/SKILL.md",
        })
    return found


def badge_level(level):
    return f"![{level}](https://img.shields.io/badge/{level}-{LEVEL_COLORS[level]})"


def category_table(items):
    if not items:
        return "| Skill | What it does | Level |\n|-------|--------------|:-----:|\n| _None yet_ | Be the first to add one | |"
    rows = ["| Skill | What it does | Level | Get it |", "|-------|--------------|:-----:|:------:|"]
    for s in items:
        rows.append(f"| {s['emoji']} **[{s['title']}]({s['slug']}/README.md)** | {s['tagline']} | {s['level']} | [📥 SKILL.md]({s['raw']}) |")
    return "\n".join(rows)


def categories_table(items):
    rows = ["| | Category | Skills | What's inside |", "|:-:|----------|:-----:|---------------|"]
    for key, (emoji, name, _c) in CATEGORIES.items():
        n = sum(1 for s in items if s["category"] == key)
        rows.append(f"| {emoji} | [{name}](skills/{key}/README.md) | {n} | {CATEGORY_BLURBS.get(key, '')} |")
    return "\n".join(rows)


def root_table(items):
    """Compact on purpose: the raw SKILL.md link lives on each skill page, in
    the gallery, and in catalog.json, so the root README stays short."""
    rows = ["| Skill | Category | Level |", "|-------|----------|:-----:|"]
    for s in items:
        cat = CATEGORIES.get(s["category"], ("", s["category"], ""))[1]
        rows.append(f"| {s['emoji']} [{s['title']}](skills/{s['category']}/{s['slug']}/README.md) | {cat} | {LEVEL_DOTS[s['level']]} {s['level']} |")
    return "\n".join(rows)


def build_catalog(items):
    return {
        "name": "SkillShelf Labs",
        "description": "A free, open-source library of ready-to-use AI skills for Claude, ChatGPT, and Gemini.",
        "repo": REPO,
        "homepage": "https://nafiz530.github.io/SkillShelf-Labs/",
        "count": len(items),
        "categories": [
            {"slug": key, "name": name, "emoji": emoji}
            for key, (emoji, name, _color) in CATEGORIES.items()
        ],
        "skills": [
            {
                "slug": s["slug"],
                "name": s["title"],
                "category": s["category"],
                "category_name": CATEGORIES.get(s["category"], ("", s["category"], ""))[1],
                "emoji": s["emoji"],
                "tagline": s["tagline"],
                "description": s["description"],
                "level": s["level"],
                "tags": sorted({s["category"], s["level"].lower(), *s["slug"].split("-")}),
                "raw": s["raw"],
                "page": f"{REPO}/blob/main/skills/{s['category']}/{s['slug']}/README.md",
            }
            for s in items
        ],
    }


def replace_block(text, name, body, path):
    start, end = f"<!-- {name}:START -->", f"<!-- {name}:END -->"
    if start not in text or end not in text:
        sys.exit(f"{path.relative_to(ROOT)}: missing {start} / {end} markers")
    head, rest = text.split(start, 1)
    _, tail = rest.split(end, 1)
    return f"{head}{start}\n{body}\n{end}{tail}"


def main():
    check = "--check" in sys.argv
    items = load_skills()
    outputs = {}

    root = ROOT / "README.md"
    text = replace_block(root.read_text(encoding="utf-8"), "SKILLS", root_table(items), root)
    text = replace_block(text, "CATEGORIES", categories_table(items), root)
    text = re.sub(r"Skill%20library-\d+-", f"Skill%20library-{len(items)}-", text)
    outputs[root] = text

    for key, (_, _, color) in CATEGORIES.items():
        page = SKILLS / key / "README.md"
        if not page.exists():
            continue
        mine = [s for s in items if s["category"] == key]
        status = "Growing-brightgreen" if mine else "Open%20for%20contributions-lightgrey"
        badges = (f"![Skills](https://img.shields.io/badge/Skills-{len(mine)}-{color}?style=for-the-badge) "
                  f"![Status](https://img.shields.io/badge/Status-{status}?style=for-the-badge)")
        text = page.read_text(encoding="utf-8")
        text = replace_block(text, "BADGES", badges, page)
        text = replace_block(text, "SKILLS", category_table(mine), page)
        outputs[page] = text

    outputs[CATALOG_PATH] = json.dumps(build_catalog(items), ensure_ascii=False, indent=2) + "\n"

    if SITE_PATH.exists():
        site_text = SITE_PATH.read_text(encoding="utf-8")
        site_block = (
            '<script type="application/json" id="catalog-data">\n'
            + json.dumps(build_catalog(items), ensure_ascii=False, indent=2)
            + "\n</script>"
        )
        outputs[SITE_PATH] = replace_block(site_text, "CATALOG", site_block, SITE_PATH)
    else:
        print("note: docs/index.html not found; the gallery site was not updated.")

    if ABOUT_SITE_PATH.exists():
        shelves = len({s["category"] for s in items})
        about = ABOUT_SITE_PATH.read_text(encoding="utf-8")
        about = re.sub(r"<b>\d+</b> skills curated", f"<b>{len(items)}</b> skills curated", about)
        about = re.sub(r"<b>\d+</b> shelves stocked", f"<b>{shelves}</b> shelves stocked", about)
        outputs[ABOUT_SITE_PATH] = about
    if SITE_PATH in outputs:
        outputs[SITE_PATH] = re.sub(r"copy \d+ ready-to-use", f"copy {len(items)} ready-to-use", outputs[SITE_PATH])

    stale = [p for p, t in outputs.items() if not p.exists() or p.read_text(encoding="utf-8") != t]
    if check:
        if stale:
            print("Out of date (run: python scripts/build_index.py):")
            for p in stale:
                print("  -", p.relative_to(ROOT))
            sys.exit(1)
        print(f"Index is up to date ({len(items)} skills; tables, catalog.json and gallery site checked).")
        return
    for p in stale:
        p.write_text(outputs[p], encoding="utf-8")
        print("updated", p.relative_to(ROOT))
    print(f"Done: {len(items)} skills indexed, {len(stale)} file(s) changed.")


if __name__ == "__main__":
    main()
