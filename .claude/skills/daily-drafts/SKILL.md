---
name: daily-drafts
description: The daily drafting run — pick ONE topic from today's topic list and write the day's drafts with the engine's skills (blog or decode post, LinkedIn post or carousel, Medium article, Reel script), review each with content-feedback, fix and re-score, save them to Notion (if connected) and the repo, then push the day's manifest, which emails the "drafts done" note. Nothing is published. Use when the daily scheduled drafting task runs, or the user asks to "draft today's content", "write today's drafts" or "run the daily drafts".
---

> **Where files are:** engine files (`.claude/references/`, `quality/`, `scripts/`, `templates/`, other skills) are in this repo — or under `${CLAUDE_PLUGIN_ROOT}` when the engine is installed as a plugin. Your own files (`engine.config.json`, `content/`, `analytics/`, `scanner/`, and the `story-bank.md`, `voice-profile.md`, `lessons.md`, `standing-answers.md` you fill in `.claude/references/`) live in the current project; a project copy always wins, and anything you write goes to the project.


# Daily drafts

**First, read `engine.config.json`** (write in `niche.language`): `brand`, `author` (incl. `author.confidential`), `niche`, `channels`, `cadence` (incl. `cadence.timezone`, `deep_days`), `integrations`, `drafts` (optional block below). Then `CLAUDE.md`, `content/drafts/README.md` (manifest format and file names) and today's `content/topic-lists/<today>.json`.

**Standing approval.** When this runs as the scheduled task, the author has approved auto-picking the topic and drafting through each skill's approval gates. Wherever a skill says "wait for approval" (topic card, outline, reel angle or script), make the best call yourself, write it down in the draft's **Decisions made** section, and keep going. The author reviews the drafts afterwards (in Notion or the repo). When a person runs this skill live, ask them to confirm the topic first and then carry on the same way.

**Never publish anything anywhere** — no WordPress or CMS saves beyond drafts the author asked for, no Medium, no LinkedIn, no scheduler, no Canva designs, no video render, no email send. The only git push is the one in step 7.

Optional config:
```json
"drafts": {
  "formats": ["blog", "linkedin", "medium", "reel"],   // which drafts to write (default: every channel switched on)
  "notion_data_source": "collection://…",              // Notion "Daily Content Drafts" database (setup/create_notion_db.py --drafts)
  "skip_days": 14                                      // don't repeat a topic drafted in the last N days
},
"cadence": { "deep_days": ["Tue", "Fri"] }            // Deep-post days; every other day is a Decode day
```

## 1. Repo

In a scheduled run: attach the engine's GitHub repo with push access, clone it and `git pull`. If today's topic list isn't there, `git pull` again after 10 minutes, twice; if it's still missing use yesterday's list; if neither exists, stop and report it plainly.

## 2. Pick ONE topic

The author works one topic at a time, covered across formats.
- Skip topic IDs drafted in the last `drafts.skip_days` (default 14) days: check `content/drafts/*.json` and, if Notion is on, the drafts database.
- **Deep days** (`cadence.deep_days`, default Tue and Fri; or as many days as `cadence.deep_posts_per_week`): the highest-priority topic whose `format` includes "Deep". Other days: the highest-priority topic whose format includes "Decode" or "LinkedIn".
- Prefer "Top pick", then "Strong", then "Good"; prefer a topic with a `data` field (it matches the site's own Search Console queries).
- Stay inside `niche.pillars`; never `niche.out_of_scope`.

## 3. Verify the facts first

Open each ref with web fetch (web search first if needed). Use only numbers the sources state, with source name and date. If a source can't be read, flag it in the draft as "open the article before publishing" — never invent details. Site numbers come from `analytics/` with their date window.

## 4. Write the drafts

Load and follow each skill with the Skill tool. Each format covers a **different detail** of the topic — never the same point twice. Write only the formats in `drafts.formats` (default: those whose channel is on).

| Draft | Skill | Deep day | Decode day | File |
|---|---|---|---|---|
| Blog | `blog-post` | topic card + outline in the `.claude/references/outline-template.md` shape (checked with `scripts/outline_lint.py`) + full 2,000–3,000-word draft + FAQ + schema + pre-publish audit + featured-image brief | topic card + 400–700-word decode post with TL;DR and one takeaway | `content/blog/` (Deep) or `content/decode/` |
| LinkedIn | `linkedin-posts` (read `.claude/references/linkedin-bundle.md`, `voice-profile.md`, `story-bank.md` first), then `linkedin-humanizer --mode audit` and apply its fixes | carousel (full slide copy) + caption | one post (carousel or text per `linkedin.default_format`) | `content/linkedin/` |
| Medium | `medium-article` — a distinct read, several external sources, linking to the site post's planned slug; publishes 2–3 days after the site post | ✓ | ✓ | `content/medium/` |
| Reel | `reel`, **script stage only**: chosen angle, Hook → Lock-in → Body → Rehook → CTA with beats labelled, word count and length, the "Comment KEYWORD" CTA with the DM to send, plus the caption. No voice, storyboard or video | ✓ | ✓ | `content/instagram/` |

Only real stories from `story-bank.md` — never quote it beyond what the post needs. Respect `author.confidential` everywhere.

## 5. Review and revise

Run `content-feedback` on **each** draft. Fix everything it lists as Must fix, then re-score. Keep the before → after score (out of 10) and a 3–5 line list of what changed.

**With the multi-agent pipeline** (`pipeline.use_in_daily_drafts` is true): instead of the single review above, put the blog draft through `.claude/skills/blog-pipeline/SKILL.md` in **daily** mode (independent lint, SEO/AEO, voice and fact reviewers, an editor, max 2 rounds), then the LinkedIn, Medium and Reel drafts through **cascade** mode against the blog's verified facts. Use the run's `final.md` and `-v2` files as the drafts you save in step 6; take the scores from the voice review (before → after) and add the run's open check IDs and `needs_input` questions to `needs_attention`. Add the run folder path as the first `needs_attention` line, so the email links it. It costs more usage per day, so it's off by default.

## 6. Save for review

**Notion (if `integrations.notion`):** create one page per draft in the drafts database (`drafts.notion_data_source`) with: Draft (e.g. "Decode — <title>"), Date = today, Topic, Topic ID, Format (Deep post / Decode post / LinkedIn post / LinkedIn carousel / Medium article / Reel script), Pillar, Status "Needs review", Feedback score ("before → after"), Word count, Primary keyword (blog), Sources. Page body: the full ready-to-paste draft first, then **Decisions made**, **Feedback & fixes**, **Fact check** (each number → source, date; unread sources flagged). Also one **Run summary** page: topic and why, runner-up topics, links to the draft pages, anything that failed. Keep every page URL.

**Google Drive (if `integrations.google_drive` and no Notion):** the same, as docs in the drafts folder.

## 7. Commit and notify

- Save each final draft as `YYYY-MM-DD-<slug>-<format>.md` in the folder from step 4, starting with front matter: `status: draft`, `date`, `topic_id`, `format`, `notion: <page URL>` (if any), `feedback: "<before> → <after>"`. Body = the draft, then Decisions made and Fact check.
- Write `content/drafts/<today>.json` exactly as `content/drafts/README.md` describes. Check it with `python3 tools/send_drafts_email.py --dry-run`.
- One commit, message `Drafts <today>: <topic_id>` (**no `[skip ci]`** — the push must fire the email workflow), `git pull --rebase`, push to the default branch. If refused, retry once after pull --rebase; if it still fails, say so plainly.
- If drafting partly failed, still write the manifest with `status: "partial"` and list what's missing in `needs_attention`, so the email says so.

## 8. Finish

A short summary: the topic and why, each draft with its feedback score, the Notion run-summary link, whether the push (and so the email) went through, and anything that failed or needs the author's eye. Say plainly if any step failed rather than skipping it.

## Scheduling it

Create a Claude scheduled task at `cadence.times.drafts` (default 11:45 — after the topic list lands), with the Notion connector (if used) and push access to the repo, and this prompt:

```
Write today's content drafts for the content engine in GitHub repo <owner>/<repo>. Attach the repo with push access,
clone it, and follow .claude/skills/daily-drafts/SKILL.md exactly. You have my standing approval to auto-pick the
topic and make each skill's approval calls; record them under "Decisions made". Never publish anything; the only
push allowed is the drafts commit in step 7.
```

The run's push fires `.github/workflows/daily-drafts-email.yml`, which emails the "drafts done" note with the same SMTP settings as the topic email.
