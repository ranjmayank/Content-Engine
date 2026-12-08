# Sub-skill: Illustration (Canva)

Adds a visual to a post when it would earn more dwell time: a quote card of the hook, a single chart or framework image, or a short carousel. In this engine visuals are made in **Canva** with the brand kit (`colors` in `engine.config.json`; the files `brand/scripts/make_brand.py` generates) — no image API keys.

## When to offer it

- The post has one number or one line that works as a standalone card (F7 ledgers, F15 explainers, F2 obituaries).
- The post explains a framework with 3–5 parts (a simple diagram beats a wall of text).
- the author asks for a visual. Otherwise offer it in one line and don't make it unasked.

## Workflow

1. **Pick the kind:** quote card (1080×1350 or 1200×1200), single image (1200×627 landscape for LinkedIn feed), or carousel (PDF, 1080×1350 slides — copy rules in `linkedin-posts` Step 4).
2. **Write the brief:** the exact on-image text (≤12 words for a quote card, the source line if there's a number), layout, which brand colours, and the author's handle and site (`brand.handles`, `brand.site_name` in engine.config.json) in the footer.
3. **Make it in Canva** with the Canva connector (`generate-design` or `autofill-design` from a brand template) when it's available and he's asked; otherwise hand over the brief for him to make.
4. **Show it in the approval card** with the post; he attaches it when he posts.

## Rules

- Text on the image must match the post exactly, and any number carries its source.
- Never an AI-generated photo of a real person; no logos of other companies.
- Blog featured images: follow the site's theme (many themes overlay the title, so keep them text-free); LinkedIn/Instagram cards can carry text.
