---
description: Multi-agent blog pipeline — brief → writer → parallel reviewers (lint, SEO/AEO, voice, facts) → editor → gate, max 2 rounds. 'new' for a full run, 'review' to check an existing draft.
argument-hint: 'new "<topic>" [deep|decode] | review <draft.md> | daily <draft.md>'
---

Follow `.claude/skills/blog-pipeline/SKILL.md`, **mode: the first word of the arguments (new / review / daily); a bare topic means new, a bare path means review**, with these arguments: `$ARGUMENTS`
