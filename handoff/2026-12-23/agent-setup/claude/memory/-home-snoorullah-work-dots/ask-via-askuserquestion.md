---
name: ask-via-askuserquestion
description: "Every question to the user goes through the AskUserQuestion tool, never as prose, even when a skill (e.g. grilling) prescribes a text format"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 8fffb6db-9901-47e4-99a5-8e12c578f0b1
  modified: 2026-12-14T16:15:30.066Z
---

Always ask the user questions with the AskUserQuestion tool: recommended option first, one
self-contained question each, at most 4 per call. Never write questions as prose in a reply,
and never ask in the same turn as a report.

**Why:** the user has said this many times; prose questions get lost in their terminal (ADHD,
long replies abandoned). A skill's own question format (grilling's ❓/➡️ rounds) does not
override it.

**How to apply:** when a skill says "ask a round", send that round as one AskUserQuestion call
(split into calls of ≤4). Put any context a question needs inside the question text itself.
