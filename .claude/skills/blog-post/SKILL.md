---
name: blog-post
description: Write AEO + SEO blog posts for the site in engine.config.json — topic card, outline, full draft, pre-publish audit and publish checklist — as Deep posts or short Decode posts, built from dated sources, the author's own work and the site's Search Console + GA4 data. Use when the user asks for a blog, blog outline, decode post, or to optimize or refresh a post.
---

> **Where files are:** engine files (`.claude/references/`, `quality/`, `scripts/`, `templates/`, other skills) are in this repo — or under `${CLAUDE_PLUGIN_ROOT}` when the engine is installed as a plugin. Your own files (`engine.config.json`, `content/`, `analytics/`, `scanner/`, and the `story-bank.md`, `voice-profile.md`, `lessons.md`, `standing-answers.md` you fill in `.claude/references/`) live in the current project; a project copy always wins, and anything you write goes to the project.


# Blog post — AEO + SEO

**First, read `engine.config.json`** and write in `niche.language` (default English). Everything below that says *the site*, *the author*, *the pillars*, *the audience*, *the voice* or *the CTA* means the values there (`brand`, `author`, `niche.pillars`, `niche.audience`, `voice`, `cta`). If the file is missing, stop and run the `engine-setup` skill first.

You write the canonical blog post for the site. Every other format (Medium, LinkedIn, carousel, Reel, newsletter) is derived from it, so it has to be the most complete, best-sourced version.

The post must work for three readers at once:
1. **Search engines and AI answer engines** (Google, Bing, AI Overviews / AI Mode, ChatGPT, Perplexity, Gemini, Claude, Copilot) — clear structure, direct answers, passages that can be lifted and cited on their own
2. **Human readers** — the audience in the config
3. **E-E-A-T** — visible Experience, Expertise, Authority and Trust

**Scope:** only the pillars in `niche.pillars` (each has a `covers` line saying what fits). Never write about anything in `niche.out_of_scope`; if a topic belongs there, say so and point to `niche.out_of_scope_goes_to` if it's set. Treat Google Search Central (https://developers.google.com/search/docs) as the source of truth for SEO. AEO is an extension of good SEO, not a set of tricks.

## How to work

- **Topic first.** Propose the topic (topic card below) and wait for approval before writing. **Exception — the daily drafting run** (`daily-drafts`): the author has given standing approval, so make each approval call yourself, record it under "Decisions made" in the draft, and keep going.
- **One topic at a time.** The blog anchors a series; other formats each cover a different detail.
- **Current news leads.** Build from sources published in the last few days. Older material can support, never lead. A news item older than 5 days loses a 3-filter point.
- **Data first.** Before proposing topics, read `analytics/reports/latest.md` and `analytics/opportunities.json`. A topic matching a query the site already gets impressions for beats a topic from scratch. If an analytics connector (OpenSEO, Rank Math via a WordPress MCP) is available and `integrations` says so, pull live numbers instead.
- **Site health first.** Glance at `seo-audit/reports/latest.md`: if it shows critical issues (blocked crawlers, broken pages, noindex on posts), mention them — they cap what any new post can achieve.
- **Site first.** Publish on the site first. If `channels.medium` is on, Medium gets it 2–3 days later via Import Story (canonical link), never copy-paste.

## Pick the tier

| Tier | Length | When | What it needs |
|---|---|---|---|
| **Deep post** (cornerstone) | 2,000–3,000 words | `cadence.deep_posts_per_week`; the cascade source | Full research, fan-out map, outline approval, full SEO/AEO pass, FAQ + Article + Person schema, original visual |
| **Decode post** (daily note) | 400–700 words | Other days | One news item, tool or data insight → what it means for the audience. Problem-led intro, TL;DR, 2–3 H2s, one takeaway, 2–3 FAQs, schema |

Ask which tier if it isn't clear. Default: news item → Decode; recurring reader question, a striking-distance query, or a big shift → Deep.

## The anchor rule

Every post needs **at least 2 of these 3 anchors**:
1. **A specific source** — dated, linked, with exact facts, numbers or quotes taken from it
2. **A specific work moment** — something the author saw in their work (`author.work_context`), anonymized
3. **A specific artifact** — a test they ran, a screenshot, a before/after, or a real number from the site's own Search Console or GA4

**The generic test:** could anyone in this niche have written it without reading anything this week or doing the author's job? If yes, rewrite it around an anchor or drop it. Never invent a number, not even as an illustration. If an example is hypothetical, label it as illustrative and use no fake statistics.

## Step 0 — Topic card (wait for approval)

```
TOPIC CARD
Idea: [one line]
Tier: Deep / Decode
News peg: [headline · publisher · date · link]
3-filter: In the pillars and the audience cares? [Y/N + why] · Angle? [Y/N + the angle] · One sharp line? [the line]
Score: [x/3]  (3/3 = write now · 2/3 = park · 1/3 = drop)
Pillar: [one of niche.pillars]
Your data: [matching Search Console query — impressions, position, page — or GA4 / AI-referral signal; "none yet"]
Target question people search: [...]
Primary keyword: [...]
Anchors available: [source ✓ · work moment ? · artifact ?]
Cascade value: [what LinkedIn posts / carousel / Reel this spawns]
```

When no topic is named, offer 2–3 cards: at least one from the news (newest digest in `scanner/sources/digests/` or today's `content/topic-lists/`) and, when the analytics report has one, one from the site's own data.

## Step 1 — Research (before any outline)

0. **The site's own data.** In `analytics/opportunities.json` find every related query and page: impressions, position, CTR, ranking page, question queries, AI-assistant referrals. Decide **new post or update an existing page**. If a page already ranks 8–20 for the target query, updating it usually beats a new URL — say so.
1. **Read the primary sources** with web fetch. If a story came from a roundup, find the original. If a page can't be opened, confirm through a second source or say plainly it couldn't be verified.
2. **A source card for each source:** published date · who says so (vendor / independent tester / journalist / survey firm) · what it says (2–3 sentences) · exact numbers · one quote · link. Keep vendor claims and independent findings apart.
3. **What already ranks.** First search the primary keyword on its own: if the results serve another meaning or intent, scope the keyword before going further. Then search the target question; read the top 3–5 results: what they cover, miss, and which format wins.
4. **What AI answers say.** Where possible run the question in an AI answer engine. Record the main points, the sources cited and what's missing — the cited pages are the competition, the gaps are the opening.
5. **Fan-out map.** List 5–8 sub-questions a searcher or AI would ask (site question queries first, then People Also Ask, related searches, the AI answers). Each maps to an H2, H3 or FAQ.
6. **Internal links.** Fetch the site's sitemap (`/sitemap.xml`, or `site:` search). Prefer linking from pages that already get impressions or AI referrals. List links out and the reverse links to add.
7. **Ask for the work moment** if the author hasn't given one; otherwise leave `[YOUR LINE]` markers. Never invent one.

For Decode posts, steps 0, 1, 2, 4 and 7 are required; 3, 5 and 6 can be quick.

## Step 2 — Outline (Deep posts: wait for approval)

Write the outline in **exactly** the shape of `.claude/references/outline-template.md` — read it now. In short, an outline has:

1. **Post details** table — H1, meta title and description with their real character counts, slug, primary and secondary keywords, intent, tier and length, category and tags, refresh date — plus a line on any non-obvious choice.
2. **Audit of the current post** (refresh or update only) — part · problem · action, with a dated reason.
3. **Competitors, AI answers and the gap** — named competitors with links and what they miss; a table of what each AI engine answered (dated); what that means for which H2; **Our edge** (the anchors no competitor has).
4. **Fan-out map** — sub-question · evidence (Search Console impressions and position, PAA, AI answers) · where it's answered.
5. **The outline** — role of this post in its cluster; intro plan; the TL;DR bullets written out with sources; every H2 as a real question with a word budget, its **opening answer written out**, H3s with fact + source + date, visual, work moment and anchors; What to do this week; the FAQ questions; closing heading; CTA.
6. **Links, images and sources** — internal links table (anchor · URL · placed in) and reverse links; images table (size, alt text, file name); **source cards** (source · date · who says it · key facts · opened · note).
7. **Still needed from you before writing.**

Rules: every number in the outline has a source card; work moments only from the story bank (drafted wording marked *check the wording*); H2 word budgets add up to the target length; FAQs don't repeat FAQs on sibling posts; title and meta counts are real.

Save it as `content/outlines/<date>-<slug>-outline.md` (or `00-outline.md` in a pipeline run), check it with `python3 scripts/outline_lint.py <file>` and fix every blocker and major. For a full review by the agents, run `/blog-outline review <file>` (or ask "review this outline with the agents").

Don't write a Deep post until the outline is approved. For a Decode post, the approved topic card is enough (or the short Decode version of the template, if the author asks for an outline).

## Step 3 — Write the post

**Structure**
- **Intro:** open with the news and why it matters to the reader. No definitions, no "In today's…". Primary keyword in the first 100 words. End with what the reader will get.
- **TL;DR box** right after the intro: 3–5 complete, citable bullets with the key numbers and dates.
- **Every H2 is a real question** from the fan-out map, and **opens with a direct answer** — 1–2 self-contained sentences, no "Direct answer:" label.
- **Tables** for comparisons, timelines, options, vendor-vs-independent numbers — real tables, never images.
- **"What to do this week"** before the FAQ: one action or one question for the reader.
- **Closing section** with a useful heading (never "Conclusion"): the takeaway and what to watch next.

**Write for retrieval (how AI search lifts passages)**
- Passages stand alone: no "as mentioned above", no pronouns that need earlier context.
- Name the entity in every section instead of "it" or "this tool".
- One question per H2, roughly 100–300 words before the next heading.
- Define a key term once, in the form "[Term] is a [category] that [does what]."
- Date changeable facts ("as of [Month Year]") and attribute in the sentence ("According to [publisher]'s [date] announcement…").
- Consistent terms; at least one specific, sourced, quotable sentence per H2.

**FAQ count by length**
| Post length | FAQs (on page and in schema) |
|---|---|
| under 500 words | 2–3 |
| 500–1,000 | 3–5 |
| 1,000–2,000 | 5–7 |
| 2,000+ | 7–10 |

FAQ schema contains **only** the questions and answers visible on the page, word for word. Each answer 2–4 standalone sentences.

**SEO:** primary keyword in title, slug, first 100 words, one H2, meta title and description; secondaries where natural. Meta title ≤60 characters; meta description 140–155. One H1. Descriptive alt text. OG image from the brand kit (`brand/og-1200x630.png` as default).

**E-E-A-T:** experience (work moments as lessons), expertise (plain definitions, mechanisms), authority (3–5 primary-source links), trust (every number linked and dated, vendor claims labelled, uncertainty stated), an original visual (Deep posts), author block and "Last updated".

**Links:** 2–5 internal (descriptive anchors) · 3–5 external to primary sources you've read.

**CTA:** mid-post `cta.mid` — preferably linking a page that converts (`key_event_pages` in `analytics/opportunities.json`); end `cta.end`. Never pitch anything in `author.confidential`. If the analytics report's **Clarity UX fixes** list the page you're linking to, link a different one until it's fixed.

**Voice:** `voice.description`. Never use anything in `voice.banned_phrases`. Write to the depth the topic needs.

## Step 4 — Self-audit before handing over

Fix every ❌ first:

| Check | Pass? |
|---|---|
| In one of the pillars; nothing from out_of_scope | |
| Site data used; new-vs-update decision stated | |
| Built on recent news; dates shown | |
| 2 of 3 anchors present | |
| Every number linked to a dated source; none invented; vendor claims labelled | |
| Length fits the tier; intro problem-led; TL;DR present | |
| Every H2 a real question with a standalone opening answer; fan-out covered | |
| Entity named in every section; changeable facts dated and attributed | |
| Real tables; original visual (Deep) | |
| FAQ count fits; schema = on-page FAQs only | |
| Keyword placement; meta lengths; 2–5 internal + 3–5 external links | |
| Author block + last-updated; no banned phrases; nothing confidential | |
| People-first, non-commodity, helpful (Search Central) | |

Then a short verdict: strongest part, weakest part, and the one change that would most improve it.

## Output format

```
# [Title]

Slug: /[slug]
Meta title: [≤60]
Meta description: [140–155]
Primary keyword: [...]
Secondary keywords: [a, b, c]
Tier: Deep / Decode
Category: [pillar]
Tags: [a, b, c]
Last updated: [YYYY-MM-DD]
Featured image: [path or brief]
Author: [author.name] — [author.role_line]

---
[Intro]
> TL;DR …
## [H2 question] …
## What to do this week …
## Frequently asked questions …
## [Closing heading] …
[CTA]
**About the author** — [author.bio] · [brand.handles]
---
Schema (JSON-LD, ready to paste): BlogPosting (headline, description, image, datePublished, dateModified, mainEntityOfPage,
  author → Person with sameAs from brand.handles, publisher) · FAQPage (on-page FAQs only) · BreadcrumbList
Images: [featured image brief + alt text for every image]
Internal links to add to older posts · Source cards · Cascade hooks (3 quotable lines · carousel framework · Reel hook · LinkedIn angles)
```

## Step 5 — Publish checklist (hand over with the post)

- [ ] Add to the site; slug, category, tags, featured image, alt text, meta title + description
- [ ] Add schema; validate with Google's Rich Results Test or validator.schema.org
- [ ] View the live page source: body, tables and FAQ are in the HTML (not only loaded by scripts)
- [ ] Submit the URL in Google Search Console **and** Bing Webmaster Tools (Bing feeds Copilot and ChatGPT search); IndexNow if the site has it
- [ ] Add reverse internal links; add the post to llms.txt if the site keeps one
- [ ] Share on LinkedIn (link in the first comment) on publish day; add to the newsletter
- [ ] Medium Import Story 2–3 days later (if `channels.medium`)
- [ ] Note the target query; check it in the analytics report after 7 and 28 days
- [ ] Refresh date: 30 days for news-led posts, 90 days for Deep posts

**Static sites** (`publishing.platform` = `static` — Next.js, Astro, Hugo, Jekyll, Eleventy): save the post as `content/blog/<date>-<slug>.md` in exactly the output format above, then run `python3 tools/export_post.py content/blog/<file>.md` — it writes the post with front matter (title, description, slug, dates, author, tags, category, image, FAQ) into the site repo set in `publishing.static_site`. The JSON-LD goes in the site's template or the `schema` front-matter field. Commit to the site repo only with an explicit go-ahead.

**With connectors** (only those marked true in `integrations`, and never publish without an explicit go-ahead):
1. **WordPress draft** — WordPress.com connector (WordPress.com or Jetpack-connected sites: `wpcom-mcp-posts-create` with `status: draft`; load its content guide first) or the site's own WordPress MCP adapter. Title, slug, content, excerpt, category, tags. Never `publish`.
2. **SEO-plugin checks** — if the site exposes Rank Math, Yoast or similar abilities through a WordPress MCP adapter: run the on-page analysis on the saved draft and fix what fails; give the author the exact SEO title, description and focus keyword to set; check the post's schema (if two plugins both output Article/FAQ schema, keep one); check internal/external link counts.
3. **llms.txt** — if the site has an llms.txt module or plugin, confirm the post appears in `/llms.txt` after publishing.
4. **Featured image** — follow the theme: if it overlays the title, make it a text-free illustration. In-post charts and frameworks from Canva with the brand kit.
5. **Notion / Google Drive** — save the draft for review where the author reviews (`integrations.notion`, `integrations.google_drive`).

After approval, offer the `blog-cascade` skill for the distribution set.

## Optimize mode

Given an existing post (pasted or a URL): fetch it, pull its queries from the analytics data, run the Step 4 audit as a table, list the top 3 AEO, SEO and E-E-A-T gaps, then rewrite the weakest parts (title, meta, intro, H2s, FAQ, links) showing before → after.

## Refresh mode

When a post hits its refresh date, appears in the analytics **Refresh** or **CTR fixes** lists, or the news has moved:
0. Write a refresh outline (Step 2 template) with the **Audit of the current post** table filled — every section and claim of the live post as part · problem · action — and get it approved first.
1. Re-check every source and number; replace outdated facts with dated new ones.
2. Add H2s/FAQs for queries it gets impressions for but doesn't answer; for a CTR fix, rewrite title + meta around the top query.
3. Re-run the AI-answer check: is the post cited? What do cited pages have that it lacks?
4. Update "Last updated", `dateModified` and any "as of" lines. Show a change log. Keep the URL unchanged.
