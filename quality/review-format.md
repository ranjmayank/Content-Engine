# Review format — every reviewer returns this

Reviewers write one JSON file per round to `<run>/reviews/r<round>-<agent>.json`. No prose reviews: the editor and the gate need findings they can act on and count.

```json
{
  "agent": "seo-aeo-auditor",
  "round": 1,
  "draft": "01-draft-v1.md",
  "verdict": "revise",
  "score": null,
  "checks": [
    {
      "id": "A05",
      "status": "fail",
      "severity": "blocker",
      "where": "H2 #3 “How much did usage-based pricing grow in 2026?”",
      "evidence": "Opens with “Let's start with the numbers.”",
      "fix": "Replace the first sentence with a direct answer that names the entity, the figure, the source and its date."
    },
    { "id": "A06", "status": "pass", "severity": "major", "where": "", "evidence": "", "fix": "" }
  ],
  "needs_input": [],
  "notes": "≤3 lines, only what the checks can't say."
}
```

## Rules

- **One entry per check ID you own**, every round, including passes (so the gate can see nothing was skipped). Use `"status": "na"` only when the check can't apply (e.g. L24 on a Decode post).
- **`severity`** comes from `quality/blog-checklist.md`. Don't raise or lower it.
- **`where`** points to the spot: heading text, paragraph number, FAQ question.
- **`evidence`** quotes the draft (≤25 words). No evidence, no fail.
- **`fix`** is an instruction the editor can carry out without guessing, ideally the replacement text. "Make it more engaging" is not a fix.
- **`verdict`**: `pass` (no failed blocker/major), `revise`, or `needs_input` (only the author can resolve it). Put the exact questions for them in `needs_input`.
- **`score`**: only the voice-reviewer fills it, with the content-feedback scorecard: `{"engagement":7,"seo":8,"aeo":8,"eeat":6,"clarity":8,"originality":6,"conversion":7,"overall":7}`.
- Don't rewrite the article. Reviewers find and prescribe; the editor changes text.
