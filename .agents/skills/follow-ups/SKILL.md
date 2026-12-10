---
name: follow-ups
description: Meeting loop, step 3. Read-only check of your action items from recent meeting notes against Dashboard/tasks.md - done, in progress or missing. Use on Friday, before a 1:1, or for "what did I promise and forget". Not for other people's tasks.
argument-hint: "[days, default 14 | folder, default Meetings/]"
---

# Follow-ups

The meeting note said you would do it. Did it make it into your task list, and is it done? This skill answers that and changes nothing. It can run as a helper agent inside `/weekly-plan`.

## Input

- A number in `$ARGUMENTS` sets the window in days (default 14).
- A folder path sets where to look (default `Meetings/`). With a folder and no number, read every note in it (the guide uses `samples/shiftswap/meetings/`, whose dates are in the past).

## Step 1: Collect your action items

Read every meeting note in the folder dated within the window (date from the file name `YYYY-MM-DD - ...`). From each, take:
- Checkbox lines under `## Action Items`. These are yours by convention.
- Lines elsewhere that name the workspace owner (from `AGENTS.md`) or use "I'll" / "me" as the owner.

Ignore `## Tasks for Others` entirely. When a line's owner is unclear, treat it as someone else's and list it under "Unclear owner" instead of guessing.

## Step 2: Match against tasks

Read `Dashboard/tasks.md` (all sections, open and checked). For each action item, fuzzy-match by meaning, not exact words:

| Status | Rule |
|---|---|
| ✅ Done | Checked in the meeting note, or a matching task is checked in `Dashboard/tasks.md`. |
| 🟡 In progress | A matching open task exists. Note if it is past due. |
| 🔴 Missing | No matching task anywhere. This is what slipped. |

## Step 3: Report in chat

1. One line: "N action items from M meetings in the last D days: X done, Y in progress, Z missing."
2. A table of 🔴 Missing and overdue 🟡, oldest first: item, meeting (backtick path), age in days, due date if any.
3. A short list of ✅ Done (one line each), so the win is visible.
4. "Unclear owner" items, if any.

End with: "Reply with numbers to turn missing items into tasks, for example `1,3`." If the user replies, propose the task lines in the `Dashboard/tasks.md` format and add them after a yes. Without a reply, nothing changes.
