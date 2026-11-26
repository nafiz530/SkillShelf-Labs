# 📖 Wiki content for SkillShelf Labs

The GitHub **wiki** is a separate part of the repository (its own git storage), so its content lives here as ready-to-copy files, not on the wiki itself. This folder keeps the wiki's source in the repo, reviewable in pull requests.

| File | Wiki page |
|------|-----------|
| [Home.md](Home.md) | The wiki's front page |
| [FAQ.md](FAQ.md) | Frequently asked questions |
| [Glossary.md](Glossary.md) | Terms used in the repo, in plain words |
| [Prompt-Patterns.md](Prompt-Patterns.md) | The prompt patterns every skill uses, explained |

## Publish these pages to the wiki (two ways)

**Copy-paste (2 minutes):** open the repo on GitHub → **Wiki** → **Create the first page**, then paste each file's contents into a new page with the same name.

**Git (stays in sync):** the wiki is a git repo you can clone and push to:

```bash
git clone https://github.com/nafiz530/SkillShelf-Labs.wiki.git
cp wiki/*.md SkillShelf-Labs.wiki/
cd SkillShelf-Labs.wiki
git add .
git commit -m "Import wiki content from wiki/ folder"
git push
```

> After that, edits can happen on the wiki directly — copy important changes back into this folder in a pull request so nothing is lost if the wiki is ever rebuilt.
