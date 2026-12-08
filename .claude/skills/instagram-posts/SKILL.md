---
name: instagram-posts
description: Write Instagram feed posts for the author in engine.config.json — carousels (the cover that earns the swipe, slide-by-slide copy, 1080x1350 files) and captions (the line that survives the "... more" cut, one ask, search terms, up to five hashtags), linted with caption.py before they go out. Use when the user asks for an Instagram post, carousel, caption, swipe post, hashtags, or to turn a blog post or idea into an Instagram post. For Reels use instagram-reels; for Stories use instagram-stories.
---

> **Where files are:** engine files (`.claude/references/`, `quality/`, `scripts/`, `templates/`, other skills) are in this repo — or under `${CLAUDE_PLUGIN_ROOT}` when the engine is installed as a plugin. Your own files (`engine.config.json`, `content/`, `analytics/`, `scanner/`, and the `story-bank.md`, `voice-profile.md`, `lessons.md`, `standing-answers.md` you fill in `.claude/references/`) live in the current project; a project copy always wins, and anything you write goes to the project.


# Instagram posts — carousels and captions

**First, read `engine.config.json`** (write in `niche.language`): `brand` (incl. `brand.handles.instagram`), `author`, `niche.audience`, `voice`, the `instagram` block, `hashtags`, `colors` and `author.confidential`. Then `.claude/references/instagram-bundle.md` (shared rules, where files live, what never to do). The author's voice is `.claude/references/voice-profile.md`; real proof comes only from `.claude/references/story-bank.md`. If `engine.config.json` is missing, run `engine-setup` first.

*Adapted from instagram-agent-skill (ig-carousel + ig-caption) by Jake Schincariol (MIT) — see `instagram-bundle.md`.*

The Instagram counterpart of `linkedin-posts`. One topic, one post: a carousel with its caption, or a single image with its caption. For a blog post, take the facts only from the approved post and its sources (the `format-reviewer` checks this in `/cascade-review`).

**Hashtags:** at most `instagram.hashtags_max` (default 5, Instagram's cap since 18 Dec 2025), picked from `hashtags` in the config when they fit. **Keyword CTA:** when `instagram.keyword_cta` is true, the ask is "Comment {KEYWORD}" (one word, sayable) and the DM is drafted with `instagram-dm`.

**Save** drafts as `content/instagram/<date>-<slug>-carousel.md` (or `-post.md`), and log approved posts in `content/instagram/_data/log.md` (date · format · hook formula · first line) so `instagram-analytics` has a history.

## Part 1 — Carousel

Carousels are the highest-dwell format on the grid, because a swipe is an
interaction and a scroll is not. They also get a second chance: Instagram can
show a carousel again starting from a later slide to someone who did not engage
the first time, so slide two has to stand on its own as well.

The format rewards one idea broken into steps. It punishes a caption cut into
pieces.

### When to use it instead of a Reel

Use a carousel when the idea has **sequence and needs to be re-read**: steps, a
framework with parts, a before and after, a list worth screenshotting. Use a
Reel when the idea has motion, a face, or a payoff that has to be seen
happening.

If the idea is one claim, it is neither. Hand it to `instagram-reels` and say so.

### Structure

6 to 10 slides. The cap is 20 and 20 is almost always a book nobody finishes.
Under 5 and the swipe never starts.

```
1         COVER     the hook. 6 words or fewer, at a size that is legible in
                    the grid at thumbnail. One line of promise under it.
2         THE STAKE why this matters, in one sentence. This slide is also a
                    second cover, so it cannot be setup.
3 to N    ONE IDEA PER SLIDE. A headline of 3 to 7 words, at most 25 words
                    under it. If a slide needs a paragraph, it is two slides.
N+1       RECAP     the whole thing as a list. This is the screenshot slide.
LAST      CTA       one action. Save, comment a keyword, or follow. One.
```

### Slide copy rules

- **The cover is 80% of the result.** Six words. Big. Nothing on the deck saves
  a cover nobody swipes.
- **Design for the grid crop.** The profile grid crops to a portrait rectangle
  that is taller than it is wide, and the exact ratio has moved more than once.
  Build at 1080x1350 and keep the cover text well inside the middle, clear of
  the outer 120 pixels on every side, and the crop stops mattering.
- **Number the slides** (3/8). Completion goes up when people can see the end.
- **No slide is a paragraph.** If it cannot be said in 25 words, split it.
- **The recap slide is the one people screenshot and send.** Sends are the
  strongest signal you can earn. Make it standalone and readable with no
  context.
- **The handle on every slide**, small, bottom corner. Screenshots travel
  without you.
- **Alt text on the cover at minimum.** It is read by screen readers and by
  Instagram.

### Building the files

Instagram wants 1080x1350 (4:5), JPEG or PNG, up to 20 items. Build it as HTML
and print each slide:

```bash
# one <section> per slide, 1080x1350, page-break-after: always
# then Chrome headless --print-to-pdf, or any HTML-to-image you already use
```

Write the HTML with `width:1080px; height:1350px`, a single accent colour, and
type no smaller than 32px, because this is read on a phone at a third of its
real size. If the project has a brand skill or a design system, use it and do
not invent a palette.

### Output

The slide-by-slide copy first, as a numbered list the user can read in ten
seconds and edit before anything is rendered. Then the **caption**, which for a
carousel is Job B in Part 2 below: the caption is doing work here, because the
cover has already used its six words.

Run both through `instagram-humanizer`. Build the files only after the author approves the
copy (HTML at 1080x1350 in the brand `colors`, or Canva with the brand kit if `integrations.canva`).

```
CAROUSEL  ·  8 slides

1  COVER   THE $18,000 CLAUSE
           One line I now put in every contract.
2  STAKE   I approved the work. They asked for the money back nine days later.
3          WHAT IT SAYS
           Payment on delivery, not on approval.
...
7  RECAP   All four lines, in order.
8  CTA     Comment CONTRACT and I will send the full clause.

Caption: Job B, hook in line 1, one ask, 3 tags.
```

Nothing is uploaded. The user posts it.

## Part 2 — Caption

One tool lives in this folder and it runs:

```bash
python3 .claude/skills/instagram-posts/caption.py caption.txt
python3 .claude/skills/instagram-posts/caption.py caption.txt --keywords "client proposals,agency pricing"
```

It prints the caption the way the feed prints it: the first 125 characters in a
box, everything else behind the tap. Read that box before you read anything
else you wrote.

### First, decide which job this caption has

This is the decision that ruins captions when it is skipped.

**Job A: the video already hooked them.** A Reel carries its own hook in the
first two seconds, spoken and on screen. The caption is not a second hook and
competing with the video is how you lose both. Its job is the ask, the context
that makes the ask make sense, and the words people search.

**Job B: the caption is the content.** A photo, a single image, a carousel
cover that opens a loop. Here line one is the hook and it works exactly like a
Reel hook: concrete, short, and cut off at a cliff rather than mid-clause.

Ask which one you are writing. If the user has a Reel with a strong hook,
write A and say why.

### The shape

```
Line 1      125 characters of visible space. Job A: the ask, plainly.
            Job B: the hook.
            Never a greeting, never a hashtag, never an emoji as the first
            character.
Body        short paragraphs, one line of white space between each. Two to six
            of them. This is where the search terms live.
The ask     one. Comment a keyword, save it, or DM. One.
Hashtags    up to five, on their own line at the bottom, or none.
```

Limit is 2,200 characters and almost nothing needs 2,200. A caption that earns
the tap and then delivers 600 characters beats one that delivers 1,800.

### Hashtags, honestly

Hashtags are not a reach lever any more, and the platform has now said so with
a product change. **Instagram capped hashtags at five per post on 18 December
2025**, down from thirty, telling creators that "using fewer (up to 5) more
targeted hashtags, rather than many generic ones" performs better. Adam Mosseri
had already said in February 2025 that hashtags do not work to increase reach
and are a label, not a distribution lever.

So: up to five, specific, as topic labels. If the user has a block of twenty
saved in their notes app, that block is now dead weight and the linter will
fail it.

`#viral`, `#fyp`, `#explorepage`, `#foryou` describe nothing. Cut them.

### Search terms matter more than hashtags now

Instagram search reads the caption text. So the phrase the user wants to be
found for goes in the caption as a phrase a human would type, in a sentence
that reads normally. "Client proposals" as words in line three, not
"#clientproposals" in a block at the bottom.

Ask for two or three of those terms, then pass them to the linter:

```bash
python3 .claude/skills/instagram-posts/caption.py draft.txt --keywords "client proposals,agency pricing"
```

### Rules

- **No link in the caption.** Captions are not clickable. A URL in the body is
  dead text that says "I do not use this platform". Bio or DM.
- **One ask.** Two asks is the same as none. `caption.py` counts them.
- **The keyword ask needs a keyword people can type.** One word, no spaces, no
  emoji, and say it out loud in the video too. `Comment CONTRACT` works.
  `Comment "the contract guide"` does not.
- **Write the first comment separately** if there is a link. Say so in the
  receipt.
- **Emoji as punctuation, not decoration.** The linter flags anything over
  4 per 100 characters.
- **Alt text is worth 20 seconds.** For carousels and photos, write it. It is
  read by screen readers and by Instagram.

### The loop

1. Decide Job A or Job B and say which.
2. Draft it.
3. Run `instagram-humanizer` on it. Captions are short, so slop is louder here than
   anywhere else in the pack.
4. Run `caption.py` with the user's search terms. Fix every FAIL. Decide on
   every WARN out loud rather than silently.
5. Print the copy-ready block, then the receipt:

```
CAPTION READY
job:        A - the reel carries the hook
visible:    118 of 125 characters used before the cut
ask:        one, comment CONTRACT
hashtags:   3
search:     "client proposals" in line 3, "agency pricing" in line 5
linter:     READY
```

Nothing is posted. The user pastes it.
