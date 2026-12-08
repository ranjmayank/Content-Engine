# Blog outline template

The outline the author approves before a Deep post is written. `blog-post` (Step 2) and the `blog-brief` agent write it in exactly this shape; `scripts/outline_lint.py` and the review agents check it (`quality/outline-checklist.md`). Keep the headings as written here — the lint finds sections by them. Bold markers (`**…**`) around headings are fine (a Word or Google Docs export adds them); convert a .docx with `pandoc file.docx -t gfm --wrap=none -o file.md`.

Rules that apply to every part:
- **Every number has a source card** (or is site data with its date window). If it isn't in "Source cards", it can't be in the outline.
- **Work moments come from `.claude/references/story-bank.md`** or a post the author already published. If you draft the wording, mark it *(written for you, check the wording)*. Never invent one — leave a question under "Still needed from you".
- **Write the opening answer of every H2 out in full**, as it will appear in the post. An outline without them can't be checked for A05.
- **Name things:** competitors with links, sources with dates, internal links with the section they go in.
- **Label every heading level** (H1, H2, H3, H4) and never skip one; use H4 only for a real subdivision.
- **Visuals are suggestions only.** Give the concept, placement, size, file name and alt text. Never generate, render or search for images, charts or diagrams while outlining. Tables of research or comparisons are fine.
- **AI answers come from real assistant tests** (ChatGPT, Perplexity, Gemini, Claude, Copilot), with the date, the prompt and the sources it cited. Web search results are not an assistant test: if no assistant was run, write "Not run: <reason>".
- **Approval is recorded**, and any change after approval needs a new review.
- Decode posts use the short version at the end.

---

```markdown
# <Topic> — Outline

<Mon D, YYYY> · <author.name>

<One line: new post or refresh of <URL>. Approve or edit this before writing starts; for a refresh, the URL stays the same.>

## Post details

| Field | Value |
|---|---|
| Title (H1) | <≤60 characters, primary keyword, year only if time-sensitive> |
| Meta title (<N> chars) | <≤60 characters; N = the real count> |
| Meta description (<N> chars) | <140–155 characters; N = the real count> |
| Slug | </lowercase-hyphenated/, ≤60, no year; "(unchanged)" for a refresh> |
| Primary keyword | <one> |
| Secondary keywords | <3–6, comma-separated> |
| Search intent | <informational / commercial / navigational, and what the searcher wants next> |
| Tier and length | <Deep 2,000–3,000 or Decode 400–700; for a refresh, the current length> |
| Category and tags | <pillar · tags> |
| Audience | <who this is for, from niche.audience, narrowed to this post> |
| Refresh date | <30 days for news-led posts, 90 for Deep: the date> |

<One or two lines on any non-obvious choice, e.g. why the year is in the title but not the slug.>

## Site data

| Query | Impressions | Position | CTR | Ranking URL | Window |
|---|---|---|---|---|---|
| <query from Search Console/Bing> | … | … | … | </path/> | <dates> |

<"No matching queries in <window>" if there are none — never invent keyword data; mark inferred keywords as inferred.>

**New or update:** <decision and why>. **Cluster owner:** <which post owns this topic>. **Cannibalisation risk:** <pages that could compete, and how this one differs>. **Nearest existing pages** (new posts): <URL → how this post differs>.

## Audit of the current post
<Refresh or update only. One paragraph: when it was published and updated, and the main reason it needs work, with a dated source.>

| Part of the post | Problem | Action |
|---|---|---|
| <section or claim, quoted> | <no source / out of date / contradicts X / thin> | <cut / replace with <source> / rebuild as / keep> |

## Competitors, AI answers and the gap

<One line: what the top results have in common, and the opening that leaves.>

- **[<Competitor 1>](<url>)** (<date if shown>): <what it covers>. <What it gets wrong or misses>.
- **[<Competitor 2>](<url>)**: …
- **What AI answers say:** see the table below.

### What <engines checked> answered (<date>)

<One line: what they all agree on (the post must cover it too), and whether any cited the site.>

| Assistant | Date | Prompt | Sources it cited | What it covered | What it got wrong or missed |
|---|---|---|---|---|---|
| <ChatGPT / Perplexity / Gemini / Claude / Copilot / Grok> | <date> | <exact prompt> | … | … | … |

<If no assistant could be run: "Not run: <the specific reason>". Web search results are not an assistant test.>

**What this means for the post**
- **The gap they all leave:** <…>. That's H2s <n, n>.
- <Anything worth using as an artifact or a myth to correct, and which H2 it goes in.>

**Our edge (anchors no competitor has)**
1. <Site data: queries, impressions, positions, date window>
2. <An artifact: a test, an audit finding, a screenshot>
3. <Work moments from the story bank>

### Fan-out map

| Sub-question searchers and AI ask | Evidence (GSC impressions, position · PAA · AI answers) | Where it's answered |
|---|---|---|
| <question> | <"query" 141, pos 57.2 · or PAA · or AI answer> | H2 1 |

## The outline

**Role of this post:** <hub or spoke of which cluster; which posts it links out to for depth; use the same definitions and terms as those posts and don't re-teach what they cover.>

**Intro (about <N> words), problem-led.** <The news hook with its date and source → the turn (site data or a work moment) → primary keyword in the first 100 words → what the reader gets.>

**TL;DR box (<3–5> bullets)**
- <A complete, citable sentence with its source and date in brackets>

### H2 1: <Real reader question from the fan-out map> (~<N> words)
- **Target query / intent:** <the query or question this H2 answers>
- **Opening answer:** <1–2 standalone sentences, written out as they'll appear>
- **H3: <sub-question>.** <Fact (source, date)>. <What it means>.
- **Visual:** <table / diagram / screenshot, and where>
- **Work moment:** <from the story bank, or *(written for you, check the wording)*>
- **Anchors:** <source · work moment · artifact> · **Sources:** <S1, S3>
- **H4** (only for a real subdivision under an H3): <label and what it covers>
- **Links:** <internal link anchor → post>

### H2 <n>: What to do this week (~<N> words)
<One concrete action a team can do this week, and how to check it worked.>

### FAQ (<N> questions, visible on the page and in schema)
1. <Question from the fan-out map that didn't get an H2>

<One line confirming these don't repeat FAQs on sibling posts in the cluster.>

### Closing: <useful heading, never "Conclusion"> (~<N> words)
<The takeaway and what to watch next.>

**CTA:** mid-post <cta.mid>; at the end <cta.end>.

## Links, images and sources

### Internal links

| Anchor text | Links to | Placed in |
|---|---|---|
| <descriptive anchor> | </path/> | H2 1 |

**Reverse links to add:** <older post → anchor text → this post>

### Images (suggestions only — nothing is generated at the outline stage)

| Image | Size | Alt text | File name |
|---|---|---|---|
| Featured / OG: <brief; text-free if the theme overlays the title> | 1200×630 | <alt> | <slug-featured.png> |
| In-post, after H2 <n>: <brief> | <size> | <alt> | <file> |

### Source cards

| ID | Source | Date | Who says it | Opened | Key facts | Evidence (≤25 words) | Limitations | Used in |
|---|---|---|---|---|---|---|---|---|
| S1 | [<Title>](<url>) | <date> | <official / vendor / independent / journalist / secondhand> | <yes / headline only / no> | <exact numbers> | "<quote>" | <vendor data, correlation, couldn't open — confirm before publishing> | <H2 1, TL;DR> |
| S2 | Site data: <Search Console / GA4 for URL> | <date window> | First-party | yes | <numbers> | — | <window> | <H2 4> |

### Still needed from you before writing
- Approve or edit this outline
- <Each work moment to confirm, each source only the author can open, each decision>

**Approval:** pending · <or: approved on <date> by <name>, version <v>>
```

---

## Decode version (400–700 words)

Keep: Post details · Competitors, AI answers and the gap (2–3 lines, AI answers table optional) · Fan-out map (3–5 rows) · The outline (intro, TL;DR, 2–3 H2s with opening answers, What to do this week, 2–3 FAQs, closing) · Internal links · Source cards · Still needed. Drop: Audit (unless it updates a post), Images beyond the featured image, Role of this post.
