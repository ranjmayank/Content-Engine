# Outline checklist

Every outline (`.claude/references/outline-template.md`) is checked against this list before the author approves it and before any writing starts. Same idea as `blog-checklist.md`: one owner and one severity per rule, reviewers return `quality/review-format.md` JSON, and the same gate applies.

- **Owner** `lint` = `scripts/outline_lint.py` (mechanical, no AI). The other owners are the pipeline agents in **outline mode**.
- **Severity**: `blocker` = can't go to the author as ready · `major` = must be fixed in the revision round · `minor` = fix if cheap · `info` = handed to a reviewer.
- Most outline checks are the early version of a blog check (shown in brackets): catching it in the outline is cheaper than catching it in a 3,000-word draft.

## O — Mechanical (owner: lint)

| ID | Check | Severity |
|---|---|---|
| O01 | Post details table has all 10 fields: Title (H1), Meta title, Meta description, Slug, Primary keyword, Secondary keywords, Search intent, Tier and length, Category and tags, Refresh date | blocker |
| O02 | H1 ≤60 · meta title ≤60 · meta description 140–155 characters (L02–L04) | major |
| O03 | Character counts written in the table match the real counts | minor |
| O04 | Slug lowercase-hyphenated, ≤60 characters, no year, no stop words (L05) | major |
| O05 | Primary keyword in H1, meta title, meta description, slug and at least one H2 (L07) | major |
| O06 | Required sections present: Post details · Site data · Competitors, AI answers and the gap · Fan-out map · The outline · Internal links · Source cards · Still needed — plus **Audit of the current post** for a refresh/update | blocker |
| O07 | Every content H2 has a word budget, and intro + H2s + closing add up to the target length (±15%) (L06) | major |
| O08 | Every content H2 has its opening answer written out (A05) | major |
| O09 | ≥60% of content H2s phrased as questions (L10) | minor |
| O10 | TL;DR planned with 3–5 bullets (L08) | major |
| O11 | FAQ questions written out; count fits the target length (L13) | major |
| O12 | "What to do this week" planned; closing heading present and not "Conclusion" (L12, L14) | major |
| O13 | Internal links table: 2–5 links, each with "Placed in" (L17) | major |
| O14 | Images table: featured image listed; every image has alt text (L23) | major |
| O15 | Every source card has a link, a date and who says it (F01) | blocker |
| O16 | Fan-out map has 5–8 rows (Decode 3–5), and every "where it's answered" points at an H2 or FAQ that exists (A06) | major |
| O17 | AI answers for a Deep post come from at least one real assistant test, dated — or say "Not run: <reason>"; web search is not an assistant test (A15) | major |
| O18 | Numbers in the TL;DR and H2 plans that appear in no source card or site-data row (handed to the fact checker) | info |
| O19 | No leaked prompt text, confidential names or links to chats, Notion, Docs or wp-admin (L25, L28, L30) | blocker |
| O20 | No banned phrases in the planned opening answers and TL;DR (L15) | minor |
| O21 | Source cards have IDs and say where each is used; H2 plans cite source IDs | minor |
| O22 | Approval status recorded (pending, or approved with date and version) | minor |

## OA — Search and answer-engine judgment (owner: seo-aeo-auditor, outline mode)

| ID | Check | Severity |
|---|---|---|
| OA01 | Topic inside `niche.pillars`; the planned format matches the intent and what wins the SERP (A01, A03) | blocker |
| OA02 | Every content H2 is a real reader question backed by fan-out evidence, not a writer's label (A04) | major |
| OA03 | Every opening answer answers its H2 on its own, names the entity, and would be quotable by an AI answer (A05, A07) | blocker |
| OA04 | Every fan-out row is covered, and the gap named under "What this means for the post" is covered by specific H2s (A06, A15) | major |
| OA05 | Title and meta are more specific and click-worthy than the named competitors (A13) | major |
| OA06 | New vs update decision is right; for a refresh, the audit table covers every section and claim of the live post (A02) | major |
| OA07 | Fits its cluster: no re-teaching what sibling posts cover, the same definitions, and FAQs that don't repeat sibling posts' FAQs | major |
| OA08 | Internal links relevant with descriptive anchors, placed in the right section; reverse links listed (A14) | minor |
| OA09 | Cluster owner named and cannibalisation risk checked against the site's own pages for the primary keyword | major |

## OV — Anchors and voice (owner: voice-reviewer, outline mode)

| ID | Check | Severity |
|---|---|---|
| OV01 | Anchor rule: at least 2 of 3 anchors (dated source · work moment · artifact/site number) planned and placed in named H2s (V02) | blocker |
| OV02 | Work moments come from the story bank or the author's published posts; drafted wording is marked "check the wording" and listed under "Still needed" (V10) | blocker |
| OV03 | Generic test: this outline couldn't come from rewording the top results or a glossary page (V03) | major |
| OV04 | Intro plan is problem-led and opens with dated news or the author's own data (V01) | major |
| OV05 | "What to do this week" is one concrete action a team can do this week (V07) | major |
| OV06 | CTA plan follows `cta.mid` and `cta.end` (V09) | major |
| OV07 | Word budgets fit the weight of each question: no padding sections, no big question squeezed into 100 words (V05) | minor |
| OV08 | Outline readiness score (content-feedback dimensions applied to the plan, not prose) ≥ `pipeline.min_voice_score`, no dimension below 6 | major |

## OF — Facts (owner: fact-checker, outline mode)

| ID | Check | Severity |
|---|---|---|
| OF01 | Every number in the outline traces to a source card or to site data with its date window (F01) | blocker |
| OF02 | Each source card was opened and says what the card says; evidence quoted ≤25 words (F02) | blocker |
| OF03 | Every date and year is right; no last year's figure passed off as this year's (F04) | blocker |
| OF04 | Vendor data labelled as vendor data; secondhand figures say who reported them (F03, F09) | major |
| OF05 | Claims about competitors and AI answers are true (e.g. "competitor X repeats the 60% stat") — open the page | major |
| OF06 | Site numbers match `analytics/` data for the stated window (F08) | major |
| OF07 | A source marked "couldn't open" is not used as a fact and is listed under "Still needed" (F10) | blocker |
| OF08 | Cards point to the primary source, not a roundup, where the primary is reachable (F07) | major |

## G — Gate (owner: orchestrator)

The outline is **ready for the author's approval** when lint has 0 blockers and 0 majors and no reviewer has a failed blocker or major. Otherwise the editor revises it once (round 2: lint plus only the reviewers that failed). After round 2 it goes to the author as `needs_review` with the open check IDs. Items only the author can settle (a work moment, a paywalled source, a naming call) make it `needs_input`: they're listed under "Still needed", never guessed.

The author's approval is still required: the gate makes the outline worth approving, it doesn't approve it. A pass is not factual verification of the final post: the draft still goes through its own review. **Any change after approval or after a pass needs a new review.** Round 2 re-runs only the reviewers that failed (default) or all of them (`pipeline.outline_round2: "all"`).
