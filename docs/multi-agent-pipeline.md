# Multi-agent blog pipeline

One Claude run that writes, reviews and fixes its own draft stops improving at about 7/10: it grades its own work, numbers from sources it never opened slip through, and one more "fix" pass flattens the voice. The pipeline splits the job between agents that can't see each other's reasoning, adds a free mechanical lint script, and stops after two rounds.

## Quick start — three ways to run it

| Where | How | What you get |
|---|---|---|
| **Claude Code** (terminal, desktop app, or a claude.ai code session on this repo) | Type a slash command, e.g. `/blog-pipeline new "usage-based pricing benchmarks" deep` | Real subagents; the three reviewers run in parallel |
| **claude.ai** (a project or chat with this repo attached) | Ask in plain words: *"Write a post on usage-based pricing benchmarks with the agents"* | The `blog-pipeline` skill plays each role in turn; same files, same gate |
| **Terminal, no AI** | `python3 scripts/seo_lint.py content/blog/<file>.md` · `python3 scripts/outline_lint.py <outline.md or .docx>` | The 31 draft checks or the 20 outline checks, in a second |

### The commands

| Command | Say instead | What it does |
|---|---|---|
| `/blog-pipeline new "<topic>" [deep\|decode]` | "write a post on X with the agents" | Full run: brief → draft → review → fix → `final.md` |
| `/blog-pipeline review <draft.md>` | "review this draft with the agents" | Reviewers + editor + gate on a draft you already have |
| `/blog-outline "<topic>"` | "outline X with the agents" | Brief + outline in your template, checked by lint and the three reviewers, then stops for your approval |
| `/blog-outline review <outline.md or .docx>` | "review this outline with the agents" | Checks an outline you wrote (a Google Docs/Word export works) and lists every fix as before → after |
| `/cascade-review <run folder>` | "check today's LinkedIn, Medium and Reel" | Each format checked against its skill and the blog's verified facts |
| `/publish-draft <run folder>` | "put it on the site as a draft" | WordPress draft (or static-site file) + checks + `publish.md`. Never publishes |
| `/blog-learn <run folder> <your version>` | "learn from my edits" | Compares what you published with `final.md`; proposes rules; applies only what you approve |
| `/post-audit [all \| <url>]` | "audit my live posts" | Checks the wording of live posts (leaked prompt text, cut-off sentences, bad links) ranked by search value |

A normal week: `/blog-outline "…"` → approve the outline → `/blog-pipeline new …` → read `final.md`, answer its questions → `/cascade-review` → `/publish-draft` → publish it yourself → `/blog-learn`. Monthly: `/post-audit`.

**Daily drafts:** set `"pipeline": {"use_in_daily_drafts": true}` in `engine.config.json` and the scheduled `daily-drafts` run sends its blog through the pipeline (daily mode) and its formats through cascade review. It uses more of your Claude usage, so it's off by default.

## Outlines come first

Every Deep post starts from an outline in the shape of `.claude/references/outline-template.md`: post details (with real character counts), an audit table for refreshes, competitors and a dated AI-answers table, the fan-out map with Search Console evidence, every H2 with its word budget and its opening answer written out, the TL;DR and FAQ written out, and tables of internal links (with placement), images (with alt text) and source cards. The outline is checked by `scripts/outline_lint.py` (O01–O20) and by the SEO/AEO, voice and fact reviewers in outline mode (`quality/outline-checklist.md`) before you see it. Fixing a wrong number or a missing answer in an outline costs a line; in a 3,000-word draft it costs a rewrite.

## How it works

```
topic (approved) ─► blog-brief ─► blog-writer ─► ┌ seo_lint.py      (script, no AI)
                     00-brief.md   01-draft-v1.md │ seo-aeo-auditor  (A01–A16)  ┐ in
                                                  │ voice-reviewer   (V01–V11)  │ parallel
                                                  └ fact-checker     (F01–F10)  ┘
                                                              │
                                                           GATE (checklist §G)
                                     pass ◄──────────────────┤
                                                              │ revise (round 1 only)
                                                         blog-editor ─► 02-draft-v2.md
                                                              │
                                     lint + only the reviewers that failed ─► GATE
                                                              │
                         final.md + summary.md  (pass / needs_review / needs_input)
                                                              │
         cascade-review (format-reviewer × LinkedIn, Medium, Reel) ─► publish-draft ─► you publish
                                                              │
                          /blog-learn ─► feedback-learner ─► proposed rules ─► you approve ─► lessons.md
```

| Piece | File | Job |
|---|---|---|
| Orchestrator | `.claude/skills/blog-pipeline/SKILL.md` (commands in `.claude/commands/` point to it) | Runs the steps, the gate and the round limit; writes the run folder |
| Brief | `.claude/agents/blog-brief.md` | Site data, source cards (opened or not), SERP + AI-answer gap, fan-out map, internal links, outline |
| Writer | `.claude/agents/blog-writer.md` | Draft from the brief with the `blog-post` skill; post + JSON-LD only |
| Lint | `scripts/seo_lint.py` | 31 mechanical checks (L01–L31), free and identical every run |
| SEO/AEO auditor | `.claude/agents/seo-aeo-auditor.md` | Judgment checks A01–A16 |
| Voice reviewer | `.claude/agents/voice-reviewer.md` | `content-feedback` scorecard + V01–V11 |
| Fact checker | `.claude/agents/fact-checker.md` | Opens every source; F01–F10 |
| Editor | `.claude/agents/blog-editor.md` | Fixes failed checks only; changelog by check ID |
| Format reviewer | `.claude/agents/format-reviewer.md` | LinkedIn, Medium, Reel vs their skills and the blog's facts (`quality/format-checklists.md`) |
| Draft publisher | `.claude/agents/draft-publisher.md` | Site draft + SEO-plugin checks + `publish.md` |
| Learner | `.claude/agents/feedback-learner.md` | Your edits → proposed rules |
| Post auditor | `.claude/agents/post-auditor.md` | Wording problems in live posts |
| Checklist | `quality/blog-checklist.md` | Every rule, its owner and severity; the gate |
| Review format | `quality/review-format.md` | The JSON every reviewer returns |
| Lessons | `.claude/references/lessons.md` | Rules learned from your edits; override defaults |

Why these limits: **max 2 rounds** (each rewrite flattens the voice), **pass/fail checks, not a weighted /100 score** (AI reviewers cluster at 7–9, so "88 vs 91" means little; the one number kept is content-feedback's /10 for V11), **reviewers never see the writer's notes** (they judge the page a reader sees).

## Settings

All optional, in `engine.config.json`:

```json
"pipeline": {
  "use_in_daily_drafts": false,     // daily-drafts runs the blog through the pipeline
  "max_rounds": 2,                  // review rounds before handing over as needs_review
  "min_voice_score": 8,             // V11 pass mark (content-feedback /10)
  "min_sources_opened": 2,          // fewer opened sources → stop and ask, don't draft
  "internal_links": [2, 5],         // L17
  "external_links": {"deep": [3, 6], "decode": [3, 5]},   // L18
  "confidential_terms": ["Acme Corp", "Acme Cloud"],      // L25: never named in a post
  "confidential_replacement": "a B2B software company",
  "out_of_scope_terms": ["crypto"], // L26: words that mean the post drifted out of your pillars
  "reviewers": {"deep": ["seo-aeo-auditor", "voice-reviewer", "fact-checker"], "decode": ["fact-checker"]},
  "outline_round2": "failed_only"   // or "all": every outline reviewer re-runs in round 2
}
```

The lint also reads `brand.site` (what counts as an internal link), `brand.handles` (your own profiles, not counted as sources) and `voice.banned_phrases`.

## What it costs, and how it's kept down

Measured on the first pilot (a Deep outline on a live site, 8 Dec 2026): about 14 minutes and roughly 1M tokens across 8 agent runs (brief, 3 reviewers, editor, 3 re-reviews). Two things keep it down:
- **Sources are opened once.** The brief saves each page's own text in `sources/`; the fact checker verifies against those copies and re-opens live pages only for new claims, missing passages and headline figures.
- **Review tiers.** Deep posts get all three reviewers; Decode posts get the lint script and the fact checker (`pipeline.reviewers`). Round 2 re-runs only the reviewers that failed.

And the biggest saving isn't tokens: **answer once.** The intake asks everything at the start and `standing-answers.md` remembers the answers, so runs stop asking for the same permissions and stories.

## Statuses you'll see

| Status | Meaning | What to do |
|---|---|---|
| `pass` | Lint and every reviewer clean, voice ≥ the pass mark | Skim `final.md`, then `/publish-draft` |
| `needs_input` | Only you can fix what's left: a `[YOUR LINE: …]` work moment, a paywalled source, a naming call | Answer the questions in `summary.md`, then `/blog-pipeline review <run>/final.md` |
| `needs_review` | Still failing after 2 rounds | Read the open check IDs in `summary.md`; fix by hand or re-brief |

## Make it better every week

Two things no agent can fix, and they give the biggest gain:

1. **Fill `.claude/references/story-bank.md`** (the `linkedin-interviewer` skill helps). The anchor rule needs real work moments; an empty story bank means `[YOUR LINE]` in every post.
2. **Add 3–5 of your best posts to `.claude/references/golden-posts/`.** Agents match examples far better than descriptions.

Then after each post you publish, run `/blog-learn`. `content/pipeline-runs/edit-log.csv` tracks how much you still edit per post — the number this system exists to bring down.

## Adding your own rules

- **A phrase you never want:** add it to `voice.banned_phrases` — the lint catches it from the next run.
- **A preference** ("never open an answer with 'Yes,'"): add a line to `.claude/references/lessons.md`.
- **A new check for a reviewer:** add a row at the end of the right section in `quality/blog-checklist.md` with the next free ID and a severity.
- **A new mechanical check:** add it to `scripts/seo_lint.py` with an `L` ID and a row in the checklist.
