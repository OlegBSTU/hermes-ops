---
name: daily-operations-scheduler
description: "Use to maintain daily task files and operations reports."
version: 1.0.0
author: Hermes Agent + user
license: MIT
metadata:
  hermes:
    tags: [tasks, operations, scheduling, review]
---

# Personal task and daily operations scheduler

## When to Use

Use when maintaining the daily task files, producing a brief/wrap, or reviewing the week.

Workspace files: `G:\hermes-ops\tasks\TODAY.md`, `BACKLOG.md`, `DONE.md`, `WEEKLY_REVIEW.md`; client follow-ups are in `G:\hermes-ops\clients\PIPELINE.csv`.

## Morning brief

Read TODAY, overdue dates, active pipeline experiments (pipeline prototype folders and run logs), and pipeline CSV. Provide a compact priority brief and the three most time-sensitive follow-ups. Do not invent deadlines or mark work complete. If TODAY does not establish a date, ask or label it unknown instead of assuming.

## Evening wrap

Move only tasks explicitly marked complete (checkbox checked or clear completion evidence in the instructions) from TODAY into DONE with completion date and original wording. Roll unfinished items only when the planning date is explicit, preserving status, notes, priorities, and due dates; if no date is set, retain the checklist and report the missing date rather than guessing tomorrow. Do not erase or claim success on ambiguous items. Report moved, rolled, blocked, and newly urgent items in a short EOD summary.

## Weekly review

Summarize actual task completion, client-pipeline counts/conversion from recorded CSV data, active prototype milestones from run logs, blockers, and next week's priorities. State the exact date range and data limitations. Never create conversion claims from missing or unrecorded stages.

## Delivery and safety

Scheduled digests are routed to the configured Telegram home chat. Keep Discord enabled for manual use. Messages should be concise and actionable. Do not send outreach or change client status unless explicitly requested; task-file maintenance is limited to the rules above.
