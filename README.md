# Content Engine

**An open-source content operating system for one person or a small team: news in your niche + your own search data → ranked topics every morning → the day's drafts (blog, LinkedIn carousel, Medium, Reel) written and self-reviewed by Claude, emailed to you for approval → a weekly SEO & AI-search audit that tells you what to fix.**

It runs on free GitHub Actions and Claude skills. Pick a niche preset (or define your own pillars), answer a few questions, and every script and skill adapts to you — in your language, on WordPress or a static site.

**👀 See the output before you set anything up: [examples/](examples/)** — a real-format digest, SEO audit, analytics report and topic list.

![Daily topic list page](examples/screenshots/topic-list.png)

```
 Your sources (RSS / sitemaps) ──► News scanner ─────────────┐  daily, GitHub Actions
 Search Console + GA4 + Bing ───► Analytics report ──────────┤  daily, GitHub Actions
 + Microsoft Clarity
 Your website ──────────────────► SEO & AI-search audit ─────┤  weekly, GitHub Actions
                                                             ▼
                    Topic list (Claude task or Claude API workflow) ──► email to you
                                                             ▼
   Daily drafts (Claude task): blog/decode · LinkedIn carousel · Medium · Reel script
      each reviewed with content-feedback ──► Notion + repo ──► "drafts done" email
                                                             ▼
   Multi-agent review (optional): brief → writer → lint + SEO/AEO + voice + fact
      reviewers in parallel → editor → gate, max 2 rounds ──► final.md
                                                             ▼
   38 Claude skills + 10 agents: writing · review · LinkedIn · Instagram · planning · analytics
                                                             ▼
                     Your site first ──► LinkedIn · Instagram · Medium · newsletter
```

## What you get

| Feature | What it does | Needs |
|---|---|---|
| **News scanner** | Reads 50–80 sources (RSS or sitemap), opens each new article, pulls the summary, numbers and a quote, tags it by your pillars, ranks it, writes a daily digest | Nothing — works on day one |
| **Search analytics** | Pulls Google Search Console, GA4, Bing Webmaster Tools and Microsoft Clarity daily and finds striking-distance queries, CTR fixes, pages to refresh, content gaps, question queries, cannibalisation, AI-assistant referrals, Bing-only demand and **UX fixes** (rage clicks, dead clicks, quick exits, shallow scroll) | A free Google service account; free Bing and Clarity keys |
| **SEO & AI-search audit** | Weekly crawl, 60+ checks: broken links (internal and outbound), redirects, titles, metas, H1s, thin/duplicate content, canonicals, noindex, sitemap hygiene and freshness, orphan pages, hreflang, heavy and unsized images, link text, schema (incl. FAQ-vs-page), Open Graph, mixed content, HTTPS — **plus which AI crawlers (ChatGPT, Perplexity, Claude, Gemini) can read you**, llms.txt, optional JavaScript rendering and Core Web Vitals | Nothing (PageSpeed key, Playwright optional) |
| **Daily topic list** | 8–12 news topics + 2–4 "from your data" topics with facts, sources, angle and fan-out queries; rendered as markdown, an email (sent the moment it's ready, once a day) and a web page | A Claude scheduled task **or** a Claude API key; SMTP for email |
| **Daily drafts** | Picks one topic a day and writes the blog/decode post, LinkedIn carousel + caption, Medium article and Reel script with the skills; reviews each with `content-feedback`, fixes and re-scores; saves to Notion and the repo; emails you a "drafts done" note with scores and links. Never publishes | A Claude scheduled task; Notion optional; SMTP for the email |
| **Multi-agent pipeline** | `/blog-outline "<topic>"` writes an outline in a fixed template (post details, audit, competitors and AI answers, fan-out map with Search Console evidence, every H2 with its opening answer, links, images, source cards) and has it checked by an outline lint and the agents before you approve it. `/blog-pipeline new "<topic>"` — a research agent briefs, a writer drafts, then a lint script and three independent reviewers (SEO/AEO, voice, facts — every source opened) check it in parallel; an editor fixes only what failed; a gate stops after 2 rounds. Companions check the LinkedIn/Medium/Reel drafts against the blog's verified facts, put the approved post on your site as a draft, learn rules from your edits and audit live posts. Works in Claude Code (parallel subagents) and claude.ai (plain request). [Guide](docs/multi-agent-pipeline.md) | Claude; WordPress connector optional |
| **38 Claude skills** | **Writing:** blog posts (AEO + SEO), decode posts, LinkedIn posts & carousels in your proven style, X threads, Reels/Shorts (script → video with Remotion), Medium articles, the newsletter, the blog cascade · **Review:** brutally honest pre-publish feedback (Google Search Central, E-E-A-T, AEO, scorecard, rewrite, verdict) · **LinkedIn engagement:** comment drafter, reply handler, thread monitor, engager analytics, story-bank interviewer, humanizer/audit, hook extractor, profile optimizer, employee advocacy · **Instagram:** posts and carousels (caption linter), Reel scripts (26 hook formulas, hook scorer, beat timer), Stories, humanizer with a 5-check detector, comment drafter, reply handler, DMs, viral research (swipe file), analytics, profile optimizer (100-point rubric), repurpose · **Ops:** daily drafts, weekly planning, topic list, search analytics, SEO audit, AI-visibility tracking, setup interview | Claude (claude.ai or Claude Code) |
| **Publishing** | WordPress drafts through a connector, or Markdown + front matter for Next.js, Astro, Hugo, Jekyll and Eleventy (`tools/export_post.py`) | Optional |
| **Brand kit generator** | Avatar, wordmarks, OG image, LinkedIn/Facebook covers and a quote card from your colours | Pillow |
| **Integrations** | Email (any SMTP) · Notion (Fuel Database + Daily Content Drafts) · OpenSEO (backlinks, rankings, AI visibility) · WordPress drafts + Rank Math/Yoast checks · Canva · PostZen or another scheduler · beehiiv · Google Drive · Vercel · Medium — see [docs/integrations.md](docs/integrations.md) | Your own accounts |

**Niche presets:** AI in marketing & SEO · AI for business & AI security · B2B SaaS · E-commerce & DTC · Personal finance · Health & fitness · Travel · Local business · Developer tools · or start blank. The first two ship with 58–77 tested sources; the others ship 8–13 well-known starter sites whose feeds are found on the first run — add the sites you read the same way.

## Install

**Paste this into Claude** (Claude Code, or claude.ai with GitHub):

```
https://github.com/ranjmayank/content-engine

Install this for me and set it up for my site.
```

Claude asks whether you want the **skills only** (write and review right away) or the **full engine** (plus the daily news scan, your search data, morning topic emails and a weekly SEO audit), then does it — see [INSTALL.md](INSTALL.md).

**Or as a plugin** (skills, review agents and commands, in Claude Code):

```
/plugin install content-engine --marketplace ranjmayank/content-engine
```

Older Claude Code: `/plugin marketplace add ranjmayank/content-engine`, then `/plugin install content-engine@content-engine`. In a plugin install, commands are prefixed: `/content-engine:engine`, `/content-engine:blog-pipeline`…

**Or copy it into your project yourself:**

```bash
git clone --depth 1 https://github.com/ranjmayank/content-engine /tmp/content-engine
cp -r /tmp/content-engine/{.claude,quality,scripts,templates} .
cp /tmp/content-engine/engine.config.example.json .
```

Then type `/engine` (or say "set up the engine for my niche"). The skills read `engine.config.json` from your project; your stories, voice and lessons stay in your project's `.claude/references/`.

**Skills only vs full engine:** the plugin and the copy give you every skill, agent and command. The daily automations — news scanner, Search Console/GA4/Bing/Clarity pull, topic email, weekly SEO audit — run on GitHub Actions, so they need the full engine as your own repo (below).

## Get started — in your browser, no coding

**➡️ Follow [docs/START-HERE.md](docs/START-HERE.md)** — a click-by-click guide for non-technical users. The short version:

1. **Use this template** (green button, top right) → **Create a new repository** → choose **Private** → **Create**.
2. In your new repo: **Actions** tab → **1 · Set up my engine** → **Run workflow** → fill in 8 boxes (brand, website, your name, niche, country…) → **Run workflow**.
3. Wait ~10 minutes. Your first news digest and SEO audit appear in the repo on their own.
4. **Actions** → **2 · Check my setup** → **Run workflow** → the Summary tells you what's working and the one thing to do next.

That's Part 1 — it runs every day from then on. [Part 2](docs/START-HERE.md#part-2--connect-your-data-and-email-30-minutes) adds your Google/Bing data and a daily email (30 min), [Part 3](docs/START-HERE.md#part-3--write-with-claude-10-minutes) connects Claude for writing (10 min). Every key and permission is listed in [docs/ACCESS.md](docs/ACCESS.md).

**Prefer the terminal?** `python3 setup/quick.py` (6 questions) or `python3 setup/init.py` (every option) — see [docs/SETUP.md](docs/SETUP.md).

## Using it with Claude

**Just type `/engine` (or say what you want).** One front door: "write a post about X", "check this draft", "what should I post today?", "how is my site doing?" — it picks the right skill or agent pipeline. Bare `/engine` shows a menu. The list below is for when you want a specific skill.

Open the repo in **Claude Code**, or add it to a **claude.ai project** (or a Claude session with GitHub). Claude reads `CLAUDE.md` and the skills in `.claude/skills/`, which all read `engine.config.json`. Try:

- "Set up the engine for my niche" → `engine-setup`
- "Plan my week" → `weekly-plan`
- "What should I write today?" → `topic-list`, then `blog-post`
- "Turn this link into today's content" → `news-fast-lane`
- "Distribute this post" → `blog-cascade` · "Write the LinkedIn post" → `linkedin-posts` · "Make a reel" → `reel`
- "How is the site doing?" → `search-analytics` · "Audit my site" → `seo-audit` · "Are we cited in AI answers?" → `ai-visibility`
- "Review this draft" → `content-feedback` · "Write this week's newsletter" → `newsletter` · "Make it a thread" → `x-thread`
- "Write a post on X with the agents" → `/blog-pipeline new "X"` · "Review this draft with the agents" → `/blog-pipeline review <file>` · "Outline X with the agents" → `/blog-outline "X"` · "Review my outline" → `/blog-outline review <file>` · then `/cascade-review`, `/publish-draft`, `/blog-learn` — see [docs/multi-agent-pipeline.md](docs/multi-agent-pipeline.md)
- "Write today's drafts" → `daily-drafts` (or schedule it — see [docs/START-HERE.md](docs/START-HERE.md#d-daily-drafts-written-for-you-optional))
- Instagram: "Write the carousel" → `instagram-posts` · "Script a reel about X" → `instagram-reels` · "Today's stories" → `instagram-stories` · "Does this sound like AI?" → `instagram-humanizer` · "What's working in my niche?" → `instagram-viral-research` · "Score my profile" → `instagram-profile-optimizer` · comments, replies, DMs, analytics, repurpose — see `.claude/references/instagram-bundle.md`
- "Draft a comment on this post" → `linkedin-comment-drafter` · "Reply to these comments" → `linkedin-reply-handler` · "Interview me for my story bank" → `linkedin-interviewer` · "Audit this post for AI tells" → `linkedin-humanizer` · "Review my LinkedIn profile" → `linkedin-profile-optimizer`

In claude.ai you can also upload a skill folder under **Customize → Skills**, so it's available outside the repo.

## Repo map

| Path | What's in it |
|---|---|
| `engine.config.json` | **Your settings** (written by `setup/init.py`; see `engine.config.example.json`) |
| `setup/` | `quick.py` (6-question setup, also behind the **1 · Set up my engine** workflow), `init.py` (full setup), `check.py` (**2 · Check my setup**), `presets/` (niches), `discover_feed.py` (add sources), `schedule.py` (local times → cron), `create_notion_db.py` |
| `scanner/` | `fuel_scanner.py` + `sources/` (sources.json, territories.json, digests, SOURCES.md health report) |
| `analytics/` | `fetch.py` (Search Console, GA4, Bing, Clarity), `analyze.py` (report + opportunities.json), `reports/`, `clarity/history.csv` |
| `seo-audit/` | `audit.py` (crawler), `issues.py` (every check, why it matters, how to fix), `reports/` |
| `tools/` | Topic-list builder (Claude API), renderer, topic and drafts email senders (`mailer.py`); static-site export |
| `.claude/skills/` | The 38 Claude skills (11 of them Instagram, with 6 offline tools: hook scorer, beat timer, caption linter, humanizer, detector, swipe-file builder) |
| `.claude/agents/`, `.claude/commands/` | The 10 pipeline agents and their slash commands (`/blog-pipeline`, `/cascade-review`, `/publish-draft`, `/blog-learn`, `/post-audit`) |
| `quality/`, `scripts/seo_lint.py`, `scripts/outline_lint.py` | The pipeline's checklists (blog, outline, formats: every rule, owner, severity) and the mechanical draft and outline lints |
| `.claude/references/` | Shared LinkedIn rules, hook formulas, reach references, your `voice-profile.md` and `story-bank.md` templates, `lessons.md` (rules learned from your edits) and `golden-posts/` |
| `.github/workflows/` | Daily analytics, scan, topic list (Claude API), topic email, drafts email; weekly audit; tests |
| `docs/` | Setup, access, updating, customising, integrations, production kit, launch checklist, daily cadence, content system, troubleshooting |
| `examples/` | Sample outputs and screenshots (from a fictional demo site) |
| `tests/` | End-to-end smoke test with a fixture site (`bash tests/run.sh`) |
| `brand/`, `content/`, `templates/`, `tracker/` | Brand kit, drafts (blog, decode, LinkedIn, Medium, Instagram), topic lists and daily-drafts manifests, copy-paste prompts, weekly numbers |

## Principles baked into the skills

- **Topic first, then write.** Claude proposes; you approve.
- **The anchor rule.** Every piece needs 2 of 3: a dated source, a moment from your work, an artifact (a test or your own number). No invented statistics, ever.
- **Your data beats a blank page.** Queries you already get impressions for come before new ideas.
- **Site first.** Your website is the canonical home; everything else points back to it.
- **Nothing is published, scheduled or sent without your go-ahead.**

## Credits and licence

MIT — see [LICENSE](LICENSE). Built by **[Mayank Ranjan](https://ranjanmayank.in)** ([LinkedIn](https://www.linkedin.com/in/ranjanmayank-mr/)) from the engines he runs for his own sites.
The SEO audit's issue set and thresholds are adapted from **[OpenSEO](https://github.com/every-app/open-seo)** (MIT). The LinkedIn engagement skills, hook formulas and reach references are adapted from **[linkedin-skills](https://github.com/sergebulaev/linkedin-skills)** by Sergey Bulaev (MIT). The Instagram skills and their tools are adapted from **[instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill)** by Jake Schincariol (MIT). Fonts: Outfit and Geist Mono (SIL Open Font License). See [NOTICE.md](NOTICE.md).

**Updating your copy:** [docs/UPDATING.md](docs/UPDATING.md) · **What changed:** [CHANGELOG.md](CHANGELOG.md)

Contributions welcome — new niche presets and tested source lists especially. See [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md) and the [code of conduct](CODE_OF_CONDUCT.md).
