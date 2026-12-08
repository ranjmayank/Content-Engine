# Pipeline runs

One folder per run of the multi-agent blog pipeline (`/blog-pipeline`). Nothing in here is published; it's the audit trail.

```
content/pipeline-runs/2026-12-05-<slug>/
├── run-log.md            # mode, topic, tier, one line per step with minutes
├── 00-brief.md           # blog-brief: research, source cards, outline (reviewers read only "## Reviewer brief")
├── 01-draft-v1.md        # blog-writer: publishable post + JSON-LD only
├── 01-writer-notes.md    # blog-writer: deviations, open questions, image brief, cascade hooks
├── reviews/
│   ├── r1-lint.json      # scripts/seo_lint.py
│   ├── r1-seo-aeo.json   # seo-aeo-auditor
│   ├── r1-voice.json     # voice-reviewer (content-feedback score)
│   ├── r1-facts.json     # fact-checker
│   ├── r1-linkedin.json  # format-reviewer (from /cascade-review), also -medium, -reel
│   └── r2-*.json         # round 2: lint + only the reviewers that had failures
├── 02-draft-v2.md        # blog-editor
├── 02-changelog.md       # blog-editor: check ID → change
├── gate.json             # orchestrator: status + open checks
├── final.md              # what goes to you
├── summary.md            # the short report
├── publish.md            # (after approval) draft-publisher: draft link + checklist
├── author-final.md       # (later) the version you published — for /blog-learn
└── learning.md           # (later) feedback-learner's proposed rules
```

`edit-log.csv` (created by `/blog-learn`) tracks how much you still edit per post. That's the number this whole system exists to bring down.
