#!/usr/bin/env bash
# End-to-end smoke test: setup → scanner → audit → topic render, all against a local fixture site.
# Usage: bash tests/run.sh      (needs python3; no network)
set -euo pipefail
REPO="$(cd "$(dirname "$0")/.." && pwd)"
WORK="$(mktemp -d)"; PORT=8765
trap 'kill $SRV 2>/dev/null || true; rm -rf "$WORK"' EXIT
cp -r "$REPO" "$WORK/repo"; cd "$WORK/repo"
rm -f engine.config.json scanner/sources/sources.json scanner/sources/territories.json
export NO_PROXY=127.0.0.1 no_proxy=127.0.0.1
ok() { echo "  ✓ $1"; }

echo "0. quick setup (the browser form's path) and setup check"
SETUP_BRAND="Fit Daily" SETUP_SITE="fitdaily.example" SETUP_NAME="Sam Lee" SETUP_NICHE="health-fitness — Health & fitness" \
  SETUP_TIMEZONE="London" python3 setup/quick.py >/dev/null
python3 - <<'PY'
import json
c = json.load(open("engine.config.json"))
assert c["brand"]["site"] == "https://fitdaily.example" and c["niche"]["preset"] == "health-fitness"
assert c["cadence"]["timezone"] == "Europe/London" and c["_setup"]["mode"] == "quick"
assert len(json.load(open("scanner/sources/sources.json"))) >= 5
PY
ok "quick setup writes settings from the form fields"
GITHUB_ACTIONS=true python3 setup/check.py | grep -q "Do this next" && ok "setup check runs"
rm -f engine.config.json scanner/sources/sources.json scanner/sources/territories.json

echo "1. setup (answers file)"
python3 - <<'PY'
import json; c=json.load(open("engine.config.example.json")); c["use_preset_sources"]=False; json.dump(c,open("/tmp/ce-answers.json","w"))
PY
python3 setup/init.py --answers /tmp/ce-answers.json >/dev/null
test -f engine.config.json && test -f scanner/sources/territories.json && grep -q "Pricing & packaging" CLAUDE.md && ok "config, territories, CLAUDE.md written"

echo "2. fixture site"
cd tests/fixture-site
NOW="$(python3 -c 'import email.utils;print(email.utils.formatdate())')"
cat > feed.xml <<XML
<?xml version="1.0"?><rss version="2.0"><channel><title>T</title>
<item><title>Usage-based pricing study: SaaS firms raised prices</title><link>http://127.0.0.1:$PORT/index.html</link><pubDate>$NOW</pubDate></item>
<item><title>Onboarding and activation tips for product-led growth</title><link>http://127.0.0.1:$PORT/blog/post-a.html</link><pubDate>$NOW</pubDate></item>
<item><title>Celebrity gossip</title><link>http://127.0.0.1:$PORT/blog/orphan.html</link><pubDate>$NOW</pubDate></item>
</channel></rss>
XML
python3 -m http.server $PORT --bind 127.0.0.1 >/dev/null 2>&1 & SRV=$!
cd "$WORK/repo"; sleep 1

echo "3. scanner"
echo "[{\"name\":\"Fixture\",\"category\":\"Pricing & packaging\",\"why\":\"test\",\"site\":\"http://127.0.0.1:$PORT/\",\"type\":\"rss\",\"url\":\"http://127.0.0.1:$PORT/feed.xml\"}]" > scanner/sources/sources.json
(cd scanner && python3 fuel_scanner.py --config sources --init --no-notion >/dev/null)
D=$(ls scanner/sources/digests/digest-*.md | tail -1)
grep -q "Top picks (2)" "$D" && grep -q "Celebrity gossip" "$D" && ok "digest ranks pillar stories as top picks"
grep -q "🟢" scanner/sources/SOURCES.md && ok "SOURCES.md health report"

echo "4. SEO audit"
python3 seo-audit/audit.py --site "http://127.0.0.1:$PORT/" --delay 0 --external --out "$WORK/audit" >/dev/null
python3 - "$WORK/audit/latest.json" <<'PY'
import json,sys
r=json.load(open(sys.argv[1])); ids={i["id"] for i in r["issues"]}
want={"no-https","ai-search-blocked","ai-training-blocked","broken-internal-link","client-error","multiple-h1","missing-h1",
      "invalid-structured-data","heading-skip","noindex","canonicalized","sitemap-non-indexable","orphan-page","no-llms-txt",
      "images-missing-alt","missing-description","thin-content","article-missing-dates","article-missing-author",
      "faq-schema-mismatch","hreflang-invalid","hreflang-no-return","images-missing-dimensions","heavy-images",
      "generic-anchor-text","empty-anchor","broken-external-link","sitemap-stale"}
miss=want-ids
assert not miss, f"missing issues: {miss}"
assert r["site"]["crawler_access"]["GPTBot"] is False and r["site"]["crawler_access"]["Googlebot"] is True
assert 0 < r["score"] < 100
print(f"  ✓ {len(want)} expected issues found, score {r['score']}")
PY

echo "5. topic list render"
cp tests/sample-topic-list.json content/topic-lists/2026-01-15.json
python3 tools/render_topics.py content/topic-lists/2026-01-15.json >/dev/null
grep -q "Growth Notes\|example.com" content/topic-lists/2026-01-15.md && test -f content/topic-lists/latest.html && ok "markdown, email and page rendered"

echo "6. static-site export"
cat > "$WORK/post.md" <<'MD'
# Test post

Slug: /test-post
Meta description: Test.
Tags: a, b
Last updated: 2026-01-15
Author: Alex Doe — test

---
Body.

## Frequently asked questions
**Question one?**
Answer one.
MD
python3 tools/export_post.py "$WORK/post.md" --site "$WORK/site" --dir content/blog --filename "{date}-{slug}.md" >/dev/null
grep -q 'question: "Question one?"' "$WORK/site/content/blog/2026-01-15-test-post.md" && ok "front matter with FAQ written"

echo "7. demo analytics"
python3 tests/make_demo_analytics.py "$WORK/data/2026-01-15" >/dev/null
python3 analytics/analyze.py --data "$WORK/data/2026-01-15" >/dev/null
grep -q "Bing-only demand" analytics/reports/latest.md && grep -q "Striking distance" analytics/reports/latest.md && ok "report with Search Console, GA4 and Bing sections"

echo "7b. Clarity history in the report"
mkdir -p analytics/clarity
cat > analytics/clarity/history.csv <<'CSV'
date,dimension,value,metric,field,number
2026-01-10,Total,all,Traffic,totalSessionCount,40
2026-01-10,URL,https://example.com/pricing,Traffic,totalSessionCount,12
2026-01-10,URL,https://example.com/pricing,RageClickCount,sessionsWithMetricPercentage,9
2026-01-10,Channel,Organic,Traffic,totalSessionCount,25
CSV
python3 analytics/analyze.py --data "$WORK/data/2026-01-15" >/dev/null
grep -q "11a. UX fixes" analytics/reports/latest.md && grep -q "/pricing" analytics/reports/latest.md && ok "Clarity UX fixes section"
rm -rf analytics/clarity/history.csv

echo "7c. emails (dry run, no SMTP)"
TODAY=$(python3 -c "import sys; sys.path.insert(0,'tools'); import engine_config as E; print(E.today())")
cp content/topic-lists/2026-01-15.email.html "content/topic-lists/$TODAY.email.html"
python3 tools/send_topic_email.py --dry-run | head -1 | grep -q "topics — $TODAY" && ok "topic email builds from today's list"
cat > "content/drafts/$TODAY.json" <<JSON
{"date":"$TODAY","status":"partial","day_type":"Decode","topic_id":"t1","topic":"Test topic","pillar":"Pricing & packaging",
 "why":"because","drafts":[{"format":"Decode post","title":"A <b>title</b>","file":"content/decode/x.md","words":600,"score_before":"6/10","score_after":"8/10"}],
 "needs_attention":["check source"],"runner_up":["t2"]}
JSON
OUT=$(python3 tools/send_drafts_email.py --dry-run)
echo "$OUT" | head -1 | grep -q "drafts partly done — $TODAY: Test topic" && echo "$OUT" | grep -q "6/10 → <b>8/10</b>" \
  && echo "$OUT" | grep -q "A &lt;b&gt;title&lt;/b&gt;" && ok "drafts email: subject, scores, escaping"
python3 tools/send_drafts_email.py --date 1999-01-01 | grep -q "No drafts manifest" && ok "drafts email skips a missing day"
(MAIL_TO="" SMTP_HOST="" python3 tools/send_drafts_email.py 2>&1 || true) | grep -q "MAIL_TO" && ok "drafts email refuses without settings"
python3 -c "import sys; sys.path.insert(0,'tools'); import os; os.environ['MAIL_TO']='a@x.com,\n b@y.com; c@z.com'; import mailer; assert mailer.recipients()==['a@x.com','b@y.com','c@z.com']" && ok "MAIL_TO parsing"

echo "7d. skills and references"
for f in .claude/skills/*/SKILL.md; do head -4 "$f" | grep -q "^name: " && head -4 "$f" | grep -q "^description: " || { echo "bad front matter: $f"; exit 1; }; done
python3 - <<'PY'
import re, glob, os
bad = []
for f in glob.glob(".claude/**/*.md", recursive=True):
    for m in re.findall(r"`(\.\./[^`]+?\.md|references/[^`]+?\.md)`", open(f).read()):
        base = os.path.dirname(f)
        cands = [os.path.normpath(os.path.join(base, m)), os.path.normpath(os.path.join(".claude", m)),
                 os.path.normpath(os.path.join(os.path.dirname(base), m)), os.path.normpath(os.path.join(base, "..", "..", m))]
        if not any(os.path.exists(c) for c in cands):
            bad.append(f"{f}: {m}")
assert not bad, "missing referenced files:\n" + "\n".join(bad)
PY
ok "every skill has front matter; referenced files exist"

echo "8. schedules"
python3 setup/schedule.py --dry-run | grep -q "cron" && ok "cron conversion"
echo "9. multi-agent pipeline"
python3 scripts/seo_lint.py tests/fixture-drafts/good-decode.md >/dev/null && ok "lint passes a clean draft"
cat > "$WORK/lint-cfg.json" <<'JSON'
{"brand": {"site": "https://example.com", "handles": {"linkedin": "https://www.linkedin.com/in/your-name/"}},
 "voice": {"banned_phrases": ["delve"]}, "pipeline": {"confidential_terms": ["Acme Corp"]}}
JSON
(python3 scripts/seo_lint.py tests/fixture-drafts/bad-decode.md --config "$WORK/lint-cfg.json" --out "$WORK/lint.json" >/dev/null && exit 1) || true
python3 - "$WORK/lint.json" <<'PY'
import json, sys
r = json.load(open(sys.argv[1])); failed = {c["id"] for c in r["checks"] if c["status"] == "fail"}
want = {"L15", "L17", "L19", "L25", "L28", "L29", "L30", "L31"}
assert want <= failed, f"lint missed: {want - failed}"
assert r["verdict"] == "revise" and r["counts"]["blocker"] >= 4
PY
ok "lint catches leaked prompt text, placeholders, confidential names, private links, heading skips, cut-off sentences"
python3 scripts/seo_lint.py tests/fixture-drafts/good-decode.md --live --json | python3 -c "import json,sys; r=json.load(sys.stdin); ids={c['id'] for c in r['checks']}; assert r['mode']=='live' and 'L01' not in ids and 'L28' in ids" \
  && ok "lint --live skips draft-only checks"
python3 - <<'PY'
import glob, os, re
agents = {os.path.basename(f)[:-3] for f in glob.glob(".claude/agents/*.md")}
assert len(agents) >= 10, agents
for f in glob.glob(".claude/agents/*.md"):
    head = open(f).read().split("---")[1]
    assert re.search(r"^name: " + re.escape(os.path.basename(f)[:-3]) + r"$", head, re.M), f"{f}: name must match file name"
    assert re.search(r"^description: ", head, re.M), f"{f}: no description"
for f in glob.glob(".claude/commands/*.md"):
    t = open(f).read()
    assert "blog-pipeline/SKILL.md" in t or "engine/SKILL.md" in t, f"{f}: should point at the blog-pipeline or engine skill"
skill = open(".claude/skills/blog-pipeline/SKILL.md").read()
for a in agents:
    assert f"`{a}`" in skill or a in skill, f"blog-pipeline skill never runs {a}"
bad = []
for f in glob.glob(".claude/agents/*.md") + glob.glob(".claude/commands/*.md") + [".claude/skills/blog-pipeline/SKILL.md", "docs/multi-agent-pipeline.md"]:
    for m in re.findall(r"`((?:\.claude|quality|scripts|tools)/[^`<>*\s]+?\.(?:md|py|json))`", open(f).read()):
        if not os.path.exists(m):
            bad.append(f"{f}: {m}")
assert not bad, "missing files:\n" + "\n".join(bad)
PY
ok "10 agents wired to the pipeline skill and commands; every referenced file exists"

echo "10. outlines"
python3 scripts/outline_lint.py tests/fixture-outlines/good-outline.md >/dev/null && ok "outline lint passes a complete outline"
(python3 scripts/outline_lint.py tests/fixture-outlines/bad-outline.md --out "$WORK/olint.json" >/dev/null && exit 1) || true
python3 - "$WORK/olint.json" <<'PY2'
import json, sys
r = json.load(open(sys.argv[1])); failed = {c["id"] for c in r["checks"] if c["status"] == "fail"}
want = {"O04", "O06", "O08", "O12", "O16", "O19"}
assert want <= failed, f"outline lint missed: {want - failed}"
o18 = next(c for c in r["checks"] if c["id"] == "O18")
assert "38%" in o18["detail"], o18
PY2
ok "outline lint catches missing sections, opening answers, dangling fan-out rows, unsourced numbers, private links"
for f in .claude/agents/seo-aeo-auditor.md .claude/agents/voice-reviewer.md .claude/agents/fact-checker.md .claude/agents/blog-editor.md; do
  grep -q "## Outline mode" "$f" || { echo "no outline mode: $f"; exit 1; }; done
grep -q "Mode: outline / outline-review" .claude/skills/blog-pipeline/SKILL.md && grep -q "outline-template.md" .claude/skills/blog-post/SKILL.md \
  && ok "reviewers, pipeline and blog-post skill know the outline template"

echo "10b. ease of use"
python3 - <<'PY2'
import json, re
eng = open(".claude/skills/engine/SKILL.md").read()
import glob, os
skills = {os.path.basename(os.path.dirname(f)) for f in glob.glob(".claude/skills/*/SKILL.md")} - {"engine"}
routed = {s for s in skills if f"`{s}`" in eng}
missing = sorted(skills - routed)
assert not missing, f"engine router doesn't route: {missing}"
pipe = open(".claude/skills/blog-pipeline/SKILL.md").read()
assert "Intake — ask everything once" in pipe and "standing-answers.md" in pipe
assert "sources/S<n>.md" in open(".claude/agents/blog-brief.md").read() and "saved copies first" in open(".claude/agents/fact-checker.md").read()
c = json.load(open("engine.config.example.json"))["pipeline"]
assert c["reviewers"]["decode"] == ["fact-checker"] and c["outline_round2"] == "failed_only"
assert "Step 3b" in open(".claude/skills/engine-setup/SKILL.md").read()
PY2
ok "one front door routes every skill; intake, standing answers, source cache and review tiers wired"

echo "11. instagram skills and tools"
for s in instagram-posts instagram-reels instagram-stories instagram-humanizer instagram-comment-drafter instagram-reply-handler \
         instagram-dm instagram-viral-research instagram-analytics instagram-profile-optimizer instagram-repurpose; do
  test -f ".claude/skills/$s/SKILL.md" || { echo "missing skill $s"; exit 1; }
  grep -q "instagram-bundle.md" ".claude/skills/$s/SKILL.md" || { echo "$s doesn't read the bundle"; exit 1; }; done
! grep -rqE "~/\.claude/instagram|/ig-[a-z]+\b" .claude/skills/instagram-*/SKILL.md || { echo "leftover original paths"; exit 1; }
ok "11 instagram skills, all reading instagram-bundle.md"
printf 'I lost $18,000 because of one missing contract.\nHey guys, today I wanted to talk about content strategy\n' > "$WORK/hooks.txt"
python3 .claude/skills/instagram-reels/hookscore.py "$WORK/hooks.txt" --json | python3 -c "import json,sys; r=json.load(sys.stdin); r=r if isinstance(r,list) else r.get('hooks', r.get('results', [])); s=sorted(r, key=lambda x: -x['score']); assert s[0]['score'] > s[-1]['score'] and 'contract' in s[0]['hook']" \
  && ok "hook scorer ranks a concrete hook above a greeting"
printf 'I lost $18,000 because of one missing contract.\nSection 4. Payment on delivery, not on approval.\nThat one change is worth $18,000 to me.\n' > "$WORK/script.txt"
python3 .claude/skills/instagram-reels/beats.py "$WORK/script.txt" --target 30 --wpm 165 | grep -q "BEAT SHEET" && ok "beat timer" || { echo "beats failed"; exit 1; }
printf 'We raised prices 40%% last March and lost one client. Here is the email.\n\nComment PRICING and I will send it.\n\n#pricing #saas\n' > "$WORK/cap.txt"
(python3 .claude/skills/instagram-posts/caption.py "$WORK/cap.txt" > "$WORK/cap.out" || true); grep -q "WHAT THE FEED SHOWS" "$WORK/cap.out" && ok "caption linter shows the feed cut" || { echo "caption failed"; exit 1; }
printf "In today's fast-paced world we delve into robust ideas \xe2\x80\x94 stop scrolling.\n" > "$WORK/slop.txt"
python3 .claude/skills/instagram-humanizer/humanize.py "$WORK/slop.txt" -o "$WORK/clean.txt" >/dev/null 2>&1
(python3 .claude/skills/instagram-humanizer/detect.py "$WORK/clean.txt" > "$WORK/det.out" || true)
! grep -qiE "delve|robust|—|stop scrolling" "$WORK/clean.txt" && grep -q "HUMAN SCORE" "$WORK/det.out" \
  && ok "humanizer strips slop and em dashes; detector scores" || { echo "humanizer failed"; exit 1; }
printf 'account\tfollowers\tmedian\tviews\thook\n@a\t48000\t11000\t412000\tnobody tells you your first 30 reels are supposed to flop\n' > "$WORK/cap.tsv"
python3 .claude/skills/instagram-viral-research/swipe.py "$WORK/cap.tsv" --out "$WORK/swipe.md" >/dev/null 2>&1; grep -q "Nobody Tells You" "$WORK/swipe.md" && ok "swipe file names formulas from instagram-reels/hooks.json" || { echo "swipe failed"; exit 1; }

echo "All tests passed."
