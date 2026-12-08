#!/usr/bin/env python3
"""Mechanical checks for blog outlines (the `lint` owner in quality/outline-checklist.md).

Reads an outline in the shape of .claude/references/outline-template.md. A Word or Google
Docs export works too: convert it first with
    pandoc outline.docx -t gfm --wrap=none -o outline.md

Usage:
    python3 scripts/outline_lint.py content/outlines/2026-12-08-xyz-outline.md
    python3 scripts/outline_lint.py outline.md --json            # JSON to stdout
    python3 scripts/outline_lint.py outline.md --out lint.json   # JSON to a file + table to stdout
    python3 scripts/outline_lint.py outline.docx                 # converts with pandoc if installed

Exit code: 0 = no blockers or majors, 1 = at least one blocker/major failed.
Check IDs (O01–O20) match quality/outline-checklist.md. Settings come from engine.config.json
(the same ones scripts/seo_lint.py uses).
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import seo_lint as S  # noqa: E402  (shared lists: banned, leaked, confidential, stop words)

FIELDS = [  # (key, label) in the order of the template; matched by prefix, case-insensitive
    ("h1", "Title"), ("meta_title", "Meta title"), ("meta_description", "Meta description"),
    ("slug", "Slug"), ("primary", "Primary keyword"), ("secondary", "Secondary keywords"),
    ("intent", "Search intent"), ("tier", "Tier and length"), ("category", "Category and tags"),
    ("refresh", "Refresh date"),
]
REQUIRED = [  # (name, any of these words in a heading)
    ("Post details", ["post details"]),
    ("Site data", ["site data", "your data", "search console data"]),
    ("Competitors, AI answers and the gap", ["competitor", "the gap"]),
    ("Fan-out map", ["fan-out", "fan out", "fanout"]),
    ("The outline", ["the outline", "outline ("]),
    ("Internal links", ["internal links"]),
    ("Source cards", ["source cards", "sources"]),
    ("Still needed", ["still needed"]),
]
NUM = re.compile(r"\d[\d,]*(?:\.\d+)?\s?(?:%|percent|million|billion|M\b|B\b|x\b|×)|\d+\.\d+|\d{1,3}(?:,\d{3})+")


def clean(s):
    s = re.sub(r"</?u>", "", s)
    s = re.sub(r"\*\*|__", "", s)
    s = re.sub(r"\\([~\-'\"*_\[\]])", r"\1", s)
    return s.strip()


def to_markdown(path):
    p = Path(path)
    if p.suffix.lower() != ".docx":
        return p.read_text(encoding="utf-8")
    if not shutil.which("pandoc"):
        sys.exit("This is a .docx: install pandoc, or export it as markdown first.")
    out = Path(tempfile.mkdtemp()) / (p.stem + ".md")
    subprocess.run(["pandoc", str(p), "-t", "gfm", "--wrap=none", "-o", str(out)], check=True)
    return out.read_text(encoding="utf-8")


def parse(text):
    """Split into blocks: [(heading_level, heading_text, lines)]; level 0 = before the first heading."""
    blocks, cur = [], (0, "", [])
    for line in text.splitlines():
        m = re.match(r"^(#{1,6})\s+(.*)$", line)
        if m:
            blocks.append(cur)
            cur = (len(m.group(1)), clean(m.group(2)), [])
        else:
            cur[2].append(line)
    blocks.append(cur)
    return blocks


def tables(lines):
    """Pipe tables in a block → list of (header, rows) with cleaned cells."""
    out, buf = [], []
    for line in lines + [""]:
        if line.lstrip().startswith("|"):
            buf.append(line)
            continue
        if len(buf) >= 2:
            rows = [[clean(c) for c in r.strip().strip("|").split("|")] for r in buf
                    if not re.fullmatch(r"\|?[\s:\-|]+\|?", r.strip())]
            if rows:
                out.append((rows[0], rows[1:]))
        buf = []
    return out


def find(blocks, *words):
    return [b for b in blocks if any(w in b[1].lower() for w in words)]


def budget(s):
    m = re.search(r"\((?:~|about\s*|approx\.?\s*)?\s*([\d,]+)\s*words\)", s, flags=re.I) or \
        re.search(r"(?:~|about\s+)([\d,]+)\s*words", s, flags=re.I)
    return int(m.group(1).replace(",", "")) if m else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--out")
    ap.add_argument("--config", help="settings file (default engine.config.json)")
    a = ap.parse_args()

    text = to_markdown(a.path)
    plain = clean(text)
    blocks = parse(text)
    checks = []

    def add(cid, name, ok, severity, detail="", fix=""):
        checks.append({"id": cid, "check": name,
                       "status": "pass" if ok is True else ("info" if ok is None else "fail"),
                       "severity": severity, "detail": detail, "fix": fix})

    # ---- Post details
    details, stated = {}, {}
    for _, head, lines in blocks:
        for hdr, rows in tables(lines):
            if hdr and hdr[0].lower().startswith("field"):
                for r in rows:
                    if len(r) < 2:
                        continue
                    label = r[0]
                    for key, name in FIELDS:
                        if key not in details and label.lower().startswith(name.lower()):
                            details[key] = r[1].strip()
                            c = re.search(r"\((\d+)\s*char", label, flags=re.I)
                            if c:
                                stated[key] = int(c.group(1))
                            break
    missing = [name for key, name in FIELDS if not details.get(key)]
    add("O01", "Post details complete (10 fields)", not missing, "blocker",
        f"Missing: {', '.join(missing)}" if missing else "all 10 present",
        "Fill the Post details table as in outline-template.md.")

    h1, mt, md = details.get("h1", ""), details.get("meta_title", ""), details.get("meta_description", "")
    probs = []
    if not 0 < len(h1) <= 60:
        probs.append(f"H1 {len(h1)} chars")
    if not 0 < len(mt) <= 60:
        probs.append(f"meta title {len(mt)} chars")
    if not 140 <= len(md) <= 155:
        probs.append(f"meta description {len(md)} chars")
    add("O02", "H1 ≤60 · meta title ≤60 · meta description 140–155", not probs, "major",
        "; ".join(probs) or f"H1 {len(h1)}, meta title {len(mt)}, meta description {len(md)}",
        "Rewrite to fit; keep the primary keyword near the start.")

    wrong = [f"{k.replace('_', ' ')} says {v}, is {len(details.get(k, ''))}" for k, v in stated.items()
             if v != len(details.get(k, ""))]
    add("O03", "Stated character counts are real", not wrong, "minor", "; ".join(wrong) or "match",
        "Correct the counts in the field names.")

    slug_raw = re.sub(r"\(.*?\)", "", details.get("slug", "")).strip()
    last = ([s for s in slug_raw.strip("/").split("/") if s][-1:] or [""])[0]
    sp = []
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", last or "x_"):
        sp.append("not lowercase-hyphenated")
    if len(last) > 60:
        sp.append(f"{len(last)} chars")
    if re.search(r"(19|20)\d\d", last):
        sp.append("contains a year")
    sw = [w for w in last.split("-") if w in S.STOPWORDS]
    if sw:
        sp.append("stop words: " + ", ".join(sw))
    add("O04", "Slug format", bool(last) and not sp, "major", f"“{slug_raw}” " + ("; ".join(sp) or "ok"),
        "Lowercase, hyphenated, keyword-led, ≤60 chars, no year, no stop words.")

    # ---- H2 plans
    h2s = []  # (number, title, budget, lines)
    for lvl, head, lines in blocks:
        m = re.match(r"^H2\s*(\d+)?\s*[:.\-–]\s*(.+)$", head)
        if m:
            title = re.sub(r"\s*\((?:~|about)?\s*[\d,]+\s*words\)\s*$", "", m.group(2)).strip()
            h2s.append((int(m.group(1)) if m.group(1) else len(h2s) + 1, title, budget(head), lines))
    content = [h for h in h2s if not h[1].lower().startswith("what to do this week")]

    kw = details.get("primary", "").lower().strip()
    if kw:
        spots = {"H1": kw in h1.lower(), "meta title": kw in mt.lower(), "meta description": kw in md.lower(),
                 "slug": all(t in last for t in re.findall(r"[a-z0-9]+", kw) if t not in S.STOPWORDS),
                 "an H2": any(kw in h[1].lower() for h in h2s)}
        miss = [k for k, v in spots.items() if not v]
        add("O05", "Primary keyword placement", not miss, "major",
            f"“{kw}” missing from: {', '.join(miss)}" if miss else f"“{kw}” in all 5 spots",
            "Work the exact primary keyword into each missing spot, naturally.")
    else:
        add("O05", "Primary keyword placement", False, "major", "No primary keyword", "Set Primary keyword.")

    # ---- sections
    is_refresh = bool(re.search(r"\b(refresh|update)\b", details.get("tier", "") + " " +
                                (blocks[1][1] if len(blocks) > 1 else ""), flags=re.I)) or "(unchanged)" in details.get("slug", "")
    absent = [name for name, words in REQUIRED if not find(blocks, *words)]
    if is_refresh and not find(blocks, "audit of the current post", "audit of the live post"):
        absent.append("Audit of the current post (refresh)")
    add("O06", "Required sections present", not absent, "blocker",
        f"Missing: {', '.join(absent)}" if absent else ("all present (refresh: audit included)" if is_refresh else "all present"),
        "Add each missing section in the shape of outline-template.md.")

    # ---- O07 word budgets
    tier_txt = details.get("tier", "")
    rng = re.search(r"([\d,]{3,})\s*[–\-to]+\s*([\d,]{3,})", tier_txt)
    lo, hi = (int(rng.group(1).replace(",", "")), int(rng.group(2).replace(",", ""))) if rng else \
        ((2000, 3000) if "deep" in tier_txt.lower() else (400, 700) if "decode" in tier_txt.lower() else (None, None))
    intro_b = next((budget(l) for _, _, ls in blocks for l in ls if re.search(r"\bintro\b", l, flags=re.I) and budget(l)), None)
    closing = [b for b in blocks if b[1].lower().startswith(("closing", "conclusion"))]
    closing_b = budget(closing[0][1]) if closing else None
    no_budget = [f"H2 {n}" for n, _, b, _ in h2s if not b]
    total = sum(b or 0 for _, _, b, _ in h2s) + (intro_b or 0) + (closing_b or 0)
    ok7 = not no_budget and lo is not None and lo * 0.85 <= total <= hi * 1.15
    add("O07", "Word budgets add up to the target length (±15%)", ok7, "major",
        (f"no budget: {', '.join(no_budget)}; " if no_budget else "") +
        f"planned {total} words (intro {intro_b or '?'}, {len(h2s)} H2s, closing {closing_b or '?'}) vs target {lo}–{hi}",
        "Give every H2 a (~N words) budget and balance them to the target length.")

    no_answer = [f"H2 {n}" for n, t, _, ls in content if not any(re.search(r"opening answer", clean(l), flags=re.I) for l in ls)]
    add("O08", "Opening answer written out for every content H2", bool(content) and not no_answer, "major",
        f"missing in: {', '.join(no_answer)}" if no_answer else f"{len(content)} H2s, all have one",
        "Add '- **Opening answer:** <1–2 standalone sentences>' under each H2, written as it will appear.")

    q = [h for h in content if h[1].rstrip().endswith("?")]
    ratio = len(q) / len(content) if content else 0
    add("O09", "≥60% of content H2s are questions", ratio >= 0.6, "minor", f"{len(q)}/{len(content)} question-form",
        "Rephrase as the reader's real question from the fan-out map.")

    # ---- TL;DR
    tl, count, started = None, 0, False
    for _, _, ls in blocks:
        for l in ls:
            c = clean(l)
            if not started and "tl;dr" in c.lower():
                started, tl = True, True
                continue
            if started:
                if re.match(r"^\s*>?\s*[-*•]\s+\S", l):
                    count += 1
                elif c and count:
                    started = False
        if started and count:
            started = False
    add("O10", "TL;DR planned with 3–5 bullets", bool(tl) and 3 <= count <= 5, "major",
        f"{'found' if tl else 'not found'}; {count} bullets", "Write the 3–5 TL;DR bullets out, each with source and date.")

    # ---- FAQ
    faq = [b for b in blocks if re.search(r"\bfaq|frequently asked", b[1], flags=re.I)]
    faq_qs = [l for l in (faq[0][2] if faq else []) if re.match(r"^\s*(\d+\.|[-*])\s+\S", l)]
    mid = (lo + hi) / 2 if lo else 0
    flo, fhi = next(((a_, b_) for lim, a_, b_ in S.FAQ_TABLE if mid < lim), (7, 10))
    add("O11", f"FAQ questions written out ({flo}–{fhi} for this length)", bool(faq) and flo <= len(faq_qs) <= fhi, "major",
        f"{len(faq_qs)} questions" if faq else "no FAQ section",
        "List the FAQ questions (fan-out questions that didn't get an H2).")

    wtd = any(h[1].lower().startswith("what to do this week") for h in h2s) or bool(find(blocks, "what to do this week"))
    bad_close = [b[1] for b in closing if "conclusion" in b[1].lower()]
    add("O12", "What to do this week + a closing heading (not “Conclusion”)", wtd and bool(closing) and not bad_close, "major",
        f"what-to-do: {'yes' if wtd else 'no'}; closing: {closing[0][1] if closing else 'missing'}",
        "Plan both; give the closing a useful heading.")

    # ---- links, images, sources
    def table_under(*words):
        for _, head, lines in find(blocks, *words):
            t = tables(lines)
            if t:
                return t[0]
        return None, []

    _, il = table_under("internal links")
    no_place = [r[0] for r in il if len(r) < 3 or not r[2].strip()]
    ilo, ihi = S.INTERNAL_RANGE
    add("O13", f"Internal links table: {ilo}–{ihi}, each with “Placed in”", ilo <= len(il) <= ihi and not no_place, "major",
        f"{len(il)} links" + (f"; no placement: {', '.join(no_place[:3])}" if no_place else ""),
        "List anchor · URL · section for each internal link.")

    _, im = table_under("images")
    featured = any(re.search(r"featured|\bog\b", r[0], flags=re.I) for r in im)
    no_alt = [r[0][:40] for r in im if not re.search(r"table", " ".join(r[:2]), flags=re.I)
              and (len(r) < 3 or r[2].strip() in ("", "—", "-"))]
    add("O14", "Images: featured image + alt text for each", featured and not no_alt, "major",
        f"{len(im)} images; featured: {'yes' if featured else 'no'}" + (f"; no alt: {', '.join(no_alt)}" if no_alt else ""),
        "Add the featured/OG image and alt text for every image.")

    sh, sc = table_under("source cards")
    bad_cards = []
    for r in sc:
        joined = " ".join(r)
        first_party = re.search(r"first-party|search console|ga4|site data", joined, flags=re.I)
        has_link = "](http" in joined or "http" in r[0]
        if (not has_link and not first_party) or len(r) < 3 or not r[1].strip() or not r[2].strip():
            bad_cards.append(re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", r[0])[:45])
    add("O15", "Every source card has a link, a date and who says it", bool(sc) and not bad_cards, "blocker",
        f"{len(sc)} cards" + (f"; incomplete: {', '.join(bad_cards)}" if bad_cards else ""),
        "Give each card its link, publication date and who says it (official / vendor / independent).")

    _, fo = table_under("fan-out", "fan out")
    h2_nums = {n for n, _, _, _ in h2s}
    dangling = []
    for r in fo:
        where = r[-1] if r else ""
        for n in re.findall(r"H2\s*(\d+)", where):
            if int(n) not in h2_nums:
                dangling.append(f"H2 {n}")
        if "faq" in where.lower() and not faq:
            dangling.append("FAQ")
    deep = "decode" not in tier_txt.lower()
    flo2, fhi2 = (5, 12) if deep else (3, 5)
    add("O16", f"Fan-out map {flo2}–{fhi2} rows, each pointing at a section that exists",
        flo2 <= len(fo) <= fhi2 and not dangling, "major",
        f"{len(fo)} rows" + (f"; points to missing: {', '.join(sorted(set(dangling)))}" if dangling else ""),
        "Map each sub-question to an H2, H3 or FAQ that is in the outline.")

    # the AI-answers section: a heading that says so, or any block holding an assistant/engine table
    ai = [b for b in blocks if re.search(r"answered|ai answers|ai answer check|what ai|chatgpt|perplexity|gemini|copilot", b[1], flags=re.I)
          or any(hdr and hdr[0].lower().startswith(("assistant", "engine", "ai engine", "tool")) for hdr, _ in tables(b[2]))]
    ai_table = any(hdr and hdr[0].lower().startswith(("assistant", "engine", "ai engine", "tool")) for _, _, ls in blocks for hdr, _ in tables(ls))
    date_re = r"(20\d\d|\d{1,2}\s+[A-Z][a-z]{2}|[A-Z][a-z]{2,8}\s+\d{1,2})"
    dated = any(re.search(date_re, b[1]) or any(re.search(date_re, l) for l in b[2][:6] if not l.lstrip().startswith("|")) for b in ai)
    ai_text = " ".join(clean(l) for b in ai for l in b[2]).lower()
    not_run = "not run" in ai_text
    proxy = [r[0] for _, _, ls in blocks for hdr, rows in tables(ls)
             if hdr and hdr[0].lower().startswith(("assistant", "engine", "ai engine", "tool"))
             for r in rows if re.search(r"web ?search|google search|serp|proxy", r[0], flags=re.I)]
    if deep:
        ok17 = ((ai_table and dated) or not_run) and not (proxy and not not_run)
        add("O17", "AI answers from a real assistant test, dated (or \"Not run: reason\")", ok17, "major",
            f"table: {'yes' if ai_table else 'no'}; dated: {'yes' if dated else 'no'}"
            + (f"; web search used as an assistant: {', '.join(proxy)}" if proxy else "") + ("; marked not run" if not_run else ""),
            "Run the prompt in ChatGPT/Perplexity/Gemini/Claude/Copilot and record date, prompt and cited sources, "
            "or write \"Not run: <reason>\". Web search results are not an assistant test.")

    # ---- O21 source IDs and where each is used; O22 approval recorded
    id_col = bool(sh) and sh[0].strip().lower() in ("id", "#")
    used_col = bool(sh) and any(re.search(r"used in|section", h, flags=re.I) for h in sh)
    cited = bool(re.search(r"\bS\d+\b", " ".join(l for _, head, ls in blocks if head.startswith("H2") for l in ls)))
    add("O21", "Source cards have IDs and say where they're used; H2s cite them", id_col and used_col and cited, "minor",
        f"ID column: {'yes' if id_col else 'no'}; used-in column: {'yes' if used_col else 'no'}; H2s cite S-IDs: {'yes' if cited else 'no'}",
        "Add ID and Used in columns to the source cards, and list S-IDs under each H2.")
    approval = re.search(r"approval\s*:\s*(pending|approved)", plain, flags=re.I)
    add("O22", "Approval status recorded", bool(approval), "minor", approval.group(0) if approval else "not found",
        "Add \"**Approval:** pending\" (or approved, with date and version) under Still needed.")

    # ---- O18 numbers not in a source card or site data
    src_text = " ".join(" ".join(r) for r in sc) + " " + " ".join(" ".join(r) for r in fo)
    src_nums = {re.sub(r"[^\d.]", "", n) for n in NUM.findall(src_text)}
    plan_lines = []
    in_tldr = False
    for lvl, head, ls in blocks:
        is_plan = head.startswith("H2") or head.lower().startswith(("closing", "the outline", "outline"))
        for l in ls:
            c = clean(l)
            if "tl;dr" in c.lower():
                in_tldr = True
            if is_plan or in_tldr:
                plan_lines.append(c)
        in_tldr = False if head else in_tldr
    unsourced = []
    for l in plan_lines:
        l2 = re.sub(r"\((?:~|about)?\s*[\d,]+\s*words\)|\(about [\d,]+ words\)|\b\d{4}\b", " ", l)
        for n in NUM.findall(l2):
            core = re.sub(r"[^\d.]", "", n)
            if core and core not in src_nums:
                unsourced.append(n.strip())
    unsourced = list(dict.fromkeys(unsourced))
    add("O18", "Numbers in the plan that no source card or site data backs", None if unsourced else True, "info",
        f"{len(unsourced)} to check" + (": " + ", ".join(unsourced[:15]) if unsourced else ""),
        "Fact checker: add a source card for each, or cut the number.")

    # ---- O19 / O20 safety and wording
    low = plain.lower()
    leaked = [p for p in S.LEAKED if p in low and p not in ("as requested",)]
    conf = [t for t in S.CONFIDENTIAL if re.search(r"\b" + re.escape(t) + r"\b", plain, flags=re.I)]
    urls = re.findall(r"https?://[^)\s|>\]]+", text)
    private = [u for u in urls if re.search(r"claude\.ai|chatgpt\.com/c/|notion\.(so|com)|docs\.google\.com|drive\.google\.com|/wp-admin/|\?preview=|localhost", u)]
    bad = leaked + conf + private
    add("O19", "No leaked prompt text, confidential names or private links", not bad, "blocker",
        ", ".join(bad[:6]) or "none", "Remove them; link the public page instead.")

    answers = " ".join(clean(l) for _, _, ls in blocks for l in ls if re.search(r"opening answer", l, flags=re.I)).lower()
    tldr_text = " ".join(l for l in plan_lines if l.lstrip().startswith(("-", "*"))).lower()
    hits = [p for p in S.BANNED if re.search(r"\b" + re.escape(p) + r"\w*", answers + " " + tldr_text)]
    add("O20", "No banned phrases in opening answers and TL;DR", not hits, "minor", ", ".join(hits) or "none",
        "Swap for plain words.")

    fails = [c for c in checks if c["status"] == "fail"]
    blockers = [c for c in fails if c["severity"] == "blocker"]
    majors = [c for c in fails if c["severity"] == "major"]
    result = {"agent": "outline-lint", "file": a.path, "refresh": is_refresh, "h2s": len(h2s),
              "planned_words": total, "verdict": "pass" if not blockers and not majors else "revise",
              "counts": {"blocker": len(blockers), "major": len(majors),
                         "minor": len([c for c in fails if c["severity"] == "minor"]),
                         "passed": len([c for c in checks if c["status"] == "pass"])},
              "checks": checks}
    if a.out:
        Path(a.out).parent.mkdir(parents=True, exist_ok=True)
        Path(a.out).write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    if a.json and not a.out:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        icon = {"pass": "✅", "fail": "❌", "info": "ℹ️ "}
        print(f"\n{a.path}\n{'refresh · ' if is_refresh else ''}{len(h2s)} H2s · {total} planned words · verdict: "
              f"{result['verdict'].upper()} · blockers {len(blockers)} · majors {len(majors)} · minors {result['counts']['minor']}\n")
        for c in checks:
            sev = "" if c["status"] == "pass" else f" [{c['severity']}]"
            print(f"{icon[c['status']]} {c['id']} {c['check']}{sev} — {c['detail']}")
    return 1 if (blockers or majors) else 0


if __name__ == "__main__":
    sys.exit(main())
