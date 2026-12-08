# Format checklists — LinkedIn, Medium, Reel

Checked by the `format-reviewer` agent after the blog post for the day is final. Same review format as the blog (`quality/review-format.md`), same severities (`blocker` / `major` / `minor`), same gate: 0 failed blockers and majors, at most 2 rounds.

Each format's skill owns the detail. The rows here are that skill's own self-check table, given IDs and a severity so a reviewer can fail them. If the skill's self-check changes, change the matching rows here.

## CF — Cross-format checks (every format)

| ID | Check | Severity |
|---|---|---|
| CF01 | Every fact and number matches the approved blog's fact check (`final.md` + `reviews/*-facts.json`); nothing the blog dropped as unverified comes back | blocker |
| CF02 | Covers a different detail or angle than the blog and the other formats (not a reword) | major |
| CF03 | Links back to the blog's real published URL (or the planned slug, flagged in `needs_input` until it's live) | major |
| CF04 | No banned phrases; no leaked prompt text; no placeholders except `[YOUR LINE: …]` routed to `needs_input` | blocker |
| CF05 | Nothing confidential (`author.confidential`, `pipeline.confidential_terms`) | blocker |
| CF06 | Lessons in `.claude/references/lessons.md` respected | major |

## LI — LinkedIn post / carousel (skill: `linkedin-posts`, audit: `linkedin-humanizer --mode audit`)

| ID | Check | Severity |
|---|---|---|
| LI01 | Goal named; formula chosen for that goal | minor |
| LI02 | Hook works alone in ~140 characters; no question, no "I", no "Here's what/how" | major |
| LI03 | Rehook raises stakes without giving the answer | major |
| LI04 | Specific numbers with the source named in the text; none invented | blocker |
| LI05 | 2 of 3 anchors (or `[YOUR LINE]` marked); one moment of real stakes | major |
| LI06 | Density: ≤1 contrast, ≤1 triple, no reveal bridges; em dashes within the cap | major |
| LI07 | One CTA; specific question or follow prompt; no bait closers | major |
| LI08 | No link in the body; link drafted for the first comment | major |
| LI09 | 0–3 hashtags on LinkedIn; 3–5 on Instagram | minor |
| LI10 | Carousel: one idea per slide, ≤20 words, source footers | major |
| LI11 | linkedin-humanizer audit score passes (its `audit-checklist.md`), AI tells scrubbed | major |

## ME — Medium article (skill: `medium-article`)

| ID | Check | Severity |
|---|---|---|
| ME01 | Different opening and angle from the site post (not a reword) | major |
| ME02 | 4–8 external sources read and linked; every number dated and sourced | blocker |
| ME03 | 2 of 3 anchors | major |
| ME04 | First 3 lines create a reason to keep reading | major |
| ME05 | Clear point of view, stated and defended | major |
| ME06 | 1–2 natural links to the site (`brand.site`) | major |
| ME07 | Ends with a takeaway + a question for responses | minor |
| ME08 | Title specific, under ~70 characters, not clickbait; one-line subtitle | minor |
| ME09 | 1,200–2,000 words; subheadings 3–6 words; paragraphs 1–4 sentences | minor |
| ME10 | 5 tags, most specific first; publish note says Import Story 2–3 days after the site post (canonical) | minor |

## RE — Reel script + caption (skill: `reel`, style: `style.md`)

| ID | Check | Severity |
|---|---|---|
| RE01 | Built from the blog; every fact sourced and dated; nothing invented | blocker |
| RE02 | Story format fits the content (the skill's Step 2 table) | minor |
| RE03 | Hook passes all four S's; text, spoken and visual hooks land in 1–2 seconds | major |
| RE04 | Lock-in uses at least one tactic | major |
| RE05 | At least two non-obvious body blocks (one contrarian), unless it's a Short | major |
| RE06 | Rehook between body blocks flows naturally | minor |
| RE07 | One idea per sentence; simple words; on-screen text ≤8 words | major |
| RE08 | Length fits the type (Short / Standard / Long) | minor |
| RE09 | CTA: one sentence, "Comment KEYWORD", says what they get; DM message + UTM link ready | major |
| RE10 | Caption: hook + "Comment KEYWORD" in the first ~125 characters; "Sources: who, date"; 3–5 hashtags | major |

## IG — Instagram carousel / post + caption (skill: `instagram-posts`, tools: `caption.py`, `instagram-humanizer`)

| ID | Check | Severity |
|---|---|---|
| IG01 | Cover is the hook in 6 words or fewer, legible at grid size | major |
| IG02 | 6–10 slides; one idea per slide, headline 3–7 words, ≤25 words under it; slide 2 stands alone | major |
| IG03 | Recap slide readable with no context (the one people send); handle on every slide; slides numbered | minor |
| IG04 | One ask on the last slide and in the caption (save, comment KEYWORD, or follow) | major |
| IG05 | `caption.py`: no FAIL; the first ~125 visible characters carry the hook (post) or the ask (Reel caption) | major |
| IG06 | Up to `instagram.hashtags_max` (5) specific hashtags; no `#viral`/`#fyp`; search terms in the caption as words | minor |
| IG07 | No link in the caption (bio, Story link sticker or DM) | major |
| IG08 | `instagram-humanizer` `detect.py`: PASS (overall ≥70, no check below 55) | major |
| IG09 | Alt text written for the cover (and every image) | minor |
| IG10 | Every number from the blog's verified facts or the story bank; `{{your number}}` routed to `needs_input` | blocker |

