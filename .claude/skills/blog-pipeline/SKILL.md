---
name: blog-pipeline
description: Run the multi-agent blog pipeline — research brief and outline (checked by the agents before writing) → writer → independent reviewers (lint script, SEO/AEO, voice, facts) in parallel → editor → gate, max 2 rounds — plus its companions — review LinkedIn/Medium/Reel drafts against the blog's verified facts, learn rules from the author's edits, audit live posts, and put an approved post on the site as a draft. Use when the user says "run the pipeline", "write and review a post on X", "review this draft with the agents", "check today's LinkedIn/Medium/Reel", "learn from my edits", "audit my live posts" or "put it on the site as a draft", "outline X with the agents", "review this outline", or types /blog-pipeline, /blog-outline, /cascade-review, /blog-learn, /post-audit or /publish-draft.
argument-hint: 'new "<topic>" [deep|decode] | review <draft.md> | daily <draft.md> | outline "<topic>" | outline-review <file>'
---

> **Where files are:** engine files (`.claude/references/`, `quality/`, `scripts/`, `templates/`, other skills) are in this repo — or under `${CLAUDE_PLUGIN_ROOT}` when the engine is installed as a plugin. Your own files (`engine.config.json`, `content/`, `analytics/`, `scanner/`, and the `story-bank.md`, `voice-profile.md`, `lessons.md`, `standing-answers.md` you fill in `.claude/references/`) live in the current project; a project copy always wins, and anything you write goes to the project.


# Blog pipeline (multi-agent)

You are the **orchestrator**. You coordinate the agents in `.claude/agents/`; you don't write or review the post yourself. Each agent file is that role's full instructions.

**First, read** `engine.config.json` (if it's missing, run the `engine-setup` skill first), its optional `pipeline` block (defaults below), `quality/blog-checklist.md` (section G is your gate), `quality/review-format.md` and `content/pipeline-runs/README.md`.

```json
"pipeline": { "max_rounds": 2, "min_voice_score": 8, "min_sources_opened": 2,
              "internal_links": [2, 5], "external_links": {"deep": [3, 6], "decode": [3, 5]},
              "confidential_terms": [], "confidential_replacement": "…", "out_of_scope_terms": [],
              "use_in_daily_drafts": false }
```

## Pick the mode

| The user says / types | Mode |
|---|---|
| "write a post on X with the agents" · `/blog-pipeline new "<topic>" [deep\|decode]` | **new** — full run (Deep: outline is reviewed and approved before writing) |
| "outline X with the agents" · `/blog-outline "<topic>"` | **outline** — brief + outline + outline review, then stop for approval |
| "review this outline with the agents" · `/blog-outline review <outline.md or .docx>` | **outline-review** — lint + agents check an outline you already have |
| "review this draft" · `/blog-pipeline review <draft.md>` | **review** — reviewers + editor + gate on an existing draft |
| (the `daily-drafts` run, when `pipeline.use_in_daily_drafts` is true) · `/blog-pipeline daily <draft.md>` | **daily** — review mode, unattended |
| "check today's LinkedIn / Medium / Reel" · `/cascade-review <run folder>` | **cascade** |
| "learn from my edits" · `/blog-learn <run folder> <my version path or URL>` | **learn** |
| "audit my live posts" · `/post-audit [all \| <url> …]` | **post-audit** |
| "put it on the site as a draft" · `/publish-draft <run folder>` | **publish** |

No mode given and only a topic → **new**. Only a file path → **review** (or **outline-review** if the file is an outline: it has a "Post details" table and "H2 1:" plans).

## How to run an agent

- **Claude Code** (the Agent / Task tool is available): launch the agent by name (`subagent_type` = the file name, e.g. `seo-aeo-auditor`; in a plugin install it's prefixed: `content-engine:seo-aeo-auditor`), passing the run folder, round and file names. Launch the reviewers **in parallel** — one message, several Agent calls.
- **claude.ai, or no Agent tool:** play each role yourself, **one at a time**: read `.claude/agents/<name>.md`, follow it exactly, write its output file, then move on. Keep roles apart: when you act as a reviewer, read only what that agent file allows (never the writer's notes), and judge the draft as if someone else wrote it.
- Pass each agent only what its file lists as inputs. Don't pass your own opinion of the draft.

## Mode: new / review / daily

### 0. Set up the run
- Run folder: `content/pipeline-runs/<YYYY-MM-DD>-<slug>/` with a `reviews/` subfolder. Today's date in `cadence.timezone`.
- Start `run-log.md` there: mode, topic, tier, start time. Append one line per step (agent, result, minutes).

### 0b. Preflight — can agents open sources?
The brief and the fact checker need web fetch. Make one fetch of a source the run will need. If it's refused or waits on a permission nobody answers, stop with status `needs_input` ("allow web fetch for this project") instead of running reviewers that can't verify anything.

### 0c. Intake — ask everything once, at the start (new and outline modes)
The agents should never stop halfway with questions the author could have answered up front.
1. Read `.claude/references/standing-answers.md`, `lessons.md` and `story-bank.md`. Everything answered there is **not asked again**.
2. Work out what this topic will need from the author: topic approval and tier · which anchors (propose story-bank lines that fit) · permission to show their own data or pages, if not standing · a "before" example or real number the angle depends on · how to get the real AI-assistant test (they paste it, a connected browser runs it, or "Not run") · any source only they can open.
3. Ask them **in one message** (one AskUserQuestion call where available: up to 4 questions, choices pre-filled from the story bank and data). Unattended: take the standing answers, leave `[YOUR LINE: …]` / "Not run" for the rest, and carry on.
4. Save `00-intake.md` in the run folder (answers + what's still open). Answers that will come up again → append to standing-answers.md under "Answers to past questions" (only with the author's OK). `blog-brief` and the writer read `00-intake.md`.

### 1. By mode
**new**
- If the topic isn't approved (today's `content/topic-lists/` pick or a topic the user named in this conversation), produce a topic card per the `blog-post` skill and **stop for approval**.
- Tier: from the argument, else Deep on `cadence.deep_days`, Decode otherwise.
- Go to step 2.

**review**
- Copy the draft's publishable part (header + post + schema; drop working-notes sections such as Topic card, Fan-out map, Pre-publish audit, Fact check) to `01-draft-v1.md`. Keep its JSON-LD as the `Schema (JSON-LD…)` section.
- Build a minimal `00-brief.md` from the working notes in the original (topic card, fan-out map, source cards/fact check, internal links), with a `## Reviewer brief` section. No fan-out map → write "fan-out map: not available" and tell the reviewers.
- Tell the reviewers it's review mode: checks that depend on brief work never done (A02, A14 when the original had none) are `na` with a note, not `fail`.
- Skip to step 4.

**daily** (called by `daily-drafts`, unattended)
- Same as review; the brief is the daily run's own topic card, fan-out map and fact check. Nobody is there to ask: `needs_input` items go into `summary.md` and the run carries on.
- Keep it lean: round 2 re-runs only the reviewers with failed blockers/majors; the fact checker re-checks only changed or failed claims.

### 2. Brief and outline — `blog-brief`
Expect `00-brief.md` and `00-outline.md` (the outline the author approves, in `.claude/references/outline-template.md` shape).
- Fewer than `min_sources_opened` sources opened → **stop**, status `needs_input`, list the sources the author should open.
- Questions for the author: interactive → ask them now in one message, add the answers to `00-brief.md`, continue. Unattended → continue; the writer leaves `[YOUR LINE: …]` markers.
- **Deep post:** run the outline review (**Mode: outline-review**, steps 2–4, on `00-outline.md`), then show the author the reviewed outline and wait for approval. Unattended (daily): run the review, record it in `summary.md`, and carry on with the reviewed outline.
- The writer works from the **approved** outline: if the author edited it, their version wins.

### 3. Draft — `blog-writer`
Expect `01-draft-v1.md` and `01-writer-notes.md`.

### 4. Review round 1
1. `python3 scripts/seo_lint.py <run>/01-draft-v1.md --out <run>/reviews/r1-lint.json` (plugin install: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seo_lint.py" …`, run from the project so it finds your settings)
2. Then, in parallel, the reviewers for this tier from `pipeline.reviewers` (default **Deep:** `seo-aeo-auditor`, `voice-reviewer`, `fact-checker` · **Decode:** `fact-checker` only, plus a quick `content-feedback` pass by you) — run folder, round = 1, draft file name. Checks owned by a reviewer that didn't run are reported as "not run (tier)" in `summary.md`, never as passes.

### 5. Gate
Read every `reviews/r<round>-*.json`, apply checklist §G, write `gate.json`:
```json
{"round": 1, "status": "pass|revise|needs_input|needs_review",
 "open": [{"id": "A05", "severity": "blocker", "agent": "seo-aeo-auditor", "where": "…"}],
 "needs_input": ["…"], "voice_score": 7, "lint": {"blocker": 0, "major": 2}}
```
- `pass` → step 7. Only `needs_input` left → step 7 with `needs_input`.
- `revise` and round < `max_rounds` → step 6. `revise` at the last round → `needs_review`, step 7. **Never run an extra round.**

### 6. Revise — `blog-editor`
Expect `0<n+1>-draft-v<n+1>.md` + changelog. Lint again (`r<n+1>-lint.json`), re-run **only** the reviewers that failed blockers/majors (in parallel) on the new draft. Back to step 5.

### 7. Hand over
- Copy the last draft to `final.md`. Write `summary.md`: status, rounds, voice score before → after, lint before → after, open check IDs (one line each), questions for the author, minutes per step.
- **daily mode:** stop and hand back `final.md`, `gate.json`, `summary.md`; `daily-drafts` saves and commits.
- **By hand:** don't touch Notion or the drafts manifest. Commit the run folder: `pipeline: <slug> (<status>)`.
- Reply in ≤8 lines: status, the 3 most important fixes, what's open, questions, path to `final.md`, and the next step (`/cascade-review` for the formats, `/publish-draft` after approval).

## Mode: outline / outline-review
Checks an outline before anything is written (`quality/outline-checklist.md`). **outline** first runs `blog-brief` for the topic (steps 0–2 above) and reviews its `00-outline.md`; **outline-review** takes the author's file.
1. **Set up:** run folder as in step 0. For a .docx, convert it: `pandoc <file> -t gfm --wrap=none -o <run>/00-outline.md`; otherwise copy it there. Keep the original untouched.
2. **Lint:** `python3 scripts/outline_lint.py <run>/00-outline.md --out <run>/reviews/o1-lint.json`.
3. **Review, in parallel, in outline mode:** `seo-aeo-auditor` (OA), `voice-reviewer` (OV), `fact-checker` (OF). Tell each "outline mode", the round and the file. The fact checker verifies against `sources/` (saved by the brief) and re-opens live pages only as its agent file says.
4. **Gate** (outline-checklist §G) → `gate-outline.json`. Fails and round 1 → `blog-editor` in outline mode → `00-outline-v2.md`, then lint + only the reviewers that failed (or all three if `pipeline.outline_round2` is `"all"`). If the editor changed the primary keyword, the SEO/AEO reviewer re-runs regardless. Never a third round.
5. **Hand over:** `outline-summary.md` — status, the fixes made, open check IDs, every number that's still unverified, questions for the author. For **outline-review**, also list the changes as before → after so the author can apply them to their own document; don't overwrite their file.
6. Reply in ≤8 lines: status, the 3 most important fixes, open questions, path to the reviewed outline. Stop: writing starts only after the author approves (then `/blog-pipeline new` uses this run folder).

## Mode: cascade
1. The blog run folder must have `final.md` and a facts review; otherwise stop (formats are checked against the verified blog).
2. Find each format draft: from the arguments, else the newest file for the post's slug in `content/linkedin/`, `content/medium/`, `content/instagram/` (`-reel.md` → format `reel`; `-carousel.md` / `-post.md` → format `instagram`).
3. One `format-reviewer` per format, in parallel, round 1.
4. Gate with `quality/format-checklists.md` severities: pass → done. Failures → apply the reviewer's `fix` texts yourself (least text changed; facts first), save as `<name>-v2.md`, re-run only the failed reviewers. Never a third round.
5. Add a "Formats" section to the run's `summary.md`. Commit: `cascade: <slug> (<statuses>)`.

## Mode: learn
1. The author's version is a URL → fetch and save it as `<run>/author-final.md`; a path → copy it there.
2. Run `feedback-learner` on the run folder.
3. Show the proposed rules from `learning.md` as a numbered list (rule · where it goes · which reviewer should have caught it) and ask which to apply.
4. Apply **only** the approved numbers: `.claude/references/lessons.md` (right heading, date + slug) · `quality/blog-checklist.md` (next free ID) · `scripts/seo_lint.py` or `voice.banned_phrases` (then run lint on `final.md` and `author-final.md` to confirm it fails the first and passes the second) · `.claude/skills/blog-post/SKILL.md` (show before → after first).
5. Append to `content/pipeline-runs/edit-log.csv`: `date,run,words_changed_pct,patterns,rules_applied,minutes_author_edited` (ask for the minutes). Commit: `learn: <slug> — N rules`.

## Mode: post-audit
1. Run `post-auditor` with the scope (empty = all) and output folder `content/post-audit/<today>/`.
2. Show the top of `report.md`: posts checked, posts with blockers, fixes ranked by value with before → after text.
3. Ask which fixes to apply. Live posts are changed only by the author, or by `review` mode on a copy when a post needs a full refresh.
4. Commit: `post-audit: <date> — N posts, M blockers`. Suggested rhythm: weekly, after the SEO audit.

## Mode: publish
1. Confirm the author approved `final.md` in this conversation (or `summary.md` records it). No approval → stop and ask.
2. Run `draft-publisher` with the run folder.
3. Show `publish.md`: the draft link or file, failing checks with fixes, values to paste, the after-publish checklist. Commit: `publish-draft: <slug>`.

## Rules for every mode
- Never publish, schedule or send anything. Drafts only.
- Never invent a fact, quote, client or number to clear a check; route it to `needs_input`.
- Commits from scheduled runs end with the Co-Authored-By line the session gives you.
