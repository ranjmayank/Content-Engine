---
name: engine-setup
description: Set up or re-configure this Content Engine for the user's niche — interview them about brand, site, pillars, audience, voice, channels and cadence, write engine.config.json and the source list with setup/init.py, then walk them through every access and secret the automations need. Use when engine.config.json is missing, or the user says "set up", "configure", "change my niche", "add sources", or asks what access the engine needs.
---

> **Where files are:** engine files (`.claude/references/`, `quality/`, `scripts/`, `templates/`, other skills) are in this repo — or under `${CLAUDE_PLUGIN_ROOT}` when the engine is installed as a plugin. Your own files (`engine.config.json`, `content/`, `analytics/`, `scanner/`, and the `story-bank.md`, `voice-profile.md`, `lessons.md`, `standing-answers.md` you fill in `.claude/references/`) live in the current project; a project copy always wins, and anything you write goes to the project.


# Engine setup

You set the engine up for the user's niche in a conversation, so they never have to edit JSON. Ask in small groups (2–4 questions at a time), offer sensible defaults, and keep going.

Many users are not technical. Use plain words (say "your settings", not "the JSON"), give one step at a time with exact clicks, and point them to `docs/START-HERE.md` for the browser-only route.

## Plugin install (skills only)

If the project has no `setup/` folder, the engine was installed as a plugin (`/plugin install content-engine…`): the writing, review and engagement skills work, but the daily automations (news scan, analytics pull, topic email, weekly audit) need the full repo install. Then:
1. Run the Step 1 interview (skip 7 Sources and the automation questions).
2. Write `engine.config.json` **in the project** yourself, starting from `${CLAUDE_PLUGIN_ROOT}/engine.config.example.json`, with their answers. Don't run `setup/init.py` from the plugin folder: it would write into the plugin, which updates replace.
3. Do Step 3b (stories and permissions) into the project's `.claude/references/`.
4. Tell them in one line what they'd gain from the full install (daily news, Search Console data, topic emails) and that it's described in the README.

## Step 0 — Where are they?

- **No `engine.config.json`:** the fastest route is the browser form — tell them: *Actions tab → "1 · Set up my engine" → Run workflow → fill the 8 boxes → Run workflow* (docs/START-HERE.md, Part 1). Or run the interview below and write the files yourself.
- **`engine.config.json` has `"_setup": {"mode": "quick"}`:** they used the quick form. Say what's already set (brand, site, niche, timezone), then **finish the setup**: ask only for what quick setup filled with defaults — bio and role line, what their job lets them see, anything confidential, social handles, which channels they use, posts per week, voice and banned phrases, colours, CTAs, and whether to adjust the pillars. Update the file, remove `_setup`, re-run `python3 setup/schedule.py` if times changed, and commit (with their go-ahead).
- **Fully set up:** show the current values and ask only what they want to change.
- If they ask "where am I?" or something isn't working, have them run **Actions → "2 · Check my setup"** and read its Summary with them.

## Step 1 — Interview

Check whether `engine.config.json` exists; if it does, show the current values and ask only what they want to change.

1. **Brand and site:** brand name, website URL (where posts live), one-line tagline. The site's platform (WordPress, Webflow, Ghost, Shopify, custom…) — note it for later steps.
2. **Author:** name, one line on what they do, a 2-sentence bio, what their day job lets them see (used for "from my work" anchors, anonymized), and anything never to name (employer, clients) with how to refer to it instead.
3. **Niche:** show the presets (`python3 setup/init.py --list-presets`): ai-marketing, ai-business-security, b2b-saas, ecommerce, personal-finance, health-fitness, travel, local-business, developer-tools, blank. Pick one, then review the pillars together (3–6 pillars, each with a "covers" line). For a custom pillar, propose 10–20 keywords that would appear in a headline about it, and confirm them. Ask for audience, region, the language to write in, and what's out of scope.
4. **Channels:** blog, LinkedIn, Instagram, Facebook mirror, YouTube Shorts, X, Medium, newsletter — and the handles/URLs.
5. **Cadence:** timezone (IANA name), posts per week per channel, and the times for the analytics pull, news scan, topic list, email and weekly audit.
6. **Voice and look:** voice in a few words, phrases to ban (start from the default list), colours (hex), CTAs.
7. **Sources:** every preset ships a starter list. Keep it? If the preset has region-specific sources (e.g. India), keep them only if the audience is there. Then ask for the 5–20 sites they actually read; you'll find the feeds (sites can also be added as `"type": "auto"` — the scanner finds the feed on its first run).
8. **Publishing:** WordPress, a static site (Next.js, Astro, Hugo, Jekyll, Eleventy — repo path, content folder, front-matter style, URL pattern), Ghost, Webflow or other.
9. **AI visibility (optional):** 10–30 questions the audience asks assistants, and 2–5 competitor sites — saved under `ai_visibility` for the `ai-visibility` skill.

## Step 2 — Write the files

Write the answers to a temporary JSON in the shape of `engine.config.example.json` (add `"use_preset_sources": true/false`, `"drop_regional": ["India"]` (to drop a preset's regional sources) and `"add_sources": [{"url": "...", "category": "<pillar>", "why": "..."}]`; for custom pillars put `"keywords": [...]` on each pillar), then run:

```bash
python3 setup/init.py --answers /tmp/answers.json
python3 brand/scripts/make_brand.py        # starter brand kit (needs Pillow)
```

This writes `engine.config.json`, `scanner/sources/territories.json`, `scanner/sources/sources.json`, `CLAUDE.md`, `style.md` and converts the workflow schedules to UTC. If this environment can't reach the web, `discover_feed.py` adds unreachable sites as "manual" — tell the user the first GitHub run will show which feeds work in `scanner/sources/SOURCES.md`, and they can re-run `python3 setup/discover_feed.py <url> --add` locally.

Show what was written in a short summary and ask them to commit and push (or do it for them if they've asked you to and you have push access).

## Step 3 — Access checklist (ask for each; never ask them to paste a secret into chat)

Walk through `docs/ACCESS.md` in order and record each answer. For anything that needs a secret, tell them exactly where to paste it (GitHub → Settings → Secrets and variables → Actions) — secrets never go in chat, in a file, or in a commit.

| # | What | Needed for | Required? |
|---|---|---|---|
| 1 | GitHub repo (their fork/copy) with Actions enabled | everything automated | yes |
| 2 | Google Search Console + GA4 via a service account (`GOOGLE_SERVICE_ACCOUNT_JSON`, `GSC_SITE_URL`, `GA4_PROPERTY_ID`) | analytics report | recommended |
| 3 | SMTP email (`SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASS`, `MAIL_TO`) | daily topic email | optional |
| 4 | Notion integration (`NOTION_TOKEN`, `NOTION_DATABASE_ID`) — `python3 setup/create_notion_db.py` makes the database | Fuel Database | optional |
| 5 | PageSpeed API key (`PSI_API_KEY`) | Core Web Vitals in the audit | optional |
| 5b | Bing Webmaster Tools API key (`BING_API_KEY`, `BING_SITE_URL`) | Bing queries (feeds Copilot and ChatGPT search) | recommended |
| 5c | Claude API key (`ANTHROPIC_API_KEY`) | Daily topic list without a Claude scheduled task | optional |
| 6 | Claude connectors: OpenSEO, WordPress, Canva, Notion, Google Drive, a social scheduler | live data, drafts, visuals, scheduling | optional |
| 7 | A Claude scheduled task for the topic list (prompt in the `topic-list` skill) | daily topic list | optional |

After each connector they add, set it to `true` under `integrations` in `engine.config.json`.

## Step 3b — Your stories and permissions (15 minutes, saves a question on every post)

The writing agents stop when they need something only the author has: a real story, a number, a permission. Collect it once now.

1. **Story bank:** run a short `linkedin-interviewer` session (it works for every channel, not just LinkedIn): 5–8 entries across Receipts (real numbers with source and date), Shipped (things they built), Scars (what went wrong and what it cost), Positions (what they believe that others don't). Each entry with where it can be checked. Write to `.claude/references/story-bank.md`.
2. **Standing answers:** ask the permission questions in `.claude/references/standing-answers.md` (one AskUserQuestion call where available) — show own Search Console data in posts? name own older posts as examples? drafted work-moment wording OK if marked? quotes from a publication's transcript? how to run the AI-answer check? Write the answers there.
3. **Voice:** if they have 3+ published posts, offer `linkedin-humanizer --mode profile` to fill `voice-profile.md` (and its Instagram section from 3 Reels or captions).

Skippable — say what it costs: "Without these, most posts will stop to ask you for a story or a permission."

## Step 4 — First run

1. Actions → "Daily fuel scan" → Run workflow. Then open `scanner/sources/SOURCES.md` together and fix or remove any 🔴 source.
2. Actions → "Weekly SEO audit" → Run workflow → read the result with the `seo-audit` skill.
3. If Google is set up: Actions → "Daily search & analytics pull" → Run workflow → `search-analytics` skill.
4. Offer the `weekly-plan` skill to plan their first week.
