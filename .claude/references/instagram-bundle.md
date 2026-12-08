# Instagram skills — shared guide

Adapted from **instagram-agent-skill** by Jake Schincariol (MIT licence, github.com/Jakeschincariol/instagram-agent-skill; licence text in `LICENSE-instagram-agent-skill.txt`). The skills keep their structure and their five tools; this file says how they run in this engine, the same way `linkedin-bundle.md` does for the LinkedIn skills. Where an original line mentions `~/.claude/instagram/`, a `/ig-…` command or the original pack, read this file instead.

**Read `engine.config.json` first** — `author`, `brand` (incl. `brand.handles.instagram`), `niche`, `voice`, `colors`, `hashtags`, `author.confidential`, and the `instagram` block below. "The author" means `author.name`.

## Which skill for which job

| Job | Skill | LinkedIn twin |
|---|---|---|
| Write a carousel or a single-image post, and its caption | `instagram-posts` (+ `caption.py`) | `linkedin-posts` |
| Write a Reel script from any idea: 3 hooks from 26 formulas, scored, script, on-screen text, timed beat sheet | `instagram-reels` (+ `hooks.json`, `hookscore.py`, `beats.py`) | — |
| Turn a blog post into a finished Reel video (voice, captions, motion graphics) | `reel` (uses the `instagram-reels` hook scorer and beat timer) | — |
| The day's Stories: frames, stickers, the DM funnel | `instagram-stories` | — |
| Remove AI tells and score a draft (5 checks) | `instagram-humanizer` (+ `humanize.py`, `detect.py`, `slop.json`) | `linkedin-humanizer` |
| Comment on someone else's post or Reel | `instagram-comment-drafter` | `linkedin-comment-drafter` |
| Reply to comments under your own post | `instagram-reply-handler` | `linkedin-reply-handler` |
| Keyword delivery, first DM, collab pitch, two follow-ups | `instagram-dm` | `linkedin-thread-monitor` (follow-ups) |
| Find what's working in the niche; build a swipe file | `instagram-viral-research` (+ `swipe.py`) | `linkedin-hook-extractor` |
| Post-mortem on your own posts | `instagram-analytics` | `linkedin-engager-analytics` |
| Score and rewrite the profile (100-point rubric) | `instagram-profile-optimizer` (+ `rubric.json`) | `linkedin-profile-optimizer` |
| One long asset (video, podcast, newsletter, call) → a week of posts | `instagram-repurpose` | `linkedin-posts` (repurpose mode) |
| Plan the week (all channels) | `weekly-plan` | `weekly-plan` |
| Turn a finished blog post into its distribution set | `blog-cascade` | `blog-cascade` |
| Check the day's Instagram drafts against the blog's verified facts | `/cascade-review` (`format-reviewer`, format `instagram` or `reel`) | same |
| Interview the author for real stories and numbers | `linkedin-interviewer` → `story-bank.md` (shared) | same |

## Settings

Optional, in `engine.config.json` (defaults shown):

```json
"instagram": {
  "keyword_cta": true,          // "Comment KEYWORD" asks, delivered by instagram-dm
  "default_keyword": "",        // e.g. "GUIDE"; else one is picked per post
  "hashtags_max": 5,            // Instagram's cap per post since 18 Dec 2025
  "reels_per_week": 3,
  "posts_per_week": 2,          // carousels / single images
  "stories_per_day": [3, 5],
  "reel_seconds": [15, 45],
  "wpm": 165,                   // your speaking pace; beats.py --wpm
  "on_camera": "faceless"       // faceless / to-camera / voiceover
}
```

## Files

| File | Who writes it | Who reads it |
|---|---|---|
| `.claude/references/voice-profile.md` → "Instagram" section | the author, or `instagram-reels` from 3 of their Reels | every Instagram skill |
| `.claude/references/story-bank.md` | `linkedin-interviewer` | every skill that needs a number or a story |
| `content/instagram/<date>-<slug>-reel.md`, `-carousel.md`, `-post.md`, `-stories.md` | the writing skills | the author, `/cascade-review` |
| `content/instagram/_data/swipe.md` | `instagram-viral-research` | `instagram-reels`, `weekly-plan`, `instagram-analytics` |
| `content/instagram/_data/log.md` | the writing skills, on approval (date · format · hook formula · first line) | `instagram-analytics` |

**The tools live in the skill folders and run from the repo root**, standard library only, no network:
`python3 .claude/skills/instagram-reels/hookscore.py hooks.txt` · `…/instagram-reels/beats.py script.txt --target 30 --wpm <instagram.wpm>` · `…/instagram-posts/caption.py caption.txt --keywords "a,b"` · `…/instagram-humanizer/humanize.py draft.txt --report` · `…/instagram-humanizer/detect.py draft.txt` · `…/instagram-viral-research/swipe.py captured.tsv --out content/instagram/_data/swipe.md`.

## Rules for every Instagram skill

1. **Draft-only.** No skill posts, schedules, likes, follows, comments or sends. The author posts, or queues it in a scheduler they connected (`integrations.postzen`) after approving the exact text.
2. **No automation that breaks Instagram's terms.** No scraping at volume, no logging in for the author, no bulk or scheduled DMs to people who didn't interact first. Keyword auto-replies through Instagram's own tools or an approved partner are fine.
3. **Never invent proof.** Numbers, clients, results and stories come from the story bank, the site's data or a dated source. Missing → `{{your number}}` and a question for the author.
4. **Facts from the blog stay the blog's facts.** A Reel or carousel made from a post uses only what the approved post (and its fact check) says.
5. **Respect `author.confidential`** everywhere, including comments and DMs.
6. **Hashtags:** up to `instagram.hashtags_max`, as topic labels, never `#viral`/`#fyp`. Search terms go in the caption as words.
7. **No links in captions.** Bio, Story link sticker, or DM.
8. **Run `instagram-humanizer`** on every caption, script, comment, reply and DM before showing it. Show the cleaned text and the score, never the score alone. Its five checks are local heuristics, not GPTZero or any other detector: never tell the author text is "undetectable".
9. **The voice floor** is `linkedin-bundle.md` → "Voice rules" (em-dash cap, capitalised names, no AI vocabulary, `voice.banned_phrases`), plus spoken lines the author can actually say.

The reach claims in these skills (hashtag cap, sends as the strongest signal, the 125-character fold, safe zones) come from Instagram's own announcements and creator reporting as of late 2025; check them against the author's own numbers with `instagram-analytics` before treating them as rules.
