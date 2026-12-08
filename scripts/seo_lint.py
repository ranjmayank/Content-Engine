#!/usr/bin/env python3
"""Mechanical SEO/AEO checks for blog drafts (the `lint` owner in quality/blog-checklist.md).

Runs every rule from the blog-post skill that a script can check
reliably (lengths, counts, placement, banned phrases, placeholders, links,
FAQ count, schema match). Judgment calls are left to the reviewer agents.

Usage:
    python3 scripts/seo_lint.py content/blog/2026-12-04-xyz-deep.md
    python3 scripts/seo_lint.py post.md --live              # a live post's text: skips draft-only checks
    python3 scripts/seo_lint.py draft.md --json            # JSON to stdout
    python3 scripts/seo_lint.py draft.md --out lint.json   # JSON to a file + table to stdout

Exit code: 0 = no blockers or majors, 1 = at least one blocker/major failed.
Check IDs (L01–L31) match quality/blog-checklist.md.

Everything site-specific comes from engine.config.json: brand.site (internal links),
brand.handles (your own profiles, not counted as sources), voice.banned_phrases,
pipeline.confidential_terms, pipeline.out_of_scope_terms and pipeline.*_links.
"""
import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent


def load_config():
    # --config <file> or ENGINE_CONFIG=<file> overrides (used by tests)
    import os
    argv = sys.argv
    override = argv[argv.index("--config") + 1] if "--config" in argv[:-1] else os.environ.get("ENGINE_CONFIG")
    # the project you run it from first (plugin installs), then the engine's own folder
    for f in ([Path(override)] if override else [Path.cwd() / "engine.config.json", ROOT / "engine.config.json", ROOT / "engine.config.example.json"]):
        if f.exists():
            try:
                return json.loads(f.read_text(encoding="utf-8"))
            except Exception:
                pass
    return {}


CFG = load_config()
PIPE = CFG.get("pipeline", {})
SITE_HOST = urlparse(CFG.get("brand", {}).get("site", "")).netloc.lower().removeprefix("www.")
OWN_PROFILES = tuple(
    urlparse(v).netloc.lower().removeprefix("www.") + urlparse(v).path.rstrip("/").lower()
    for v in CFG.get("brand", {}).get("handles", {}).values()
    if isinstance(v, str) and v.startswith("http") and urlparse(v).path.strip("/")
)

# Sections the engine appends under the post (working notes, not page content).
TRAILING_SECTIONS = [
    "topic card", "fan-out map", "outline", "schema", "featured image",
    "pre-publish audit", "publish checklist", "fact check", "source cards",
    "writer notes", "decisions made", "cascade hooks", "images",
    "internal links to add",
]

BANNED = [
    # blog-post skill defaults
    "in today's fast-paced world", "in today's", "delve", "leverage", "navigate",
    "landscape", "crucial", "game-changer", "game changer", "unlock", "unleash",
    "revolutionize", "revolutionise", "seamless", "it's important to note",
    "it is important to note", "in conclusion", "pro tip",
    # .claude/references/voice-rules.md blacklist
    "utilize", "facilitate", "streamline", "robust", "harness", "foster",
    "cultivate", "paradigm", "realm", "tapestry", "deep dive", "at the end of the day",
]
BANNED = list(dict.fromkeys(BANNED + [b.lower() for b in CFG.get("voice", {}).get("banned_phrases", [])]))
CONTEXT_DEPENDENT = [
    "as mentioned above", "as mentioned earlier", "as discussed above",
    "as discussed earlier", "as we saw above", "as noted above", "see above",
    "mentioned before",
]
PLACEHOLDERS = [r"\[YOUR LINE[^\]]*\]", r"\bTODO\b", r"\bTBD\b", r"\[link\]", r"\]\(#\)",
                r"\[INSERT", r"XX%", r"\[source\]", r"lorem ipsum"]
LEAKED = [
    "to match your instruction", "as per your instruction", "your instructions", "as requested",
    "as an ai", "as a language model", "i hope this helps", "certainly!", "here is the revised",
    "here's the revised", "here is your", "word count:", "[insert", "(insert", "note to writer",
    "rewrite this", "lists are included but",
]
CONFIDENTIAL = [t for t in PIPE.get("confidential_terms", []) if t.strip()]
CONFIDENTIAL_SWAP = PIPE.get("confidential_replacement", "a generic description")
OUT_OF_SCOPE = [t.lower() for t in PIPE.get("out_of_scope_terms", []) if t.strip()]
INTERNAL_RANGE = tuple(PIPE.get("internal_links", [2, 5]))
EXTERNAL_RANGE = {"Deep": tuple(PIPE.get("external_links", {}).get("deep", [3, 6])),
                  "Decode": tuple(PIPE.get("external_links", {}).get("decode", [3, 5]))}
# checks that only make sense for a draft file, skipped with --live
DRAFT_ONLY = {"L01", "L02", "L03", "L05", "L06", "L07", "L08", "L09", "L12", "L13", "L17", "L18", "L21", "L22", "L24"}
STOPWORDS = {"a", "an", "the", "and", "or", "of", "for", "to", "in", "on", "is",
             "are", "how", "what", "why", "with", "your", "you", "do", "does", "should"}
NON_QUESTION_H2 = ("what to do this week", "frequently asked questions", "faq")
HEADER_FIELDS = ["Slug", "Meta title", "Meta description", "Primary keyword",
                 "Tier", "Category", "Last updated", "Author"]
FAQ_TABLE = [(500, 2, 3), (1000, 3, 5), (2000, 5, 7), (10**9, 7, 10)]


def words(text):
    return re.findall(r"[^\W_][\w'’%$.\-]*", text)


def strip_md(text):
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"[*_>#|`]", " ", text)
    return text


def parse(path):
    raw = Path(path).read_text(encoding="utf-8")
    text = raw
    if text.startswith("---\n"):  # YAML front matter
        end = text.find("\n---", 4)
        if end != -1:
            text = text[end + 4:]
    lines = text.splitlines()

    h1_idx = next((i for i, l in enumerate(lines) if l.startswith("# ")), None)
    header, body_start = {}, 0
    if h1_idx is not None:
        for j in range(h1_idx + 1, len(lines)):
            l = lines[j]
            if l.strip() == "---":
                body_start = j + 1
                break
            m = re.match(r"^([A-Z][A-Za-z ]+):\s*(.*)$", l)
            if m:
                header[m.group(1).strip()] = m.group(2).strip()
        else:
            body_start = h1_idx + 1
    # Primary keyword line may also carry "· Secondary: ..."
    if "Primary keyword" in header:
        header["Primary keyword"] = header["Primary keyword"].split("·")[0].strip()
    if "Category" in header:
        header["Category"] = header["Category"].split("·")[0].strip()

    body_lines = []
    for l in lines[body_start:]:
        m = re.match(r"^#{2,3}\s+(.*)", l)
        if m and any(m.group(1).strip().lower().startswith(t) for t in TRAILING_SECTIONS):
            break
        if l.strip().lower().startswith("schema (json-ld"):
            break
        body_lines.append(l)
    body = "\n".join(body_lines)
    # Strip a trailing --- separator
    body = re.sub(r"\n---\s*$", "", body.rstrip())
    h1s = [l[2:].strip() for l in lines if l.startswith("# ")]
    return raw, header, body, h1s


def split_sections(body):
    """Return intro text and list of (h2, text) sections."""
    parts = re.split(r"^## +(.*)$", body, flags=re.M)
    intro = parts[0]
    secs = [(parts[i].strip(), parts[i + 1]) for i in range(1, len(parts), 2)]
    return intro, secs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--out")
    ap.add_argument("--tier", choices=["Deep", "Decode"])
    ap.add_argument("--config", help="settings file (default engine.config.json)")
    ap.add_argument("--live", action="store_true", help="a live post's text: skip draft-only checks")
    a = ap.parse_args()

    raw, header, body, h1s = parse(a.path)
    checks = []

    def add(cid, name, ok, severity, detail="", fix=""):
        if a.live and cid in DRAFT_ONLY:
            return
        checks.append({"id": cid, "check": name,
                       "status": "pass" if ok is True else ("info" if ok is None else "fail"),
                       "severity": severity, "detail": detail, "fix": fix})

    # Body without the author block for counting
    author_pos = body.find("**About the author**")
    main_body = body[:author_pos] if author_pos != -1 else body
    plain = strip_md(main_body)
    wc = len(words(plain))
    tier = a.tier or ("Deep" if "deep" in header.get("Tier", "").lower() else
                      "Decode" if "decode" in header.get("Tier", "").lower() else None)
    intro, secs = split_sections(main_body)
    intro_plain = strip_md(intro.split("> **TL;DR")[0].split("> TL;DR")[0])
    kw = header.get("Primary keyword", "").strip().lower()

    # L01 header
    missing = [f for f in HEADER_FIELDS if not header.get(f)]
    add("L01", "Header fields complete", not missing, "blocker",
        f"Missing: {', '.join(missing)}" if missing else "All 8 present",
        "Add the missing fields to the header block (see the blog-post skill's Output format).")

    # L02 / L03 meta lengths
    mt = header.get("Meta title", "")
    add("L02", "Meta title ≤60 chars", 0 < len(mt) <= 60, "major",
        f"{len(mt)} chars: “{mt}”", "Cut to 60 characters or fewer, keep the primary keyword near the start.")
    md = header.get("Meta description", "")
    add("L03", "Meta description 140–155 chars", 140 <= len(md) <= 155, "major",
        f"{len(md)} chars", "Rewrite to 140–155 characters, specific and click-worthy, with the primary keyword.")

    # L04 H1
    t = h1s[0] if h1s else ""
    ok = len(h1s) == 1 and 0 < len(t) <= 60
    add("L04", "One H1, ≤60 chars", ok, "major",
        f"{len(h1s)} H1(s); first is {len(t)} chars", "Keep a single H1 of 60 characters or fewer.")

    # L05 slug
    slug = header.get("Slug", "").strip()
    last = [s for s in slug.strip("/").split("/") if s][-1:] or [""]
    last = last[0]
    problems = []
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", last or "x_"):
        problems.append("not lowercase-hyphenated")
    if len(last) > 60:
        problems.append(f"{len(last)} chars (>60)")
    if re.search(r"(19|20)\d\d", last):
        problems.append("contains a year")
    sw = [w for w in last.split("-") if w in STOPWORDS]
    if sw:
        problems.append(f"stop words: {', '.join(sw)}")
    add("L05", "Slug format", not problems and bool(last), "major",
        f"“{slug}” " + ("; ".join(problems) if problems else "ok"),
        "Lowercase, hyphenated, keyword-led, ≤60 chars, no year, no stop words.")

    # L06 length
    if tier == "Deep":
        lo, hi = 2000, 3000
    elif tier == "Decode":
        lo, hi = 400, 700
    else:
        lo, hi = None, None
    if lo:
        add("L06", f"Length fits {tier} tier ({lo}–{hi})", lo <= wc <= hi, "major",
            f"{wc} words (body, excl. author block and working notes)",
            "Cut padding or split; Decode drafts that run long usually need one H2 removed.")
    else:
        add("L06", "Length fits tier", None, "major", f"{wc} words; tier unknown", "Set Tier: Deep or Decode.")

    # L07 keyword placement
    if kw:
        def has(s):
            return kw in s.lower()
        first100 = " ".join(words(strip_md(main_body))[:100]).lower()
        h2_text = " ".join(h for h, _ in secs).lower()
        slug_tokens = [w for w in re.findall(r"[a-z0-9]+", kw) if w not in STOPWORDS]
        spots = {
            "H1": has(t), "first 100 words": kw in first100, "an H2": kw in h2_text,
            "meta title": has(mt), "meta description": has(md),
            "slug": all(tok in last for tok in slug_tokens),
        }
        miss = [k for k, v in spots.items() if not v]
        add("L07", "Primary keyword placement", not miss, "major",
            f"“{kw}” missing from: {', '.join(miss)}" if miss else f"“{kw}” in all 6 spots",
            "Work the exact primary keyword naturally into each missing spot. Never stuff.")
    else:
        add("L07", "Primary keyword placement", False, "major", "No primary keyword set", "Set Primary keyword.")

    # L08 TL;DR
    m = re.search(r">\s*\**TL;DR\**(.*?)(\n\s*\n(?!>)|\n##)", main_body, flags=re.S | re.I)
    bullets = len(re.findall(r"^>\s*[-*]\s+", m.group(1), flags=re.M)) if m else 0
    tldr_pos = main_body.find("TL;DR")
    first_h2 = main_body.find("\n## ")
    placed = tldr_pos != -1 and (first_h2 == -1 or tldr_pos < first_h2)
    add("L08", "TL;DR box after intro, 3–5 bullets", bool(m) and 3 <= bullets <= 5 and placed, "major",
        f"{'found' if m else 'not found'}; {bullets} bullets; {'before' if placed else 'not before'} first H2",
        "Add a blockquote TL;DR right after the intro with 3–5 complete, citable bullets.")

    # L09 intro length
    iw = len(words(intro_plain))
    target = (100, 180) if tier == "Deep" else (40, 140)
    add("L09", f"Intro length ({target[0]}–{target[1]} words)", target[0] <= iw <= target[1], "minor",
        f"{iw} words", "Skill target: ~120–150 words for Deep; Decode intros stay short.")
    if re.match(r"\s*[A-Z][\w\- ]{1,40} (is|are) (a|an|the) ", intro_plain):
        add("L09b", "Intro is not a definition", False, "major", "Intro opens with a definition",
            "Open with the news and why it matters to the reader; move the definition into the first H2.")

    # L10 question H2s
    content_h2 = [h for h, _ in secs if not h.lower().startswith(NON_QUESTION_H2)]
    body_h2 = content_h2[:-1] if len(content_h2) > 1 else content_h2  # last is the closing section
    q = [h for h in body_h2 if h.rstrip().endswith("?")]
    ratio = len(q) / len(body_h2) if body_h2 else 0
    add("L10", "H2s phrased as reader questions (≥60%)", ratio >= 0.6, "minor",
        f"{len(q)}/{len(body_h2)} question-form",
        "Rephrase non-question H2s as the real question from the fan-out map.")

    # L11 section length
    long_short = []
    for h, s in secs:
        if h.lower().startswith(NON_QUESTION_H2):
            continue
        n = len(words(strip_md(s)))
        if n > 400 or n < 60:
            long_short.append(f"“{h[:50]}” {n}w")
    add("L11", "H2 sections roughly 100–300 words", not long_short, "minor",
        "; ".join(long_short) if long_short else "all within 60–400",
        "Split long sections with H3s; merge or deepen thin ones.")

    # L12 what to do this week
    has_wtd = any(h.lower().startswith("what to do this week") for h, _ in secs)
    add("L12", "“What to do this week” section", has_wtd, "major", "", "Add it before the FAQ: one concrete action or question.")

    # L13 FAQ count
    faq = next((s for h, s in secs if h.lower().startswith(("frequently asked", "faq"))), None)
    faq_qs = re.findall(r"^\*\*(.+?\?)\*\*\s*$", faq or "", flags=re.M) + \
        re.findall(r"^###\s+(.+?\?)\s*$", faq or "", flags=re.M)
    lo_f, hi_f = next((lo_, hi_) for lim, lo_, hi_ in FAQ_TABLE if wc < lim)
    add("L13", f"FAQ count fits length ({lo_f}–{hi_f})", faq is not None and lo_f <= len(faq_qs) <= hi_f, "major",
        f"{len(faq_qs)} FAQs for {wc} words", "Match the FAQ table; use fan-out sub-questions that didn't get an H2.")

    # L14 closing
    closing = content_h2[-1] if content_h2 else ""
    add("L14", "Closing heading is not “Conclusion”", bool(closing) and "conclusion" not in closing.lower(), "minor",
        f"Last H2: “{closing}”", "Give the closing section a useful heading (takeaway or what to watch).")

    # L15 banned phrases
    low = strip_md(main_body).lower()
    hits = {}
    for p in BANNED:
        n = len(re.findall(r"\b" + re.escape(p) + r"\w*", low))
        if n:
            hits[p] = n
    add("L15", "No banned phrases", not hits, "major",
        ", ".join(f"{k}×{v}" for k, v in hits.items()) or "none",
        "Replace each with plain words (see voice rules).")

    # L16 context-dependent passages
    ctx = [p for p in CONTEXT_DEPENDENT if p in low]
    add("L16", "No context-dependent phrases", not ctx, "major", ", ".join(ctx) or "none",
        "Rewrite so each passage stands alone; name the entity instead.")

    # L17/L18 links
    urls = re.findall(r"\]\((https?://[^)\s]+)\)", main_body)
    def host(u):
        return urlparse(u).netloc.lower().removeprefix("www.")

    def own(u):  # the author's own profiles are CTA links, not sources
        hp = host(u) + urlparse(u).path.rstrip("/").lower()
        return any(hp.startswith(o) for o in OWN_PROFILES)
    internal = {u for u in urls if SITE_HOST and host(u) == SITE_HOST}
    external = {u for u in urls if u not in internal and not own(u)}
    ilo, ihi = INTERNAL_RANGE
    add("L17", f"{ilo}–{ihi} internal links", ilo <= len(internal) <= ihi, "major", f"{len(internal)} internal",
        f"Link relevant {SITE_HOST or 'site'} posts with descriptive anchors (check sitemap.xml).")
    elo, ehi = EXTERNAL_RANGE.get(tier, EXTERNAL_RANGE["Decode"])
    add("L18", f"{elo}–{ehi} external primary-source links", elo <= len(external) <= ehi, "major", f"{len(external)} external",
        "Link the original announcements/reports, not roundups.")

    # L19 placeholders
    ph = []
    for p in PLACEHOLDERS:
        for mm in re.finditer(p, main_body, flags=re.I):
            ph.append(mm.group(0))
    # bracket labels left unlinked anywhere in the post, author block included: "[LinkedIn] · [Newsletter]"
    ph += [m.group(0) for m in re.finditer(r"\[(?!YOUR LINE)[A-Z][A-Za-z /&-]{1,24}\](?!\()", body)]
    add("L19", "No placeholders left", not ph, "blocker",
        f"{len(ph)} found: {', '.join(sorted(set(x[:40] for x in ph)))}" if ph else "none",
        "Fill from story-bank.md or ask the author; never invent. A [YOUR LINE] that needs the author makes the run 'needs_input'.")

    # L20 unlinked figures (info for the fact checker)
    unlinked = []
    for para in re.split(r"\n\s*\n", main_body):
        if re.search(r"\]\(https?://", para):
            continue
        if para.lstrip().startswith("|"):  # tables: check row by row
            pieces = [r for r in para.splitlines() if not re.fullmatch(r"\|[\s:\-|]+\|", r.strip())]
        else:
            pieces = re.split(r"(?<=[.!?])\s+", para.replace("\n", " "))
        for s in pieces:
            if re.search(r"\$?\d[\d,.]*\s?(%|percent|million|billion|bn\b|B\b|M\b|x\b|×)", s):
                unlinked.append(re.sub(r"\s+", " ", strip_md(s)).strip()[:110])
    add("L20", "Figures without a link in the same paragraph", None if unlinked else True, "info",
        f"{len(unlinked)} to check" + (": " + " | ".join(unlinked[:8]) if unlinked else ""),
        "Fact checker: confirm each has a dated source nearby or add the link.")

    # L21 author block + last updated
    ok = "**About the author**" in body and bool(header.get("Last updated"))
    add("L21", "Author block + Last updated", ok, "major", "", "Add the standard author block and Last updated date.")

    # L22 FAQ schema match
    blocks = re.findall(r"```(?:json|json-ld)?\s*(\{.*?\})\s*```", raw, flags=re.S)
    faq_schema = None
    for b in blocks:
        try:
            d = json.loads(b)
        except Exception:
            continue
        items = d.get("@graph", [d]) if isinstance(d, dict) else d
        for it in items if isinstance(items, list) else [items]:
            if isinstance(it, dict) and it.get("@type") == "FAQPage":
                faq_schema = [e.get("name", "").strip() for e in it.get("mainEntity", [])]
    if faq_schema is None:
        add("L22", "FAQPage schema matches on-page FAQs", None, "info",
            "No FAQPage JSON-LD block in the file; check it in Rank Math after drafting",
            "Add ready-to-paste JSON-LD, or confirm in rank-math/get-post-schema.")
    else:
        a_ = {x.strip() for x in faq_schema}
        b_ = {x.strip() for x in faq_qs}
        add("L22", "FAQPage schema matches on-page FAQs", a_ == b_, "blocker",
            f"only in schema: {sorted(a_ - b_)}; only on page: {sorted(b_ - a_)}" if a_ != b_ else "exact match",
            "Schema must hold only the visible FAQs, word for word.")

    # L23 image alt
    empty_alt = re.findall(r"!\[\s*\]\(", main_body)
    add("L23", "Every in-body image has alt text", not empty_alt, "major", f"{len(empty_alt)} without alt",
        "Describe each image; keyword only if it truly fits.")

    # L24 original visual (Deep)
    has_table = bool(re.search(r"^\|.+\|\s*$\n^\|[\s:\-|]+\|\s*$", main_body, flags=re.M))
    if tier == "Deep":
        add("L24", "Original visual present (Deep)", True if has_table else None, "minor",
            "table found" if has_table else "no table; confirm a diagram/screenshot is planned",
            "Add one original table, framework or before/after.")

    # L25 confidential names (pipeline.confidential_terms)
    if CONFIDENTIAL:
        emp = [n for n in CONFIDENTIAL if re.search(r"\b" + re.escape(n) + r"\b", main_body, flags=re.I)]
        add("L25", "No confidential names", not emp, "blocker", ", ".join(emp) or "none",
            f"Use “{CONFIDENTIAL_SWAP}” (author.confidential / pipeline.confidential_terms).")

    # L26 out of scope (pipeline.out_of_scope_terms)
    if OUT_OF_SCOPE:
        oos = [p for p in OUT_OF_SCOPE if p in low]
        where = CFG.get("niche", {}).get("out_of_scope_goes_to")
        add("L26", "No out-of-scope topics", not oos, "major", ", ".join(oos) or "none",
            "Cut, or reframe around a pillar" + (f"; else the topic belongs to {where}." if where else "."))

    # L27 em dash density
    dashes = main_body.count("—")
    per100 = dashes / max(wc, 1) * 100
    add("L27", "Em dashes ≤1 per 100 words", per100 <= 1.0, "minor", f"{dashes} (≈{per100:.1f}/100 words)",
        "Swap extras for commas, colons or parentheses.")

    # L28 leaked prompt / assistant text
    leaked = [p for p in LEAKED if p in low]
    # writer-to-self notes in parentheses or brackets: "(open the article … before publishing)"
    # (reader-directed advice says "you/your" and is fine; notes to the writer don't)
    leaked += [m.group(0)[:60] for m in re.finditer(
        r"[(\[](?:open|check|verify|confirm|add|insert|update|fill|find|replace|link)\b[^)\]]{0,120}[)\]]", main_body, flags=re.I)
        if not re.search(r"\byou(r)?\b", m.group(0), flags=re.I)]
    leaked += [m.group(0)[:60] for m in re.finditer(r"[(\[][^)\]]{0,120}\bbefore publishing\b[^)\]]{0,40}[)\]]", main_body, flags=re.I)
               if m.group(0)[:60] not in leaked]
    add("L28", "No leaked prompt or assistant text", not leaked, "blocker", ", ".join(leaked) or "none",
        "Delete the instruction/assistant text; it was meant for the model, not the reader.")

    # L29 heading hierarchy (no skipped levels; no H4 directly under H2)
    levels = [len(m.group(1)) for m in re.finditer(r"^(#{1,6})\s", main_body, flags=re.M)]
    skips = [f"H{a}→H{b}" for a, b in zip([2] + levels, levels) if b > a + 1]
    add("L29", "Heading levels don't skip", not skips, "major", ", ".join(skips) or "ok",
        "Use H2 for each reader question and H3 under it; never jump H2→H4.")

    # L30 links that point to the wrong place
    bad_links = [u for u in urls if re.search(r"claude\.ai|chatgpt\.com/c/|notion\.(so|com)|localhost|127\.0\.0\.1|docs\.google\.com|drive\.google\.com|/wp-admin/|\?preview=", u)]
    add("L30", "No links to drafts, chats or private tools", not bad_links, "blocker",
        ", ".join(bad_links[:5]) or "none", f"Point the link at the published {SITE_HOST or 'site'} URL or the public source.")

    # L31 cut-off sentences (prose paragraph ending without terminal punctuation)
    cut = []
    for para in re.split(r"\n\s*\n", main_body):
        p_ = "\n".join(l for l in para.strip().splitlines() if not l.lstrip().startswith("#")).strip()
        if not p_ or p_.startswith(("#", "|", ">", "-", "*", "!", "[", "`", "1.", "2.", "3.", "4.", "5.")) or p_.endswith("**"):
            continue
        last = p_.splitlines()[-1].strip()
        if len(words(last)) >= 6 and not re.search(r"[.!?:)\"”’'…]$|\)$|\]$", last):
            cut.append(last[-60:])
    add("L31", "No cut-off sentences", not cut, "major", " | ".join(cut[:4]) or "none",
        "Finish or delete the sentence.")

    fails = [c for c in checks if c["status"] == "fail"]
    blockers = [c for c in fails if c["severity"] == "blocker"]
    majors = [c for c in fails if c["severity"] == "major"]
    result = {
        "agent": "seo-lint", "file": a.path, "tier": tier, "words": wc, "mode": "live" if a.live else "draft",
        "verdict": "pass" if not blockers and not majors else "revise",
        "counts": {"blocker": len(blockers), "major": len(majors),
                   "minor": len([c for c in fails if c["severity"] == "minor"]),
                   "passed": len([c for c in checks if c["status"] == "pass"])},
        "checks": checks,
    }

    if a.out:
        Path(a.out).parent.mkdir(parents=True, exist_ok=True)
        Path(a.out).write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    if a.json and not a.out:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        icon = {"pass": "✅", "fail": "❌", "info": "ℹ️ "}
        print(f"\n{a.path}\n{tier or '?'} · {wc} words · verdict: {result['verdict'].upper()} · "
              f"blockers {len(blockers)} · majors {len(majors)} · minors {result['counts']['minor']}\n")
        for c in checks:
            sev = "" if c["status"] == "pass" else f" [{c['severity']}]"
            print(f"{icon[c['status']]} {c['id']} {c['check']}{sev} — {c['detail']}")
    return 1 if (blockers or majors) else 0


if __name__ == "__main__":
    sys.exit(main())
