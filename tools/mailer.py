"""Shared SMTP sender for the engine's emails (topic list, drafts done).

Settings come from environment variables (GitHub Actions secrets/variables, or a local .env):
  SMTP_HOST, SMTP_PORT (587 = STARTTLS, 465 = SSL), SMTP_USER, SMTP_PASS, MAIL_FROM (optional), MAIL_TO
MAIL_TO may hold several addresses separated by commas, semicolons, spaces or line breaks.
Stray spaces and line breaks pasted into any setting are ignored.
"""
import os
import re
import smtplib
import sys
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText


def env(name, default=""):
    return (os.environ.get(name) or default).strip()


def recipients():
    return [a for a in re.split(r"[\s,;]+", os.environ.get("MAIL_TO") or "") if "@" in a]


def ready():
    """(ok, reason) — whether every setting needed to send is present."""
    if not recipients():
        return False, "Set MAIL_TO (a repository variable or secret: Settings → Secrets and variables → Actions)."
    if not (env("SMTP_HOST") and env("SMTP_USER") and env("SMTP_PASS")):
        return False, "SMTP_HOST, SMTP_USER and SMTP_PASS secrets are not set yet."
    return True, ""


def send(subject, html_body, plain_text):
    ok, why = ready()
    if not ok:
        sys.exit(why + " Email not sent.")
    to = recipients()
    host, user, pw = env("SMTP_HOST"), env("SMTP_USER"), env("SMTP_PASS")
    port = int(env("SMTP_PORT", "587") or 587)
    msg = MIMEMultipart("alternative")
    msg["Subject"], msg["From"], msg["To"] = subject, env("MAIL_FROM") or user, ", ".join(to)
    msg.attach(MIMEText(plain_text, "plain"))
    msg.attach(MIMEText(html_body, "html"))
    with (smtplib.SMTP_SSL(host, port) if port == 465 else smtplib.SMTP(host, port)) as s:
        if port != 465:
            s.starttls()
        s.login(user, pw)
        s.sendmail(msg["From"], to, msg.as_string())
    return to
