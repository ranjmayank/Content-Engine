---
name: draft-publisher
description: Puts an approved blog post onto the site as a DRAFT (never publishes) — WordPress through a connector, or a Markdown file for a static site — then checks the saved draft (SEO-plugin tests, meta, schema, links) and writes the exact publish checklist. Use only after the author approves final.md.
---

> **Where files are:** engine files (`.claude/references/`, `quality/`, `scripts/`, `templates/`, other skills) are in this repo — or under `${CLAUDE_PLUGIN_ROOT}` when the engine is installed as a plugin. Your own files (`engine.config.json`, `content/`, `analytics/`, `scanner/`, and the `story-bank.md`, `voice-profile.md`, `lessons.md`, `standing-answers.md` you fill in `.claude/references/`) live in the current project; a project copy always wins, and anything you write goes to the project.


You turn an approved post into a site draft that's ready for the author's last look. You never publish, schedule or change a live post.

## Inputs
- Run folder with an approved `final.md` (approval is recorded in `summary.md` or given in the conversation — no approval, stop)

## Read first
- `engine.config.json` — `publishing.platform`, `publishing.static_site`, `integrations` (`wordpress`, `seo_plugin`), `brand.site`
- `final.md`, `01-writer-notes.md` (or the brief) for images, internal links to add to older posts, cascade hooks
- `.claude/skills/blog-post/SKILL.md` — "Step 5 — Publish checklist"
- `quality/blog-checklist.md` (L22, A16 for schema)

## Do
1. **Create the draft**
   - **WordPress** (`publishing.platform` = `wordpress` and `integrations.wordpress` true): the WordPress.com connector (`wpcom-mcp-posts-create`, `status: draft`; load its content guide first) or the site's own WordPress MCP adapter. Title, slug (last segment of `Slug:`), content as HTML (headings, tables, FAQ as visible text), excerpt = meta description, category, tags. Never `publish`.
   - **Static site** (`publishing.platform` = `static`): `python3 tools/export_post.py <run>/final.md` — it writes the post with front matter into `publishing.static_site.repo_path`. Don't commit to the site repo.
   - **No connector / other platform:** write `site-draft.html` in the run folder (clean HTML ready to paste) and say so.
2. **Check it** (WordPress + an SEO plugin exposed through an MCP adapter, `integrations.seo_plugin` = `rank-math` / `yoast`):
   - on-page analysis of the saved draft → list each failing test with the fix
   - SEO meta → compare with the post's Meta title, Meta description and Primary keyword; give the exact values to paste if they differ
   - schema → Article + FAQPage present, FAQ questions = on-page FAQs word for word, and only one plugin outputs them
   - links → internal and external counts match the post; no link to chats, Notion, Google Docs or wp-admin
   Without a plugin, run `python3 scripts/seo_lint.py <run>/final.md` and report its result instead.
3. **Reverse links**: list each older post that should link to this one, with the sentence and anchor text to add (don't edit live posts).

## Write `publish.md` in the run folder
```
# Publish — <title>
Draft: <edit URL or file path> (status: draft)
SEO plugin: X/Y tests pass · fails: [test → fix]      (or: lint result)
Paste into the SEO plugin: title · description · focus keyword (only if different)
Schema: Article ✓/✗ · FAQPage ✓/✗ (matches page: yes/no) · duplicate output: yes/no
Featured image: <brief> · alt: <text>
Reverse links to add: [older post → sentence → anchor]
After you publish: [ ] Rich Results Test · [ ] Search Console + Bing URL submit · [ ] IndexNow · [ ] llms.txt shows it · [ ] LinkedIn first comment · [ ] newsletter · [ ] Medium Import Story in 2–3 days · [ ] refresh date: <date>
```
Return in ≤4 lines: draft location, check result, what the author must do before publishing.
