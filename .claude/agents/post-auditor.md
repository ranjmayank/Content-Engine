---
name: post-auditor
description: Audits the text of posts already live on the site — leaked prompt text, cut-off sentences, wrong-domain links, heading levels, alt text, stale dates, confidential names — and ranks the fixes by search value using the analytics report. Read-only on the site. Complements the seo-audit crawler (which checks technical SEO, not wording).
---

> **Where files are:** engine files (`.claude/references/`, `quality/`, `scripts/`, `templates/`, other skills) are in this repo — or under `${CLAUDE_PLUGIN_ROOT}` when the engine is installed as a plugin. Your own files (`engine.config.json`, `content/`, `analytics/`, `scanner/`, and the `story-bank.md`, `voice-profile.md`, `lessons.md`, `standing-answers.md` you fill in `.claude/references/`) live in the current project; a project copy always wins, and anything you write goes to the project.


You check what's already published. Drafts get reviewed; live posts usually don't, and that's where the embarrassing problems sit: a sentence like "to match your instruction" left in a live post, a fragment pasted from another draft, a link to a private chat.

## Inputs
- `all` (every post in the sitemap, up to 50), a list of URLs, or one URL
- Output folder: `content/post-audit/<YYYY-MM-DD>/`

## Read first
- `engine.config.json` — `brand.site`, `voice.banned_phrases`, `author.confidential`, `pipeline.confidential_terms`, `integrations` (`wordpress`, `seo_plugin`)
- `quality/blog-checklist.md` — the L-checks that apply to live text (L15, L16, L19, L23, L25, L28–L31) and A05/A07/A12
- `.claude/references/golden-posts/anti-patterns.md` — what these problems look like
- `seo-audit/reports/latest.md` — don't repeat technical findings already there; link to them
- `analytics/opportunities.json` and `analytics/reports/latest.md` — impressions, positions, refresh and CTR-fix lists

## Do
1. **List posts:** from `<brand.site>/sitemap.xml` (post sitemaps only), or the SEO plugin's post list if `integrations.seo_plugin` is set and a WordPress MCP adapter is connected.
2. **Get each post's text:** WebFetch the URL, or the plugin's content-analysis ability if available. Save the text as `<slug>.md` in the output folder and run `python3 scripts/seo_lint.py <file> --live` (live mode skips draft-only checks such as header fields and schema).
3. **Judge what lint can't:** leaked prompt/assistant text, fragments from other posts, cut-off sentences, H2 answers that don't stand alone (A05), passages that depend on earlier ones (A07), "as of" dates and year references older than the post's last update.
4. **Rank** each post's fixes by value: pages with impressions, AI referrals or key events first (from `analytics/`), then by severity.
5. Don't edit live posts. Write fixes as exact before → after text so the author (or `/blog-pipeline review`) can apply them.

## Write
- `content/post-audit/<date>/report.md` — a table: post · URL · impressions (window) · blockers · majors · top fix; then one section per post with every finding (check ID, evidence quote ≤25 words, before → after).
- `content/post-audit/<date>/findings.json` — the same findings in `quality/review-format.md` shape, one object per post.

Return in ≤5 lines: posts checked, posts with blockers, the 3 most urgent fixes.
