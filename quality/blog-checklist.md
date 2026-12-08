# Blog quality checklist

The single list every blog draft is checked against. Every rule in `.claude/skills/blog-post/SKILL.md`, `.claude/skills/content-feedback/SKILL.md` and `CLAUDE.md` that applies to a blog draft has one row here, one owner and one severity.

- **Owner** says who checks it. `lint` = `scripts/seo_lint.py` (mechanical, no AI). The other owners are agents in `.claude/agents/`.
- **Severity**: `blocker` = can't be handed over as ready · `major` = must be fixed in the revision round · `minor` = fix if it's cheap, never worth a third round.
- If a rule changes in the skill, change it here too (and in the lint script if the owner is `lint`). Two copies that disagree are worse than one.
- Site-specific values (your domain, banned phrases, confidential names, out-of-scope terms, link ranges) come from `engine.config.json` — `brand`, `voice` and the `pipeline` block — not from this file.
- Add your own rules at the end of a section with the next free ID; never renumber.

## L — Mechanical checks (owner: lint)

| ID | Check | Severity |
|---|---|---|
| L01 | Header has Slug, Meta title, Meta description, Primary keyword, Tier, Category, Last updated, Author | blocker |
| L02 | Meta title ≤60 characters | major |
| L03 | Meta description 140–155 characters | major |
| L04 | One H1, ≤60 characters | major |
| L05 | Slug lowercase-hyphenated, ≤60 chars, no year, no stop words | major |
| L06 | Length fits tier: Deep 2,000–3,000 · Decode 400–700 words | major |
| L07 | Primary keyword in H1, first 100 words, an H2, meta title, meta description, slug | major |
| L08 | TL;DR blockquote right after the intro, 3–5 bullets | major |
| L09 | Intro length (Deep ~100–180 words) · L09b intro doesn't open with a definition | minor · major |
| L10 | ≥60% of body H2s phrased as questions | minor |
| L11 | H2 sections roughly 100–300 words (flags <60 or >400) | minor |
| L12 | "What to do this week" section present | major |
| L13 | FAQ count fits length (<500: 2–3 · 500–1k: 3–5 · 1–2k: 5–7 · 2k+: 7–10) | major |
| L14 | Closing heading isn't "Conclusion" | minor |
| L15 | No banned phrases (skill defaults + `voice-rules.md` + `voice.banned_phrases`) | major |
| L16 | No context-dependent phrases ("as mentioned above"…) | major |
| L17 | Internal links to the site in the body (`pipeline.internal_links`, default 2–5) | major |
| L18 | External links in the body (`pipeline.external_links`, default Deep 3–6 · Decode 3–5) | major |
| L19 | No placeholders (`[YOUR LINE]`, TODO, TBD, `[link]`, `](#)`) | blocker |
| L20 | Figures with no link in the same paragraph (handed to the fact checker) | info |
| L21 | Author block + Last updated date | major |
| L22 | FAQPage JSON-LD (if present) = on-page FAQs, word for word | blocker |
| L23 | Every in-body image has alt text | major |
| L24 | Deep post has an original table/visual | minor |
| L25 | No confidential names (`pipeline.confidential_terms` → `pipeline.confidential_replacement`) — skipped if the list is empty | blocker |
| L26 | No out-of-scope terms (`pipeline.out_of_scope_terms`) — skipped if the list is empty | major |
| L27 | Em dashes ≤1 per 100 words | minor |
| L28 | No leaked prompt or assistant text ("to match your instruction", "as an AI", "here is the revised"…) | blocker |
| L29 | Heading levels don't skip (no H2→H4) | major |
| L30 | No links to drafts, chats or private tools (claude.ai, Notion, Google Docs, wp-admin, previews) | blocker |
| L31 | No cut-off sentences (prose paragraph ending without punctuation) | major |

## A — SEO / AEO judgment (owner: seo-aeo-auditor)

| ID | Check | Severity |
|---|---|---|
| A01 | In one of `niche.pillars`, nothing from `niche.out_of_scope` | blocker |
| A02 | Site data used: matching Search Console queries answered as H2/FAQ; new-post-vs-update decision stated in the brief | major |
| A03 | Search intent matched: the post answers what the searcher of the primary keyword wants, in the format that wins the SERP | major |
| A04 | Every body H2 is a real reader question from the fan-out map (not a writer's label) | major |
| A05 | Every H2 opens with a 1–2 sentence direct answer that works with no other context (no "Direct answer:" label, no blockquote) | blocker |
| A06 | Every fan-out sub-question in the brief is answered in an H2, H3 or FAQ | major |
| A07 | Entity named in every section; no passage depends on an earlier one ("it", "this tool", "the update") | major |
| A08 | Key terms defined in one sentence on first use ("[Term] is a [category] that [does what]") | minor |
| A09 | Changeable facts dated ("as of…", "announced on…") and attributed inside the sentence | major |
| A10 | Each H2 has at least one specific, sourced, quotable line | minor |
| A11 | One name per concept, used consistently | minor |
| A12 | FAQ answers are 2–4 sentences, standalone, non-generic, and use fan-out questions that didn't get an H2 | major |
| A13 | Title and meta would earn the click against the current top results (specific, not generic) | major |
| A14 | Internal links are relevant, with descriptive anchors; reverse links from older posts listed | minor |
| A15 | The post covers the gap the brief found (what top results and AI answers miss) | major |
| A16 | Schema notes (BlogPosting, FAQPage, BreadcrumbList) match visible content | major |

## V — Voice, quality and E-E-A-T (owner: voice-reviewer, using content-feedback)

| ID | Check | Severity |
|---|---|---|
| V01 | Intro is problem-led, opens with the news and why the reader should care, ends with what they'll get | major |
| V02 | Anchor rule: at least 2 of 3 anchors (dated source · real work moment · real artifact/site number) | blocker |
| V03 | Generic test: couldn't have been written without this week's reading or the author's job | major |
| V04 | No AI tells: stacked triads, staccato fragments, "It's not X, it's Y", reveal bridges, performed sincerity | major |
| V05 | Depth fits the topic: no padding, no real explanation squashed into one-liners | major |
| V06 | Practitioner voice: strategic but practical, direct, slightly conversational, proof-led | minor |
| V07 | "What to do this week" is one concrete action a team can do this week | major |
| V08 | Closing section gives the takeaway in 2–3 sentences and what to watch next | minor |
| V09 | CTAs follow `cta.mid` and `cta.end`; no invented signup URLs; never a confidential product | major |
| V10 | Work moments written as lessons, not a job diary; nothing from `author.confidential` | major |
| V11 | content-feedback scorecard: overall ≥ `pipeline.min_voice_score` (default 8) and no single dimension below 6 | major |

## F — Facts and sources (owner: fact-checker)

| ID | Check | Severity |
|---|---|---|
| F01 | Every number has a dated source linked in the same paragraph or table | blocker |
| F02 | The source was actually opened and says what the sentence says (evidence quoted ≤25 words) | blocker |
| F03 | Vendor claims labelled as vendor claims; independent findings kept apart | major |
| F04 | Year/date correct on every figure (no last year's number presented as this year's) | blocker |
| F05 | News peg is ≤5 days old; older material only supports | major |
| F06 | No invented numbers or examples; hypotheticals labelled "illustrative" with no fake statistics | blocker |
| F07 | External links go to the primary source (announcement, report, paper), not a roundup, when the primary is reachable | major |
| F08 | Site numbers (Search Console, GA4) carry their date window and match `analytics/` data | major |
| F09 | Secondhand figures say who reported them ("as reported by <publication> on 2 Dec") | major |
| F10 | Anything that can't be verified is removed, softened to what's verified, or listed in `needs_attention` | blocker |

## G — Gate (owner: orchestrator)

The draft is **ready for the author** when:

1. Lint: 0 blockers, 0 majors.
2. Reviewers: 0 failed blockers, 0 failed majors across A, V and F.
3. V11 score ≥ `pipeline.min_voice_score` (default 8).

Otherwise:

- **Round 2** (`pipeline.max_rounds`, default 2) — the editor fixes everything failed, then lint plus only the reviewers that had failures run again.
- **Stop after round 2.** Whatever is still failing is handed over as `needs_review` with the open check IDs listed. A third round mostly flattens the voice.
- **Capped by inputs** — V11 (score) and V02 can't rise above ~6 while the work moment is a placeholder and the sources are unverified. When those are the only reasons V11 fails, treat it as `needs_input`, not `revise`: another editing round can't fix missing inputs.
- **`needs_input`** — when the only failures need the author (a `[YOUR LINE]` work moment, a source only he can open, a naming decision), stop immediately and list the exact questions. Never fill those by guessing.
