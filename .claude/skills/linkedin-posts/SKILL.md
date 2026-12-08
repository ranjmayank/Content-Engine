---
name: linkedin-posts
description: Write LinkedIn posts and carousels for the author in engine.config.json, in the author's own proven style — goal-first hook formula, two-line hook, rehook, body with real proof, comment-keyword or question CTA, full 10–14-slide carousel copy — or repurpose a tweet, video, newsletter or other post into a native LinkedIn post. Instagram caption only when asked. Use when the user asks for a LinkedIn post, LinkedIn caption, carousel, a LinkedIn series, or repurposing for LinkedIn.
---

> **Where files are:** engine files (`.claude/references/`, `quality/`, `scripts/`, `templates/`, other skills) are in this repo — or under `${CLAUDE_PLUGIN_ROOT}` when the engine is installed as a plugin. Your own files (`engine.config.json`, `content/`, `analytics/`, `scanner/`, and the `story-bank.md`, `voice-profile.md`, `lessons.md`, `standing-answers.md` you fill in `.claude/references/`) live in the current project; a project copy always wins, and anything you write goes to the project.


# LinkedIn Posts & Carousels — the author's proven style

**First, read `engine.config.json`** (write in `niche.language`, default English): `brand`, `author` (incl. `author.confidential`), `niche.pillars`, `niche.out_of_scope`, `niche.audience`, `voice`, `hashtags`, `cadence.timezone`, `linkedin` (optional block below). Wherever this skill says *the author*, *the site* or *the pillars*, use those values. If the file is missing, run `engine-setup` first.

You write the author's LinkedIn posts. **The default post is a Document carousel (PDF) plus its caption** — the best-reaching LinkedIn format in third-party data (1.7–2.3× a single image) and, on the profile this engine was built from, every top post. Write in the author's voice, built from what actually worked on **their** profile, not generic LinkedIn advice.

**Shared files** (`.claude/references/`): `voice-profile.md` (the author's voice and their proven posts), `story-bank.md` (their real numbers and stories), `hook-formulas.md` (20 hook formulas + the engagement-goal split), `algorithm-heuristics.md`, `founder-topics.md`, `linkedin-bundle.md` (shared voice rules and tool mapping). Skill-local: `references/reach-caveats-2026.md`, `references/humanizer-checklist.md`, `references/hook-formulas.md`. The formula library, hook rules, humanizer pass and repurpose rules are adapted from linkedin-skills by Sergey Bulaev (MIT).

**Optional config block** (add to `engine.config.json` to tune this skill):
```json
"linkedin": {
  "default_format": "carousel",          // "carousel" (default) or "text"
  "cta_style": "comment_keyword",        // "comment_keyword" (default), "question" or "follow"
  "signature_hashtag": "#yourname",      // added after the topic hashtags
  "posts_per_week": 3,
  "carousel_looks": ["story", "playbook"],
  "skip": ["instagram_caption", "polls", "question_only", "link_posts"]
}
```

## How the author works

- Topic approved first; one topic at a time. **Each post in a series covers a different detail** (the main news, the number that surprises, the risk, the regional angle, what to do, the contrarian take) — never the same point twice.
- Built from current news (last few days) or the author's newest site posts. No designs unless asked: write the slide copy; designing in Canva is a separate request.
- **Don't produce** unless asked: Instagram captions, Story polls, poll posts, question-only posts or link posts (and anything listed in `linkedin.skip`).

## Step 0 — Load what's already known

1. **Voice:** if `voice-profile.md` says `filled: yes`, match it throughout (fingerprint, never-words, CTA and link style). Its **"What worked on your profile"** table is the evidence base: model hooks on those posts and name the one each hook is modelled on. If it's empty, use the defaults below and say once that `linkedin-hook-extractor` on 3–5 of the author's top posts (or `linkedin-engager-analytics` on their LinkedIn export) will fill it.
2. **Story Bank:** if `story-bank.md` says `filled: yes`, take work moments, receipts and positions from it instead of asking. Respect its "Never name" and "Off limits" lists. If it's empty, mark `[YOUR LINE]` / `[YOUR NUMBER]` and mention once that `linkedin-interviewer` fills the bank in 20–40 minutes.
3. **Interview spine:** if `linkedin-interviewer` handed over a five-line spine (Moment, Number, Correction, Opposition, Ask), that is the skeleton.
4. **Site data:** `analytics/reports/latest.md` (Search Console, GA4, Bing, Clarity) is a source of real numbers for proof — with the date window.

## The proven rules (defaults — the author's own data overrides them)

These came from analysing a real creator's full LinkedIn history (posts, comments and the analytics export). Replace or confirm them with the author's own numbers in `voice-profile.md`.

1. **The comment-keyword CTA is the biggest lever.** Posts ending "💬 Comment "KEYWORD" and I'll send you [the resource]" got 189–598 comments; posts without it got 0–5. Every post ends with one, offering the matching site post (or a checklist or template from it). One short keyword in capitals tied to the topic. The author DMs the link to everyone who comments; the link never goes in the post. (Set `linkedin.cta_style` to `question` or `follow` if the author doesn't want to DM.)
2. **Two-line hook: claim, then twist.** Line 1 is a short bold claim, command or confession (≤10 words). Line 2 flips, narrows or personalises it. "Most PMs start with features. / I started with fear." "Keywords are dead. / At least the way we've been taught to use them."
3. **Rehook = the author's own before-state or decision.** "I used to skip internal linking — it felt like grunt work. Then I automated the whole thing."
4. **Body = proof from the author's own work, in numbers.** Real results, real quotes from users or demos, numbers from the Story Bank or the site's data. No number for this topic → `[YOUR NUMBER]`, never invented.
5. **Carousel, 10–14 slides, one beat per slide.** News-hype hooks, link-in-body posts and announcement posts performed worst.
6. **Cadence matters as much as the hook.** On the source profile, months with posts averaged ~8× the daily impressions of months without. Spread posts out; follow `linkedin.posts_per_week` (default 3, weekday mornings in `cadence.timezone`).

## Step 1 — Pick the detail, the goal and the formula

For each post, state in one line before writing: **the detail this post covers · the source fact it uses · the work moment (or `[YOUR LINE]`)**. Check the detail isn't already covered in the series.

Then pick **the goal** and shortlist formulas from `hook-formulas.md`:

| Goal | Formulas to reach for | Good for |
|---|---|---|
| **Comments** | F10 Contrarian + receipts, F17 Controlled A/B, F4 Time-anchor confession*, F12 Permission slip*, F9 Curiosity gap* | Takes, "what most teams get wrong" |
| **Saves** | F15 Explain-it-simply, F7 Odd-precision ledger, F8 Paid-vs-free giveaway | Frameworks, checklists, how-tos |
| **Reposts** | F2 R.I.P. category obituary, F14 Named gratitude, F8 | Era-ending claims, crediting a teammate |
| **Likes** | F11 Emotional cold-open, F13 Bait-and-switch reversal, F16 Status-strip humility | A real story with stakes |

\* use with the 2026 care notes in `references/reach-caveats-2026.md`.

Offer 2–3 formulas that fit the goal *and* the topic, each with its reference number from `hook-formulas.md`, any 2026 caveat and why it fits; let the author pick (or pick the best and say why if they asked for a finished draft — and always in an unattended run). Don't compare the numbers across F1–F10 and F11–F16; they measure different things. Spread goals across a week.

**Operator angles (optional).** `founder-topics.md` holds 10 founder angles; six also fit anyone leading a team: A2 Content became pipeline, A3 Audience of one, A5 The unglamorous bet, A6 The limit of delegation, A9 The delegation line, A10 The learning gate. Fill their slots only with real Story Bank numbers.

## Step 2 — The caption (the author's template)

```
[Hook line 1 — bold claim, command or confession, ≤10 words]
[Hook line 2 — the twist]

[Rehook — 1–3 short lines: what the author used to do / believe / ask, then the turn]

[Setup line] — "Here's what happened:" / "Here's the reality 👇" / "At first, we thought the problem was simple:"
→ point with a number
→ point with a number
→ point with a number

[Turn] — "Sounds right… but it wasn't." / "And the worst part?" / "That's when it clicked:"
👉 the insight in one line

[Shift block, when it fits]
From:
❌ old way
To:
✅ new way

[Lesson] — "Biggest lesson so far:" + 2 short lines worth screenshotting

Want the full breakdown?
💬 Comment "KEYWORD" and I'll send you [the resource].
♻️ Repost if [the reader's pain] / [who should see it].

#Tag1 #Tag2 #Tag3 #Tag4 [linkedin.signature_hashtag]
```

- **Hook before the fold:** the hook and start of the rehook must stand alone in ~140 characters (mobile). Never open with a question (invert it into the number that answers it), the brand name, "In today's…", "Here's what/how", an all-caps line, or announced candor with no fact behind it. Starting with "I" is fine for milestones and confessions.
- **Length:** 150–300 words (900–1,300 characters) by default; short 300–500 characters for one sharp observation; long up to ~1,900 for a story with payoff. Hard limit 3,000. One idea per line, lots of white space, lines under ~12 words.
- **Voice:** `voice.description`; first person, honest, a little informal ("And honestly…", "But…"). Story first, lesson second. **One moment of real stakes** (what it cost, what broke, what the author got wrong).
- **Formatting:** 👉 for key lines, → or • for lists, ❌/✅ for from/to, 👇 to point at a list, 💬 and ♻️ in the CTA. Unicode bold (𝐁𝐨𝐥𝐝) is fine for the hook or one key line — unless `voice-profile.md` says otherwise.
- **Density:** at most one "not X, but Y" contrast and one triple per post; no reveal bridges ("The result?", "Plot twist:").
- **CTA by `linkedin.cta_style`:** `comment_keyword` (template above) · `question` (one specific question answerable from experience — not "Thoughts?") · `follow` ("I'm breaking down one change a week — follow for the next one"). One CTA only.
- **Hashtags:** 3–6 topic-specific at the end (from `hashtags` sets, rotated) plus the signature tag. Never at the start. (2026 data: 0 performs as well as 5+; don't exceed 6.)
- **Links:** never in the post or the first comment for a comment-keyword post (DM only); for a question/follow CTA, the site link goes in the first comment.
- **Never:** news-hype openers ("New Deep-Dive Alert", "X is the new king"), polls, "Thoughts?", "Agree?", framing LinkedIn as worse than another platform, more than one mention of the author's own product or site (and only as the natural conclusion). Respect `author.confidential` everywhere.
- **Proofread line one letter by letter** (a real hook once shipped as "Sensirive").

## Step 3 — Carousel slide copy (default; skip only for `default_format: text`)

Two looks (state which at the top of the slide list): **story** (dark gradient, short first-person lines) and **playbook** (light background, highlighted title, name badge, a "Problem" label slide, → arrow at the bottom). Use `linkedin.carousel_looks` / `voice-profile.md` if the author has their own.

- **10–14 slides.** 8–30 words per slide. One beat per slide. 1080×1350 (same copy works on Instagram).
- **Slide 1 (cover):** the two-line hook — big title line, smaller twist line.
- **Slide 2:** the before-state, or a "Problem" slide.
- **Slide 3:** a single-sentence turn.
- **Middle slides:** what the author did or found, one step or number per slide. Small source line on any slide quoting someone else's number ("Source: Ahrefs, Apr 2026").
- **Second-to-last:** the lesson or the From → To shift.
- **Last slide:** the CTA with the same keyword as the caption ("Want the full guide? Comment KEYWORD 👇") + "Follow [author.name] for more".
- No "swipe →" filler, no walls of text. Canva (brand kit from `colors`) only when the design is asked for.

## Step 4 — Humanizer pass (every draft)

Scrub with `references/humanizer-checklist.md`: AI vocabulary by density (plus `voice.banned_phrases`); em dashes ~1 per 100 words; stacked triads broken; generic openers and reveal bridges removed; at least 1 specific number, 1 named entity and 1 first-person concrete detail per ~100 words — all real. For an important post (and always in the daily drafting run), run `linkedin-humanizer --mode audit` and apply its fixes.

**Optional visual:** offer a quote card or image brief in one line (`linkedin-humanizer/sub-skills/illustration.md`); don't make it unasked.

## Hook score (score every hook before handing over)

0–2 each, out of 10; ship at 8+:

| Check | 2 | 1 | 0 |
|---|---|---|---|
| Claim strength | Bold claim, command or confession | Mild contrast | Neutral statement |
| Twist (line 2) | Flips or personalises line 1 | Adds detail | Missing |
| Specificity | Named role, tool, number | Somewhat concrete | Vague |
| The author's proof | Hook or rehook carries their own work or number | Implied | None |
| Clarity | ≤10 words a line, no typos | 11–15 words | Longer, hashtags, link |

Name the past post (from `voice-profile.md`) each hook is modelled on, or "default pattern" if the table is empty.

## Instagram caption (only when asked, or when `channels.instagram` and the request says so)

Use `instagram-posts` (Part 2 — Caption) and lint it with `python3 .claude/skills/instagram-posts/caption.py`: first line is the hook (~125 characters before "more"), one ask ("Full breakdown — link in bio" or the same Comment-KEYWORD CTA), up to 5 hashtags. Facebook can mirror Instagram automatically.

## Repurpose mode — turning something else into a LinkedIn post

Ask for the source and the goal if not given. **Transform, don't paste.**
1. **Extract the spine:** the one claim, story or number worth keeping; keep facts exactly.
2. **Re-hook** with a formula picked by goal; the source's hook rarely survives.
3. **Native fit:** tweet → the hook, argument grows under it · X thread → one flowing post · video/podcast → payoff first (get the transcript if needed) · blog/newsletter → the most quotable claim + the one story that proves it (for the author's own deep posts use `blog-cascade`) · Instagram/TikTok caption → strip emoji/hashtag blocks, add professional stakes · someone else's article → the author's take, source named.
4. **Strip artifacts:** "link in bio", "smash subscribe", other platforms' @-handles, hashtag walls.
5. Apply Steps 2–4. In the approval card show **source → LinkedIn mapping**.

## After posting

Reply to every keyword comment with the DM within a few hours (that keeps the comment count growing) and to every comment in the first 60–90 minutes (`linkedin-reply-handler`); leave 3–5 real comments on others' posts in the 15 minutes before posting (`linkedin-comment-drafter`). Track per post after 48 h: impressions, comments, out-of-network %, profile visits → `tracker/weekly-tracker.csv`.

## Self-check before handing over

| Check | Pass? |
|---|---|
| Covers a detail no other post in the series covers | |
| Goal named; formula chosen for it (2026 caveat respected) | |
| Two-line hook (claim + twist), scored 8+, modelled on a named past post; line one proofread | |
| Rehook is the author's before-state or decision | |
| Body has the author's own proof; outside numbers named and dated; nothing invented; one moment of real stakes | |
| Ends with one CTA in `cta_style` (+ ♻️ Repost line); no link in the body | |
| 10–14 slides, one beat each, source lines, last slide repeats the keyword CTA (carousel posts) | |
| Humanizer pass done; no banned phrases; `author.confidential` respected | |
| No Instagram caption, poll or question-only post unless asked | |

## Output format (the approval card)

```
POST [n] — [detail covered] · [date/time, cadence.timezone]
Goal: [comments / saves / reposts / likes] · Formula: [F# name] · Hook: [n]/10 · modelled on: [past post / default pattern]
Keyword: [KEYWORD] → DM [resource + URL]          (comment_keyword style)
Anchors: [source fact + date] · [work moment / Story Bank item / YOUR LINE]

CAPTION
[caption]

First comment: [link + one line]                  (question / follow styles only)

CAROUSEL — [story / playbook] look, [n] slides
Slide 1: ...
...

Sources: [date · link]
Seed list (optional): [3–5 people to comment on before posting]
```

For a series, list the posts in publishing order first. LinkedIn posting is manual (copy-paste); nothing is published without the author's approval.
