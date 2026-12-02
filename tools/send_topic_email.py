#!/usr/bin/env python3
"""Email today's topic list.

Uses content/topic-lists/<today>.email.html (written by the topic-list task — Claude scheduled task or
the Claude API workflow). If that didn't run, sends the scanner's top picks from the newest digest instead.

Sends at most one email a day: content/topic-lists/.sent records "<date> full|picks". A top-picks
fallback can be followed by the full list the same day (if the list lands late), never the reverse.

Usage: python3 tools/send_topic_email.py [--force] [--dry-run]
SMTP settings: see tools/mailer.py (SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASS, MAIL_TO, MAIL_FROM).
TOPIC_PAGE_URL (optional) links the web page of the list."""
import argparse, glob, html, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine_config as EC
import mailer

ap = argparse.ArgumentParser()
ap.add_argument("--force", action="store_true", help="send even if today's email already went out")
ap.add_argument("--dry-run", action="store_true", help="print the subject and HTML instead of sending")
args = ap.parse_args()

today = EC.today().isoformat()
root = EC.ROOT
site = EC.SITE_NAME
page_url = (os.environ.get("TOPIC_PAGE_URL") or "").strip()

full = os.path.join(root, "content", "topic-lists", f"{today}.email.html")
marker = os.path.join(root, "content", "topic-lists", ".sent")
sent = open(marker).read().split() if os.path.exists(marker) else []
already = sent[1] if len(sent) == 2 and sent[0] == today else None
if not args.force and not args.dry_run and (already == "full" or (already == "picks" and not os.path.exists(full))):
    print(f"Already sent today's email ({already}); nothing to do.")
    sys.exit(0)

if os.path.exists(full):
    body = open(full).read()
    subject = f"{site} topics — {today}"
else:
    digests = sorted(glob.glob(os.path.join(root, "scanner", "sources", "digests", "digest-*.md")))
    if not digests:
        sys.exit("No topic list and no digest found; nothing to send.")
    md = open(digests[-1]).read()
    picks = re.findall(r"^- \[(.+?)\]\((\S+?)\) — (.+?)(?:  ·|  `|$)", md.split("## Other")[0], re.M)[:25]
    rows = "".join(f'<li><a href="{html.escape(u)}">{html.escape(t)}</a> — {html.escape(s)}</li>' for t, u, s in picks)
    body = (f'<div style="font-family:Arial,sans-serif;max-width:680px"><h2>{html.escape(site)} — scanner top picks</h2>'
            f'<p>The full topic list wasn\'t built today, so here are the scanner\'s top picks from {os.path.basename(digests[-1])[7:17]}.</p>'
            f'<ol>{rows}</ol>' + (f'<p><a href="{html.escape(page_url)}">Last full topic list</a></p>' if page_url else '') + '</div>')
    subject = f"{site} top picks — {today} (topic list not built)"

if args.dry_run:
    print(subject)
    print(body)
    sys.exit(0)

to = mailer.send(subject, body, "Open in a mail app that shows HTML." + (f" Or view the page: {page_url}" if page_url else ""))
open(marker, "w").write(f"{today} {'full' if os.path.exists(full) else 'picks'}\n")
print("sent", subject, "to", ", ".join(to))
