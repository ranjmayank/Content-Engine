---
name: engine
description: The one front door to the Content Engine — the user says what they want in plain words ("write a post about X", "what should I post today", "check this draft", "how is my site doing", "make a reel") and this skill picks the right skill, agent pipeline or tool and runs it. Use when the user types /engine, asks what the engine can do, isn't sure which skill to use, or gives a content request that doesn't name a skill.
argument-hint: '[what you want, in plain words]'
---

> **Where files are:** engine files (`.claude/references/`, `quality/`, `scripts/`, `templates/`, other skills) are in this repo — or under `${CLAUDE_PLUGIN_ROOT}` when the engine is installed as a plugin. Your own files (`engine.config.json`, `content/`, `analytics/`, `scanner/`, and the `story-bank.md`, `voice-profile.md`, `lessons.md`, `standing-answers.md` you fill in `.claude/references/`) live in the current project; a project copy always wins, and anything you write goes to the project.


# Engine — one front door

The user shouldn't need to know the skill names. Read the request, pick **one** route from the table, say in one line what you're about to run ("Writing the outline with the agents — I'll ask everything I need first."), and run it. If `engine.config.json` is missing, run `engine-setup` first — nothing else works without it.

**Bare `/engine` or "what can you do?"** → show the menu at the bottom, nothing else.

**Ambiguous?** Ask one question, with the 2–3 likely routes as choices. Never ask about anything the config, the story bank or `lessons.md` already answers.

## Routes

| The user wants… | Run |
|---|---|
| **Set up / change niche / connect data** | `engine-setup` |
| **Ideas: "what should I write / post today?"** | `topic-list` (today's list if it exists, else build it) |
| **Plan the week** | `weekly-plan` |
| **A long blog post (Deep)** on a topic | `blog-pipeline` **outline** mode → author approves → **new** mode (writes, reviews, fixes) |
| **A short post (Decode)** on a news item | `blog-pipeline` **new** with tier decode (lint + fact check only, see the review tiers in that skill) |
| **An outline only**, or "check my outline" | `blog-pipeline` **outline** / **outline-review** |
| **Check / improve a draft** | `blog-pipeline` **review** (full) — or `content-feedback` for a quick opinion |
| **Refresh an old post** | `blog-post` Refresh mode → outline → `blog-pipeline` **outline-review** |
| **Turn a post into social** | `blog-cascade`, then `blog-pipeline` **cascade** to check the formats |
| **One news link → today's content** | `news-fast-lane` |
| **LinkedIn**: post or carousel · comment · reply · profile | `linkedin-posts` · `linkedin-comment-drafter` · `linkedin-reply-handler` · `linkedin-profile-optimizer` (others: see `linkedin-bundle.md`) |
| **Instagram**: carousel or caption · Reel script · Stories · comment · reply · DM · profile · what's working | `instagram-posts` · `instagram-reels` · `instagram-stories` · `instagram-comment-drafter` · `instagram-reply-handler` · `instagram-dm` · `instagram-profile-optimizer` · `instagram-viral-research` (see `instagram-bundle.md`) |
| **LinkedIn, more**: who engaged · which of my comments got replies · learn a hook from a post · run LinkedIn for my team | `linkedin-engager-analytics` · `linkedin-thread-monitor` · `linkedin-hook-extractor` · `linkedin-employee-advocacy` |
| **Instagram, more**: what worked on my account · turn a video/podcast into a week of posts | `instagram-analytics` · `instagram-repurpose` |
| **A finished Reel video** from a blog post | `reel` |
| **Medium / newsletter / X thread** | `medium-article` · `newsletter` · `x-thread` |
| **"Does this sound like AI?"** | `instagram-humanizer` (any text) or `linkedin-humanizer` (LinkedIn) |
| **How is the site doing / what to update** | `search-analytics` |
| **Technical SEO problems** | `seo-audit` |
| **Is the wording of my live posts OK** | `blog-pipeline` **post-audit** |
| **Are we cited by ChatGPT / AI answers** | `ai-visibility` |
| **Put an approved post on the site** | `blog-pipeline` **publish** (draft only) |
| **Learn from my edits** | `blog-pipeline` **learn** |
| **Write today's drafts / run the daily job** | `daily-drafts` |
| **Tell my stories / fill my story bank** | `linkedin-interviewer` |

## Rules

- **One route at a time.** Finish it, then offer the single most useful next step ("Outline approved? Say *write it*.").
- **Draft-only.** Nothing is published, posted, scheduled or sent without an explicit go-ahead on the exact text.
- **Short reply at the end:** what was made, where the file is, what needs the user, the next step.

## Working rules (always — also when installed as a plugin, where CLAUDE.md isn't loaded)

- Read `engine.config.json` before any content task; no file → `engine-setup` first.
- Stay inside `niche.pillars`; never cover `niche.out_of_scope`.
- Propose the topic and wait for approval before writing (the scheduled `daily-drafts` run has standing approval and never publishes). One topic at a time, covered across formats.
- Never invent numbers, quotes, clients or results. Every figure has a dated source; site numbers carry their date window.
- Respect `author.confidential` everywhere.
- `lessons.md` and `standing-answers.md` override defaults.
- Nothing is published, posted, scheduled or sent without an explicit go-ahead on the exact text.

## The menu (for bare `/engine`)

```
What do you want to do?
  Write      "write a post about …" · "outline …" · "turn this into LinkedIn / Instagram / a reel"
  Check      "check this draft" · "check my outline" · "does this sound like AI?" · "audit my live posts"
  Plan       "what should I write today?" · "plan my week"
  Engage     "comment on this" · "reply to these comments" · "DM this person"
  Measure    "how is my site doing?" · "are we cited in AI answers?" · "what's working on Instagram?"
  Set up     "set up the engine" · "fill my story bank" · "connect Search Console"
```
