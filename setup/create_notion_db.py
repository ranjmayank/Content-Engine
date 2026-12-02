#!/usr/bin/env python3
"""Create the engine's Notion databases.

  (default)  the Content Fuel Database — the columns the scanner writes to
  --drafts   the Daily Content Drafts database — where the daily-drafts run saves drafts for review

1. notion.so/profile/integrations → New integration (internal) → copy the secret.
2. Open (or create) the Notion page that should hold the database → ••• → Connections → add your integration.
3. Copy the page ID (the 32 characters at the end of the page URL).
4. NOTION_TOKEN=secret_xxx python3 setup/create_notion_db.py <page-id>            (Fuel Database)
   NOTION_TOKEN=secret_xxx python3 setup/create_notion_db.py --drafts <page-id>   (Daily Content Drafts)
5. Fuel: put the printed database ID in the GitHub secret NOTION_DATABASE_ID, and the token in NOTION_TOKEN.
   Drafts: connect Notion in Claude (Settings → Connectors) and put the database URL (or its collection://… ID)
   in engine.config.json → drafts.notion_data_source, and set integrations.notion to true.

Fuel columns: Idea (title) · Source (news/work/data/bank) · Territory (your pillars) · Link · Angle · Status (Raw → Scored → Scheduled → Published / Archived) · Score
Drafts columns: Draft (title) · Date · Topic · Topic ID · Format · Pillar · Status (Needs review → Approved → Published / Rejected) · Feedback score · Word count · Primary keyword · Sources
"""
import json, os, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COLORS = ["blue", "green", "purple", "red", "pink", "orange", "yellow", "brown", "gray"]


def main():
    token = os.environ.get("NOTION_TOKEN")
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    drafts = "--drafts" in sys.argv[1:]
    if not token or not args:
        sys.exit(__doc__)
    page = args[0].split("-")[-1].split("?")[0]
    try:
        cfg = json.load(open(os.path.join(ROOT, "engine.config.json")))
    except FileNotFoundError:
        cfg = {}
    pillars = [p["name"] for p in cfg.get("niche", {}).get("pillars", [])] + ["News"]
    name = (cfg.get("brand", {}).get("name") or "Content") + (" — Daily Content Drafts" if drafts else " — Fuel Database")
    sel = lambda names, colors=COLORS: {"select": {"options": [{"name": n[:100], "color": colors[i % len(colors)]} for i, n in enumerate(names)]}}
    if drafts:
        body = {
            "parent": {"type": "page_id", "page_id": page},
            "title": [{"type": "text", "text": {"content": name}}],
            "properties": {
                "Draft": {"title": {}},
                "Date": {"date": {}},
                "Topic": {"rich_text": {}},
                "Topic ID": {"rich_text": {}},
                "Format": sel(["Deep post", "Decode post", "LinkedIn post", "LinkedIn carousel", "Medium article", "Reel script", "Run summary"]),
                "Pillar": sel(pillars[:-1] + ["From your data"]),
                "Status": sel(["Needs review", "Approved", "Published", "Rejected"], ["yellow", "blue", "green", "gray"]),
                "Feedback score": {"rich_text": {}},
                "Word count": {"number": {}},
                "Primary keyword": {"rich_text": {}},
                "Sources": {"rich_text": {}},
            },
        }
        return create(token, body, drafts)
    body = {
        "parent": {"type": "page_id", "page_id": page},
        "title": [{"type": "text", "text": {"content": name}}],
        "properties": {
            "Idea": {"title": {}},
            "Source": {"select": {"options": [{"name": n, "color": c} for n, c in
                                              zip(["news", "work", "data", "bank"], COLORS)]}},
            "Territory": {"select": {"options": [{"name": n[:100], "color": COLORS[i % len(COLORS)]} for i, n in enumerate(pillars)]}},
            "Link": {"url": {}},
            "Angle": {"rich_text": {}},
            "Status": {"select": {"options": [{"name": n, "color": c} for n, c in
                                              zip(["Raw", "Scored", "Scheduled", "Published", "Archived"], ["gray", "yellow", "blue", "green", "brown"])]}},
            "Score": {"number": {}},
        },
    }
    return create(token, body, drafts)


def create(token, body, drafts=False):
    req = urllib.request.Request("https://api.notion.com/v1/databases", data=json.dumps(body).encode(), method="POST",
                                 headers={"Authorization": f"Bearer {token}", "Notion-Version": "2022-06-28",
                                          "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            d = json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"Notion said {e.code}: {e.read().decode()[:300]}\n(Is the integration connected to that page?)")
    print("Created:", d.get("url"))
    if drafts:
        print('Put this in engine.config.json → "drafts": {"notion_data_source": "' + d.get("url", d["id"]) + '"} and set integrations.notion to true.')
    else:
        print("NOTION_DATABASE_ID =", d["id"].replace("-", ""))


if __name__ == "__main__":
    main()
