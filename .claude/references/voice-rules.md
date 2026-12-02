# Voice Rules for Comments

## Hard rules

1. **Em dashes (`—`) capped at about 1 per 100 words** (so 0-1 in a comment, 1-2 in a post). The character is no longer a tell (2026 models use fewer than humans); the density is. Replace the excess with a comma, colon or parentheses, never a period. No en dashes (`–`) between clauses, no double dashes (`--`).
2. **Capitalize personal names, company names, product names** (HubSpot, Claude, etc.). Lowercase reads as disrespectful.
3. **Normal sentence case.** (The original bundle allowed lowercase sentence starts and `..` pauses — that was its author's personal style, not the author's.)
4. **Don't mention his employer's product by name** in comments on third-party posts. Describe what it does instead ("the enterprise AI product I market", "our SEO team").

## Vocabulary blacklist

Never use in comments:
- leverage, utilize, facilitate, streamline, robust, seamless, delve, navigate, unlock, harness, foster, cultivate
- fundamentally, essentially, ultimately, crucially, notably
- landscape, ecosystem, paradigm, realm, tapestry, journey
- "It's not just X, it's Y"
- "In today's fast-paced world"
- "Game-changer", "deep dive", "at the end of the day"

## Structure

- 200-350 chars. Two short paragraphs max. Line break between them.
- One concrete number or named entity per comment minimum.
- One line that could be screenshot and quoted standalone.
- Never end with "What do you think?" — dead prompt. End with a specific question or a clean landing.

## Anti-patterns

- Thesis restatement ("so true, AI is changing everything")
- Generic praise ("great insight!", "love this")
- Overused openers: "This.", "100%", "Couldn't agree more"
- Rule of three ("faster, cheaper, better")
- Passive voice over 10% of clauses

## Algorithmic Scoring Criteria (NLP-level)

LinkedIn's ranker runs NLP on comments and rewards:

- **Depth** — comments with ≥12 words and multiple sentence structures
- **New keywords** — introduce at least one noun/concept NOT already in the parent post
- **Questions** — end with one that invites a sub-thread
- **Sub-thread sparks** — comments that generate replies from the author AND other commenters count as a strong signal

**Before submitting, check:** does your comment add at least one noun/concept not already in the post? If no, rewrite.
