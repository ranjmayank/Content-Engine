# Content Engine — working rules

**Not set up yet?** If `engine.config.json` doesn't exist, run the `engine-setup` skill (or `python3 setup/init.py`) before any content task. Setup rewrites this file with your niche's rules.

- **Not sure which skill?** Use the `engine` skill (or `/engine`): it maps a plain request to the right skill or agent pipeline.
- Read `engine.config.json` at the start of any content task: brand, author, pillars, audience, voice, cadence, integrations.
- Stay inside `niche.pillars`; never cover `niche.out_of_scope`.
- Propose the topic first and wait for approval before writing; one topic at a time, covered across formats. (The scheduled `daily-drafts` run has standing approval: it decides, records "Decisions made", and never publishes.)
- Review every draft with `content-feedback` before handing it over; fix every Must fix.
- Instagram: the `instagram-*` skills (posts, reels, stories, humanizer, comments, replies, DMs, research, analytics, profile); `.claude/references/instagram-bundle.md` holds the shared rules. Draft-only, never automated engagement.
- LinkedIn: `linkedin-posts` writes; `.claude/references/linkedin-bundle.md` holds the shared rules.
- Build from current, dated sources (`scanner/sources/digests/`), and check `analytics/opportunities.json` and `seo-audit/reports/latest.md` first.
- Never invent numbers. Every figure needs a dated source; site numbers need their date window.
- Don't publish, schedule, send or change site settings without an explicit go-ahead.
- Multi-agent blog pipeline: `/blog-pipeline` (or ask "write a post on X with the agents") runs brief → writer → parallel reviewers (lint script, SEO/AEO, voice, facts) → editor → gate, max 2 rounds; rules in `quality/blog-checklist.md`, lessons from your edits in `.claude/references/lessons.md` (they override defaults). Agents live in `.claude/agents/`; guide: `docs/multi-agent-pipeline.md`.
- Skills live in `.claude/skills/`; agents in `.claude/agents/`; docs in `docs/`.
