#!/usr/bin/env python3
"""Email the "today's drafts are done" note.

Reads content/drafts/<date>.json (written and pushed by the daily drafting run — see content/drafts/README.md)
and sends one email per day listing the topic, each draft with its feedback score, its file in the repo and
its Notion page (if you use Notion), plus anything that needs your eye. content/drafts/.sent records the last date sent.

Usage: python3 tools/send_drafts_email.py [--date YYYY-MM-DD] [--force] [--dry-run]
SMTP settings: the same as the topic email (tools/mailer.py). GITHUB_REPOSITORY / GITHUB_SERVER_URL
(set by GitHub Actions) build the file links; locally, set "repo" in engine.config.json."""
import argparse, html, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine_config as EC
import mailer

ap = argparse.ArgumentParser()
ap.add_argument("--date")
ap.add_argument("--force", action="store_true", help="send even if today's note already went out")
ap.add_argument("--dry-run", action="store_true", help="print the subject and HTML instead of sending")
args = ap.parse_args()

day = args.date or EC.today().isoformat()
folder = os.path.join(EC.ROOT, "content", "drafts")
path = os.path.join(folder, f"{day}.json")
marker = os.path.join(folder, ".sent")

if not os.path.exists(path):
    print(f"No drafts manifest for {day}; nothing to send.")
    sys.exit(0)
if not (args.dry_run or args.force) and os.path.exists(marker) and open(marker).read().strip() == day:
    print(f"Already sent the drafts email for {day}; nothing to do.")
    sys.exit(0)

m = json.load(open(path))
e = html.escape
repo = os.environ.get("GITHUB_REPOSITORY") or EC.REPO
server = os.environ.get("GITHUB_SERVER_URL", "https://github.com")
file_url = (lambda f: f"{server}/{repo}/blob/main/{f}") if repo else None
cell = 'style="padding:8px;border-bottom:1px solid #eee'

rows = ""
for d in m.get("drafts", []):
    score = ""
    if d.get("score_before") or d.get("score_after"):
        score = f'{e(str(d.get("score_before", "?")))} → <b>{e(str(d.get("score_after", "?")))}</b>'
    links = []
    if d.get("notion_url"):
        links.append(f'<a href="{e(d["notion_url"])}">Notion</a>')
    if d.get("file"):
        links.append(f'<a href="{e(file_url(d["file"]))}">GitHub</a>' if file_url else e(d["file"]))
    words = f'{d["words"]:,} words' if isinstance(d.get("words"), int) else ""
    rows += ("<tr>"
             f'<td {cell}"><b>{e(d.get("format", ""))}</b><br><span style="color:#444">{e(d.get("title", ""))}</span></td>'
             f'<td {cell};white-space:nowrap">{words}</td>'
             f'<td {cell};white-space:nowrap">{score}</td>'
             f'<td {cell};white-space:nowrap">{" · ".join(links)}</td></tr>')

attention = "".join(f"<li>{e(x)}</li>" for x in m.get("needs_attention", []))
runners = "".join(f"<li>{e(x)}</li>" for x in m.get("runner_up", []))
summary = m.get("summary_url")
status = m.get("status", "done")
headline = "Today's drafts are ready for review" if status == "done" else "Today's drafts are partly done — check the notes"
review = ("Review in Notion, set Status to Approved, then publish by hand." if any(d.get("notion_url") for d in m.get("drafts", []))
          else "Review the files in the repo, then publish by hand.")

body = f"""<div style="font-family:Arial,sans-serif;max-width:720px;color:#111">
<h2 style="margin-bottom:4px">{e(headline)}</h2>
<p style="color:#666;margin-top:0">{e(day)} · {e(m.get("day_type", ""))} day · {e(m.get("pillar", ""))}</p>
<h3 style="margin-bottom:4px">{e(m.get("topic", ""))}</h3>
<p>{e(m.get("why", ""))}</p>
<table style="border-collapse:collapse;width:100%;font-size:14px">
<tr style="text-align:left;background:#f6f6f6"><th style="padding:8px">Draft</th><th style="padding:8px">Length</th>
<th style="padding:8px">Feedback</th><th style="padding:8px">Open</th></tr>{rows}</table>
{f'<h4>Needs your eye</h4><ul>{attention}</ul>' if attention else ''}
{f'<h4>Runner-up topics</h4><ul>{runners}</ul>' if runners else ''}
{f'<p><a href="{e(summary)}">Run summary</a></p>' if summary else ''}
<p style="color:#888;font-size:12px">Nothing has been published. {e(review)}</p>
</div>"""
subject = f"{EC.SITE_NAME} drafts {'ready' if status == 'done' else 'partly done'} — {day}: {m.get('topic', '')}"[:200]

if args.dry_run:
    print(subject)
    print(body)
    sys.exit(0)

to = mailer.send(subject, body, f"{headline}: {m.get('topic', '')}." + (f" Run summary: {summary}" if summary else ""))
open(marker, "w").write(day + "\n")
print("sent", subject, "to", ", ".join(to))
