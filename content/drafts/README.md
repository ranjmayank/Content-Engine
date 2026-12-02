# Daily drafts

Every day, after the topic list:

1. **Topic list** (`cadence.times.topic_list`) lands in `content/topic-lists/` — see that README.
2. **Daily drafting run** (`cadence.times.drafts`, a Claude scheduled task running the `daily-drafts` skill) picks ONE topic — a Deep post on `cadence.deep_days` (default Tue/Fri), a Decode post on other days; skips topics drafted in the last 14 days — and writes the drafts with the engine's skills:
   - Blog — `blog-post` → `content/blog/` (Deep) or `content/decode/` (Decode)
   - LinkedIn post or carousel — `linkedin-posts` + `linkedin-humanizer` audit → `content/linkedin/`
   - Medium article — `medium-article` → `content/medium/`
   - Reel script + caption — `reel` (script stage only) → `content/instagram/`

   Each draft is reviewed with `content-feedback`, fixed, and re-scored.
3. Drafts are saved to your Notion **Daily Content Drafts** database (status *Needs review*) if Notion is connected (`setup/create_notion_db.py --drafts`), and committed here as `YYYY-MM-DD-<slug>-<format>.md` with `status: draft` front matter.
4. The run writes and pushes `content/drafts/YYYY-MM-DD.json`; that push fires `.github/workflows/daily-drafts-email.yml`, which emails the "drafts done" note (`tools/send_drafts_email.py`) with the same SMTP settings as the topic email. One email a day; `.sent` records the last date.

Nothing is published automatically. Review, approve, publish by hand.

## Manifest — `YYYY-MM-DD.json`

```json
{
  "date": "2026-12-03",
  "status": "done",
  "day_type": "Decode",
  "topic_id": "ai-overviews-citations-study",
  "topic": "New study: which pages AI Overviews cite",
  "pillar": "SEO",
  "why": "One line on why this topic today.",
  "drafts": [
    {"format": "Decode post", "title": "…", "file": "content/decode/2026-12-03-ai-overviews-citations-decode.md",
     "notion_url": "https://www.notion.so/…", "words": 620, "score_before": "6/10", "score_after": "8/10"}
  ],
  "summary_url": "https://www.notion.so/… (Run summary page, optional)",
  "needs_attention": ["Source X couldn't be opened — check the 53.5% figure before publishing"],
  "runner_up": ["topic-id — one line"]
}
```

- `status`: `done` or `partial` · `day_type`: `Deep` or `Decode` · `notion_url` and `summary_url` are optional.

Preview the email locally: `python3 tools/send_drafts_email.py --date YYYY-MM-DD --dry-run`. Resend from GitHub: **Actions → Daily drafts email → Run workflow** (tick *force*).
