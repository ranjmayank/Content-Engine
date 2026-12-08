# Voice & Brand Profile

Your voice, niche and rules in one place. Fill this once (or let `linkedin-humanizer --mode profile` build it from 3–5 of your real posts), and every writing skill reads it before drafting, so you stop re-explaining who you are on every request. `engine.config.json` already holds the basics (author, audience, pillars, voice, banned phrases); this file adds what only your real posts can show.

> **It is a file in your repository, so git carries it.** Keep your engine repo private if you fill it, or add `.claude/references/voice-profile.md` to `.gitignore`.

Skills only load this profile when `filled: yes` below. Until then drafts use `engine.config.json` → `voice` and the shared rules in `linkedin-bundle.md`.

## Status

- filled: no
- source: (your real posts / LinkedIn export / hand-written)
- updated: (date)

## 1. Voice fingerprint

- Sentence rhythm:
- Signature openers (two-line hook pattern you use: claim → twist?):
- Rehook pattern (your before-state / decision?):
- Punctuation and list habits (→, •, 👉, ❌/✅?):
- Words and phrases you use a lot:
- Words and phrases you NEVER use:
- Emoji:
- Formatting (hook → rehook → body → lesson → CTA?):

## 2. What worked on your profile

Fill from your own LinkedIn analytics (per-post "View analytics" or the .xlsx export) — `linkedin-engager-analytics` and `linkedin-hook-extractor` can do it for you. The writing skills model new hooks on these.

| Post (hook) | Format | Reactions | Comments | Why it worked |
|---|---|---|---|---|
| | | | | |

Rules that come out of it (e.g. "comment-keyword CTA gets 10× the comments", "carousels beat link posts"):

-

## 3. Who you are and who you write for

- You are: (from `author.role_line`, in your words)
- Audience (ICP):
- Content pillars: (from `niche.pillars`)

## 4. Hard rules (always / never)

- Always:
- Never:

## 5. Links and CTA

- Primary link: (your site)
- CTA style: comment-keyword ("💬 Comment KEYWORD and I'll send you…", link by DM) / engagement question / follow for the series
- Where links go: first comment or DM — never the body

## 6. Signature examples

Paste 2–4 of your real lines or short posts.

-

## 7. Brand assets (for visuals)

- Handles: (from `brand.handles`)
- Colours: (from `colors`)
- Fonts:
- Visual tool: (Canva brand kit / other)
- Carousel looks you use (e.g. "story": dark gradient, short first-person lines · "playbook": light, highlighted title, name badge):

## 8. Instagram (on camera and in captions)

Read by every `instagram-*` skill. Scripts have to be said out loud, so a line you'd never say is a retake, not a draft. Faster: send Claude three of your own Reels or captions and say "fill my Instagram voice from these".

- Handle: (from `brand.handles.instagram`)
- On camera I am: (fast and loud / dry / calm / funny / deadpan)
- Face on camera: (always / sometimes / faceless) · Voiceover or to-camera:
- Pace (words per minute, if timed; most people 150–200): → also `instagram.wpm`
- Words I actually say:
- Words I'd never say out loud:
- Swearing: (yes / mild / no) · Emoji in captions: (never / one, rarely / freely)
- Three of my Reels or captions that sound most like me: (paste)
- My positions (3–5 things I believe that some of my audience doesn't):
- My keyword CTA, what it sends them, where my link goes:
