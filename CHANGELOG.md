# Changelog

Notable changes. Your settings (`engine.config.json`, `scanner/sources/`) are never touched by an update — see [docs/UPDATING.md](docs/UPDATING.md).

## 1.4.0 — 2026-12-08
- **Multi-agent blog pipeline** (ported from the engine behind ranjanmayank.in, made config-driven): 10 agents in `.claude/agents/` — `blog-brief`, `blog-writer`, `seo-aeo-auditor`, `voice-reviewer`, `fact-checker`, `blog-editor`, `format-reviewer`, `draft-publisher`, `feedback-learner`, `post-auditor`. Brief → writer → lint + three independent reviewers in parallel → editor → gate; max 2 rounds; statuses `pass` / `needs_input` / `needs_review`; every run's files in `content/pipeline-runs/`.
- **Easy to run:** one `blog-pipeline` skill holds the orchestration, so it works by plain request in claude.ai and by slash command in Claude Code: `/blog-pipeline new|review|daily`, `/cascade-review`, `/publish-draft`, `/blog-learn`, `/post-audit`. Guide and cheat sheet: `docs/multi-agent-pipeline.md`.
- **`scripts/seo_lint.py`:** 31 mechanical checks (meta lengths, keyword placement, TL;DR, FAQ count and schema match, links, placeholders, leaked prompt text, heading skips, cut-off sentences…), reading your domain, handles, banned phrases and confidential terms from `engine.config.json`; `--live` for published posts, `--json` / `--out` for the reviewers.
- **`quality/`:** the blog checklist (L/A/V/F checks with owners and severities, and the gate), format checklists for LinkedIn, Medium and Reels, and the JSON review format.
- **Learning loop:** `.claude/references/lessons.md` and `golden-posts/` (with `anti-patterns.md`); `/blog-learn` proposes rules from your edits and applies only the ones you approve.
- **Outlines in a fixed template, verified before writing:** `.claude/references/outline-template.md` (post details with real character counts · audit table for refreshes · competitors and a dated AI-answers table · fan-out map with Search Console evidence · role in the cluster · every H2 with word budget and its opening answer written out · TL;DR and FAQ written out · internal links with placement · images with alt text · source cards · still needed). `scripts/outline_lint.py` (O01–O20, reads .md or a .docx via pandoc) and `quality/outline-checklist.md`; the SEO/AEO, voice and fact reviewers and the editor have an outline mode; `/blog-outline "<topic>"` and `/blog-outline review <file>`. Deep runs review the outline before writing.
- **Instagram skill family** (adapted from instagram-agent-skill by Jake Schincariol, MIT), mirroring the LinkedIn skills and sharing the config, voice profile and story bank: `instagram-posts` (carousels + captions), `instagram-reels`, `instagram-stories`, `instagram-humanizer`, `instagram-comment-drafter`, `instagram-reply-handler`, `instagram-dm`, `instagram-viral-research`, `instagram-analytics`, `instagram-profile-optimizer`, `instagram-repurpose`. Six offline tools: hook scorer (26 formulas), beat timer, caption linter (125-character fold, 5-hashtag cap), humanizer + 5-check detector, swipe-file builder; 100-point profile rubric. Shared guide `.claude/references/instagram-bundle.md`, `instagram` config block, an Instagram section in `voice-profile.md`, and IG01–IG10 format checks in `/cascade-review`. `reel`, `blog-cascade`, `news-fast-lane`, `weekly-plan` and `linkedin-posts` now use the hook scorer and caption linter.
- New optional `pipeline` config block (`python3 setup/init.py --migrate` adds it); `daily-drafts` can use the pipeline with `pipeline.use_in_daily_drafts`.

## 1.3.0 — 2026-12-02
- **Daily drafts:** a new `daily-drafts` skill and scheduled-task prompt. Each day Claude picks one topic from the list (Deep post on `cadence.deep_days`, Decode otherwise; no repeats within 14 days), writes the blog/decode post, LinkedIn carousel + caption, Medium article and Reel script with the skills, reviews each with `content-feedback`, fixes and re-scores, saves to Notion and `content/`, and pushes `content/drafts/<date>.json`. Nothing is published.
- **"Drafts done" email:** `.github/workflows/daily-drafts-email.yml` + `tools/send_drafts_email.py` — topic, each draft's feedback score before → after, links to the files and Notion pages, what needs your eye. One a day; resend with *force*.
- **Topic email:** now sends the moment your Claude task pushes the list (the scheduled run is a backup), at most once a day (`content/topic-lists/.sent`), upgrading a top-picks fallback to the full list if it lands later; `MAIL_TO` can be a variable or a secret, with several addresses on separate lines; stray spaces in SMTP settings are ignored. Shared sender in `tools/mailer.py`; `--dry-run` and `--force` on both scripts. The topic-list skill no longer commits with `[skip ci]` (it would block the email).
- **Microsoft Clarity** in the daily analytics pull (`CLARITY_API_TOKEN`): report section 11 — UX fixes per page (rage/dead clicks, quick-backs, excessive scroll, JS errors, shallow scroll), pages by sessions, channel cross-check. History builds up in `analytics/clarity/history.csv`.
- **`content-feedback` rebuilt:** brutal-truth verdict, 7-dimension scorecard, "what you're assuming", "what the reader will think", Google Search Central alignment table, Must/Should/Optional fixes, a rewritten weakest section, fact check, one verdict — with rules per format (blogs, briefs, whitepapers, LinkedIn, carousels, Reels, Medium, newsletters, website copy) and multi-brand support (`brands`).
- **`linkedin-posts` rebuilt on proven data:** carousel-first, two-line hook (claim → twist) with a hook score, rehook from your before-state, comment-keyword CTA (configurable), 10–14-slide story/playbook carousels, goal-first hook formulas, humanizer pass, repurpose mode. New `linkedin` config block.
- **Nine LinkedIn engagement skills** (adapted from linkedin-skills, MIT): comment drafter, reply handler, thread monitor, engager analytics, interviewer (story bank), humanizer/audit, hook extractor, profile optimizer, employee advocacy — plus shared references (`.claude/references/`: hook formulas, reach heuristics, benchmarks, precedence, untrusted content) and blank `voice-profile.md` / `story-bank.md` templates. No scraping tools needed.
- **Medium:** what performs (usable assets, "How I" titles, publications, free vs member-only, cadence) and a `medium` config block.
- **Blog:** links converting pages (`key_event_pages`), Rank Math/Yoast draft checks and llms.txt check through a WordPress adapter, text-free featured images, standing-approval rule for the daily run.
- **Notion:** `setup/create_notion_db.py --drafts` creates the Daily Content Drafts database.
- **Setup and docs:** `cadence.times.drafts`, `cadence.deep_days`, `repo`, `drafts`, `linkedin`, `medium` config; Clarity and daily drafts in the setup check, START-HERE, SETUP, ACCESS, daily cadence; an "at a glance" table of every platform integration in `docs/integrations.md`.

## 1.2.0 — 2026-11-24
- **Setup in the browser, no installs:** Actions → **1 · Set up my engine** — an 8-box form (brand, website, name, niche, country/city, about, language, sites you read). It writes your settings, makes the brand kit, commits, and starts the first news scan and SEO audit.
- **Actions → 2 · Check my setup:** a ✅/⚠️/❌ checklist of what's working (it sees whether secrets are set, never their values), the one thing to do next, and when your jobs run in your timezone.
- **`setup/quick.py`:** the same 6-question setup in the terminal; accepts countries and cities for the timezone ("India", "London", "New York").
- **docs/START-HERE.md:** a click-by-click guide for non-technical users (Part 1 basics, Part 2 Google/Bing/email, Part 3 Claude), with what you should see after each step and what to do if it goes wrong.
- `engine-setup` skill finishes a quick setup conversationally (bio, handles, voice, channels…).
- No more manual "Read and write permissions" step: each workflow asks for what it needs.

## 1.1.1 — 2026-11-24
- **Audit, from the first live-site run:** no longer crawls share/nofollow/action links (`?share=`, `?replytocom=`…); redirect chains that leave the site aren't flagged; a page reached through a redirect is checked once (fixes false duplicate title/content); LinkedIn's 999 and other non-HTTP codes aren't reported as broken links; empty-link findings show which links; PageSpeed errors explain the missing key.

## 1.1.0 — 2026-11-24
- **Audit:** hreflang, broken outbound links (`--external`), heavy/unsized images, sitemap freshness and size, weak anchor text, FAQ schema that doesn't match the page, optional JavaScript rendering (`--render`).
- **Analytics:** Bing Webmaster Tools (queries and pages; Bing feeds Copilot and ChatGPT search).
- **Topic list without Claude scheduling:** optional GitHub Action using the Claude API (`ANTHROPIC_API_KEY`).
- **New skills:** `content-feedback` (pre-publish review), `newsletter`, `x-thread`, `ai-visibility`.
- **Publishing:** static-site export (Markdown + front matter for Next.js, Astro, Hugo, Jekyll, Eleventy).
- **Setup:** content language, regional sources made optional, `"type": "auto"` sources (feed found on the first run) and starter source lists for every preset.
- **Docs:** production kit, launch checklist, updating guide, Windows notes; examples with screenshots.
- **Repo:** tests on every push and pull request, issue and PR templates, security policy, code of conduct.

## 1.0.0 — 2026-11-24
- First public release: news scanner, Search Console + GA4 analytics, weekly SEO & AI-search audit, topic list and email, 11 Claude skills, setup wizard with 10 presets, brand kit.
