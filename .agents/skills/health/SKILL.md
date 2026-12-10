---
name: health
description: Week loop. Read-only audit of the workspace - unlinked notes, missing journals, your meeting action items that never became tasks, priority drift, stale initiatives - as one numbered report you can fix by replying "fix 1,2". Use on Friday or for "check my workspace". Not for planning (use /weekly-plan).
argument-hint: "[quick | days]"
---

# Health

A workspace only works as memory if notes are linked and promises are tracked. This check finds the gaps. It changes nothing unless the user asks for a fix.

## Step 1: Gather (one batch)

- Run `python3 scripts/health.py --days 14` from the workspace root. It prints `SEVERITY<TAB>CHECK<TAB>detail` lines.
  If Python isn't available, do the same checks by reading the files (say so in one line).
- Read `Dashboard/tasks.md` and `Dashboard/Weekly P-Tasks.md`.

`quick` skips check 5 and runs only on the last 7 days (`--days 7`). A number sets the window in days (`/health 400` passes `--days 400`).

## Step 2: Turn script output into findings

| # | Check | Severity | How |
|---|---|---|---|
| 1 | Unlinked notes | HIGH | `unlinked-note` lines. A note no journal links to is a note you'll never find again. |
| 2 | Orphaned action items | HIGH | `open-action-item` lines are candidates. Fuzzy-match each against `Dashboard/tasks.md`; only the ones with no match are findings. |
| 3 | Incomplete journals | MEDIUM | `missing-journal` and `empty-focus` lines (weekends are already skipped). Report as a count with dates, not one finding per day. |
| 4 | P-task drift | MEDIUM | This week's P-tasks in `Weekly P-Tasks.md` with no open or done subtask in `Dashboard/tasks.md`. |
| 5 | Stale initiatives | LOW | `stale-initiative` lines. |

## Step 3: Report

One line score first: "Workspace health: 2 high, 1 medium, 0 low."
Then a numbered list grouped HIGH, MEDIUM, LOW. Each item says what is wrong and the fix you'd make, for example:
"1. `Meetings/2026-04-15 - Planning sync.md` is not linked from any journal - fix: add it under Notes in the 15 April journal."

End with: "Reply `fix 1,2` to apply fixes, or `ok` to leave it."

## Step 4: Fix (only on request)

Apply each requested fix. Journal links and status markers are mechanical and need no extra confirmation. New tasks for orphaned action items are proposed first, in the `Dashboard/tasks.md` format, and added after a yes.
