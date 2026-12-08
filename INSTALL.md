# Installing the Content Engine — instructions for Claude

You're reading this because someone pasted this repo's link and asked you to install it. Ask **one** question first, then follow that path. Never ask for passwords or API keys in chat; secrets go into GitHub's own settings pages, which the person fills in themselves.

> **Which do you want?**
> 1. **Skills only** — write, review and engage from Claude right away (blog posts with the review agents, LinkedIn, Instagram, Reels, audits). 2 minutes.
> 2. **The full engine** — everything in 1, plus a daily news scan, your Search Console/GA4/Bing data, a topic list emailed every morning and a weekly SEO audit, running free on GitHub Actions. About 15 minutes.

## 1. Skills only

**In Claude Code**, run:
```
/plugin install content-engine --marketplace ranjmayank/content-engine
```
(Older Claude Code: `/plugin marketplace add ranjmayank/content-engine`, then `/plugin install content-engine@content-engine`.)

**No plugin support?** Copy the engine into the project instead:
```bash
git clone --depth 1 https://github.com/ranjmayank/content-engine /tmp/content-engine
cp -r /tmp/content-engine/{.claude,quality,scripts,templates} .
cp /tmp/content-engine/engine.config.example.json .
```

Then run the `engine-setup` skill: it asks about their brand, site, niche, voice and channels, and writes `engine.config.json` in the project, plus their stories and standing permissions (15 minutes, optional but it's what stops later posts asking the same questions). Finish by showing the `/engine` menu.

## 2. The full engine

1. **Their own copy:** with the GitHub CLI and their permission, `gh repo create <their-name>/<repo> --private --template ranjmayank/content-engine --clone`; or send them to https://github.com/ranjmayank/content-engine → **Use this template** → **Create a new repository** → **Private**, then clone it.
2. **Set up:** run the `engine-setup` skill in the clone (it writes `engine.config.json`, the source list and `CLAUDE.md`, then walks through every access step), or point them at the browser route: **Actions → 1 · Set up my engine → Run workflow** (`docs/START-HERE.md`).
3. **Commit and push** the setup files (ask first).
4. **Check:** **Actions → 2 · Check my setup → Run workflow** shows what works and the one thing to do next.
5. **Optional, later:** Search Console/GA4/Bing/Clarity keys and the topic email (`docs/START-HERE.md` Part 2), and the Claude scheduled tasks for the daily topic list and drafts (`docs/daily-cadence.md`).

Afterwards: "Type `/engine` to start — or just tell me what you want to write."
