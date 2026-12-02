# Optional integrations

Every integration is optional. After you connect one, set it to `true` under `integrations` in `engine.config.json` so the skills know to use it. Skills never publish, schedule or change anything through an integration without your explicit go-ahead.

## At a glance

| Platform | What the engine does with it | How it connects | Setting |
|---|---|---|---|
| Google Search Console + GA4 | Daily analytics report, topic ideas from your data | Service account → GitHub secrets | `GOOGLE_SERVICE_ACCOUNT_JSON`, `GSC_SITE_URL`, `GA4_PROPERTY_ID` |
| Bing Webmaster Tools | Bing queries, Bing-only demand (feeds Copilot and ChatGPT search) | API key → GitHub secret | `BING_API_KEY`, `BING_SITE_URL` |
| Microsoft Clarity | UX fixes per page (rage/dead clicks, quick-backs, scroll) | Data-export token → GitHub secret | `CLARITY_API_TOKEN` |
| Email (any SMTP) | Daily topic email + "drafts done" email | GitHub secrets | `SMTP_*`, `MAIL_TO` |
| Claude scheduled tasks | Daily topic list and daily drafting run | claude.ai → scheduled tasks, GitHub connected with push | `cadence.times.topic_list`, `cadence.times.drafts` |
| Claude API | Topic list without the app | GitHub secret | `ANTHROPIC_API_KEY` |
| Notion | Fuel Database (scanner top picks) and Daily Content Drafts (review) | Integration token (fuel) / Claude connector (drafts) | `integrations.notion`, `drafts.notion_data_source` |
| WordPress | Drafts, SEO-plugin checks, llms.txt | WordPress.com connector or a WordPress MCP adapter | `integrations.wordpress`, `integrations.seo_plugin` |
| Static sites | Export posts with front matter | `tools/export_post.py` | `publishing.static_site` |
| OpenSEO | Backlinks, rankings, AI visibility, JS-rendered audits | Claude connector | `integrations.openseo` |
| LinkedIn | Posts, carousels, comments, replies, profile, engager analytics | Paste-in + LinkedIn's own analytics export (no scraping needed) | `linkedin` block |
| Canva | Carousels and quote cards from your brand kit | Claude connector | `integrations.canva` |
| PostZen (or another scheduler) | Queue Instagram, YouTube, X, Threads… after approval | Claude connector | `integrations.postzen` |
| beehiiv | Newsletter drafts and subscriber checks | Claude connector | `integrations.beehiiv` |
| Medium | Import Story (canonical) or a distinct article | Manual | `medium` block |
| Google Drive | Drafts for review | Claude connector | `integrations.google_drive`, `google_drive_folder` |
| Vercel | Deploys for a static site or a published topic page | Claude connector | `integrations.vercel` |
| PageSpeed Insights | Core Web Vitals in the weekly audit | API key → GitHub secret | `PSI_API_KEY` |
| Remotion / ElevenLabs | Finished reels | Local install / `.env` | `ELEVENLABS_API_KEY` |

## Email — topic list and drafts done

Both emails use one set of GitHub settings: secrets `SMTP_HOST`, `SMTP_PORT` (587 STARTTLS or 465 SSL), `SMTP_USER`, `SMTP_PASS`, optional `MAIL_FROM`, and `MAIL_TO` as a variable or a secret (several addresses: commas, spaces or new lines). Gmail: an app password (myaccount.google.com/apppasswords). Any provider works (Zoho, Outlook, SES, Brevo, Postmark — use their SMTP settings).

| Email | Sent when | Script | Once-a-day marker |
|---|---|---|---|
| Daily topic list | The moment `content/topic-lists/<date>.email.html` is pushed by your Claude task; the scheduled run at `cadence.times.email` is the backup (and covers the Claude API workflow, whose pushes can't start other workflows) | `tools/send_topic_email.py` | `content/topic-lists/.sent` — a top-picks fallback is upgraded to the full list if it lands later |
| Drafts done | The daily drafting run pushes `content/drafts/<date>.json` | `tools/send_drafts_email.py` | `content/drafts/.sent` |

Preview without sending: `python3 tools/send_topic_email.py --dry-run` · `python3 tools/send_drafts_email.py --date YYYY-MM-DD --dry-run`. Resend from GitHub: **Run workflow** with *force* ticked.

## Microsoft Clarity

Install the Clarity tag (directly or through Google Tag Manager), then **Settings → Data export → Generate new API token** → GitHub secret `CLARITY_API_TOKEN`. The export API keeps only 1–3 days and allows 10 calls a day; the daily pull uses 3 (totals, by URL, by channel) and appends yesterday to `analytics/clarity/history.csv`, so the report's section 11 builds a 28-day view over time: **UX fixes** (pages with 5+ sessions where rage clicks, dead clicks, quick-backs, excessive scrolling or script errors cross a threshold, or scroll depth is under 40%), pages by sessions with scroll depth and active time, and Clarity's channel split as a cross-check on GA4. Watch 2–3 recordings of a flagged page before changing it. Thresholds: `UX_FLAGS` at the top of `analytics/analyze.py`.

## Static sites — Next.js, Astro, Hugo, Jekyll, Eleventy

Set `publishing.platform` to `static` and fill `publishing.static_site` (or re-run setup):

| Site | `content_dir` | `front_matter` | `filename` |
|---|---|---|---|
| Astro (content collections) | `src/content/blog` | yaml | `{slug}.md` |
| Next.js (MDX/markdown) | `content/posts` | yaml | `{slug}.mdx` |
| Hugo | `content/posts` | toml or yaml | `{slug}.md` |
| Jekyll | `_posts` | yaml | `{date}-{slug}.md` |
| Eleventy | `posts` | yaml | `{slug}.md` |

`python3 tools/export_post.py content/blog/<post>.md` writes the post with front matter — `title`, `description`, `slug`, `date`, `updated`, `author`, `category`, `tags`, `image`, `canonical`, `seo_title`, `faq` (question/answer list) and `schema` (the JSON-LD) — into `repo_path/content_dir`. Map those keys in your site's content schema or template (for example, render `faq` as the visible FAQ and `schema` in a `<script type="application/ld+json">`). Then commit and push the site repo — or let your host (Vercel, Netlify, Cloudflare Pages) deploy it.

## OpenSEO — backlinks, rankings, AI visibility, deeper audits

[OpenSEO](https://openseo.so) is an open-source (MIT), pay-as-you-go alternative to Semrush/Ahrefs, with an MCP server for AI agents. The built-in audit (`seo-audit/audit.py`) is free and covers technical and on-page SEO; OpenSEO adds what a crawler alone can't see:

| Need | OpenSEO tool |
|---|---|
| JavaScript-rendered crawl, Lighthouse | `run_site_audit`, `get_audit_issues`, `get_audit_lighthouse` |
| Backlinks and authority | `get_backlinks_overview`, `get_backlinks_profile`, `get_domain_overview` |
| What you rank for / competitors | `get_ranked_keywords`, `find_serp_competitors`, `get_serp_results` |
| Search Console + GA4, any date range | `get_search_console_performance`, `get_google_analytics_*` |
| AI visibility (ChatGPT, Perplexity, Gemini mentions and citations) | `save_ai_visibility_tracker`, `run_ai_visibility_check`, `get_ai_visibility_results` |
| Keyword research | `research_keywords`, `get_keyword_metrics` |

**Connect:**
- claude.ai: **Customize → Connectors** → add OpenSEO from the directory (or the OpenSEO plugin on paid plans). Claude Code: follow openseo.so/docs/claude-code-plugin.
- Create a project for your site (free) and connect Google in the OpenSEO dashboard for Search Console/GA4 data.
- Self-hosting: clone github.com/every-app/open-seo and follow its docs; bring your own DataForSEO key.
- Site audits are included on every plan (up to 50 pages free at the time of writing); backlink, ranking and keyword lookups spend credits. The `seo-audit` skill always says before it runs anything paid.

## Notion — the Fuel Database and the Daily Content Drafts

1. notion.so/profile/integrations → **New integration** → copy the secret.
2. Open the page that will hold the database → **••• → Connections** → add the integration.
3. `NOTION_TOKEN=secret_xxx python3 setup/create_notion_db.py <page-id>` → prints the database ID.
4. GitHub secrets `NOTION_TOKEN` and `NOTION_DATABASE_ID`.

The scanner sends only **top picks** (score ≥ 2), with the source card in the page body. Columns: Idea · Source · Territory (your pillars) · Link · Angle · Status · Score. Using an existing database with Notion's built-in Status column? Set the variable `NOTION_STATUS_TYPE` to `status`. In Claude, the Notion connector lets `weekly-plan` read Raw items and write scores back.

**Daily Content Drafts** (for the `daily-drafts` run): `NOTION_TOKEN=secret_xxx python3 setup/create_notion_db.py --drafts <page-id>` — or ask Claude with the Notion connector to create it with these columns: Draft (title) · Date · Topic · Topic ID · Format (Deep post / Decode post / LinkedIn post / LinkedIn carousel / Medium article / Reel script / Run summary) · Pillar · Status (Needs review / Approved / Published / Rejected) · Feedback score · Word count · Primary keyword · Sources. Put its URL in `drafts.notion_data_source` and set `integrations.notion` to `true`. The run writes through the **Claude Notion connector** (attach it to the scheduled task), not the token. Each page holds the ready-to-paste draft, then Decisions made, Feedback & fixes and Fact check; a Run summary page links the day's drafts.

## WordPress — drafts and SEO-plugin checks

- **WordPress.com / Jetpack-connected sites:** the WordPress.com connector can create drafts, edit posts and upload media.
- **Self-hosted with the WordPress MCP Adapter** (and Rank Math, Yoast or similar exposing abilities): live Search Console keywords, on-page analysis of drafts, schema, link reports, 404 logs, robots.txt and llms.txt.

Set `integrations.seo_plugin` to `rankmath` or `yoast` if your adapter exposes that plugin's abilities; `blog-post` then runs its on-page analysis, schema and link checks on the saved draft. If the site has an llms.txt module or plugin, the skill checks the new post appears in it.

The `blog-post` skill creates **drafts only**. Watch for two plugins both writing schema or llms.txt — the audit flags invalid schema; check one post in Google's Rich Results Test.

## Canva

The Canva connector can build carousels and quote cards from your brand kit. Upload the files from `brand/` to a Canva brand kit first so designs match.

## LinkedIn — posts and engagement

Thirteen skills cover LinkedIn: `linkedin-posts` (posts and carousels in the author's proven style), `blog-cascade`, `weekly-plan`, and nine engagement skills adapted from [linkedin-skills](https://github.com/sergebulaev/linkedin-skills) (MIT) — `linkedin-comment-drafter`, `linkedin-reply-handler`, `linkedin-thread-monitor`, `linkedin-engager-analytics`, `linkedin-interviewer`, `linkedin-humanizer`, `linkedin-hook-extractor`, `linkedin-profile-optimizer`, `linkedin-employee-advocacy`. Shared rules: `.claude/references/linkedin-bundle.md`.

- **No scraping tools needed.** You paste post text, comment threads or your Activity → Comments list; numbers come from LinkedIn's per-post "View analytics" and the Analytics export (.xlsx).
- **Posting is copy-paste after approval.** LinkedIn posts do best published natively; for a comment-keyword CTA you DM the link to each commenter, otherwise the link goes in the first comment.
- **Fill once:** `linkedin-interviewer` → `.claude/references/story-bank.md` (your real stories and numbers); `linkedin-humanizer --mode profile` or `linkedin-hook-extractor` on your top posts → `.claude/references/voice-profile.md`. Keep the repo private if you commit them.
- Tune with the `linkedin` block in `engine.config.json` (`default_format`, `cta_style`, `signature_hashtag`, `posts_per_week`, `carousel_looks`, `skip`).

## Social scheduling — PostZen or similar

A scheduler with a Claude connector (PostZen connects X, Instagram, TikTok, LinkedIn, Facebook, YouTube, Threads, Pinterest, Bluesky, Telegram) lets `news-fast-lane`, `blog-cascade`, `reel` and `weekly-plan` queue approved posts, and its analytics can feed the weekly review. Set `integrations.postzen` to `true`. The skills always ask before scheduling. Facebook can also mirror Instagram from Meta Business Suite.

## Newsletter — beehiiv (or any ESP)

The `newsletter` skill writes the issue for any email platform. With the beehiiv connector (`integrations.beehiiv`), Claude can check subscriber access and recommendations; create the post in beehiiv's editor from the draft. Track sign-ups as a GA4 key event so the analytics report shows which pages convert.

## Medium

Two routes: **Import Story** (medium.com/p/import) for an identical copy with the canonical set to your site, or the `medium-article` skill for a distinct article that links back. Add your best publications to `medium.publications` so the skill submits there first.

## Vercel

If your site (or a page of your daily topic list) is a static site on Vercel, the Vercel connector lets Claude check deployments and logs after `tools/export_post.py` commits a post to the site repo. Set `integrations.vercel` to `true`. Deploying stays your call.

## Google Drive

Save drafts for review in a Drive folder. Note the folder in `integrations` (e.g. `"google_drive_folder": "Content/Drafts"`) and the skills will use it.

## PageSpeed Insights

Google Cloud → enable **PageSpeed Insights API** → create an API key → secret `PSI_API_KEY`. The weekly audit then adds mobile performance and real-user Core Web Vitals for your five most-linked pages. Without a key it works at low volume locally: `python3 seo-audit/audit.py --psi`.

## Video (reels)

The `reel` skill writes scripts and production sheets with no setup. For finished videos it uses [Remotion](https://www.remotion.dev) in a `reels/` folder, with a free local voice (Kokoro) or ElevenLabs (`ELEVENLABS_API_KEY` in a local `.env`, never committed).
