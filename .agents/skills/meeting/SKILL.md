---
name: meeting
description: Meeting loop, step 2. Turns a transcript or raw notes into a structured meeting note, transcript-first, with every action item sorted into yours, someone else's or unowned, and proposes only your tasks for Dashboard/tasks.md. Use after any meeting, or for "process my meeting". Not for preparing a meeting (use /prep-meeting).
argument-hint: "[meeting file | pasted transcript | browse]"
---

# Process a meeting

You turn what was said in a meeting into a note that someone who missed the call could follow, and you make ownership explicit. Action items vanish when nobody owns them, so this skill shows the unowned ones instead of guessing.

## Rules that make this skill work

1. **Transcript beats summary.** If a transcript exists, it is the source of truth. An AI summary or the user's notes are a scaffold. When the user's notes say something stronger than the transcript supports, flag it.
2. **Evidence for every action item.** Each candidate shows where it came from: `[timestamp] "short verbatim quote"` from a transcript, or the line from the notes.
3. **Three ownership buckets.** Yours, someone else's, or unowned. Only yours become checkboxes. Others' become plain bullets under "Tasks for Others". Unowned go to "Open Questions" unless the user claims them.
4. **Dedupe first.** Drop anything already done in the meeting itself or already in `Dashboard/tasks.md` (any section, including checked items) before you propose it.

## Step 0: Find the input

`$ARGUMENTS` decides the mode:

| Input | Mode |
|---|---|
| A file path | Read it. If it already has "Decisions" and "Action Items" sections, warn and ask before rewriting. |
| Pasted text | Use it. Ask for the date and title only if they aren't in the text. |
| Nothing, or `browse` | List the files in `Meetings/` that are still raw (no "Decisions" section). If a meeting recording tool or calendar tool is available, also list today's and yesterday's recorded meetings that have no note yet. Ask which one, as a numbered list. |

Mark each candidate `[transcript]`, `[notes only]` or `[no content]`, so the user knows what the note will be based on.

## Step 1: Read everything in one go

Before asking anything, read in parallel:
- The transcript and any notes or AI summary for this meeting.
- `Dashboard/people-profiles.md` (how to spell and tag each attendee).
- `Dashboard/tasks.md` (for dedupe).
- `Initiatives/` and `Loose Notes/Work/` file names (for the Related section).

If the transcript has speaker labels like "Speaker 1" or one speaker holds most of the lines, note an attribution warning: names may be wrong, and the ownership step must lean on what was said, not who said it.

## Step 2: Extract

From the transcript (or notes):
- Title, date (the meeting's date, not today's), attendees.
- Topics, with the reasoning behind each conclusion.
- Decisions: what was decided, and by whom when it matters.
- Action item candidates, each with evidence and a proposed owner.
- Open questions: unresolved points, plus unowned action items.

Spell people as in the profiles; spell technical terms exactly as said in the transcript.

## Step 3: Write the note

Write `Meetings/YYYY-MM-DD - [Title].md` from `templates/meeting-note.md` (or rewrite the source file in place). Fill every section, including the **Source** line: what the note is based on (transcript / notes), how reliable the speaker labels are, and any gaps (for example a 10-minute stretch with no transcript).

## Step 4: Link it

Add `- [[YYYY-MM-DD - Title]] - one-line summary` under `## Notes` in that day's journal (`journals/YYYY/MM-Month/DD-MM-YYYY.md`). If that journal doesn't exist, add it to today's journal with the meeting date in front. Never create a journal for a past day. No confirmation needed.

## Step 5: Confirm ownership and tasks (one message)

Show one message in this shape, then wait:

```
Yours (proposed for Dashboard/tasks.md, This week):
1. Draft the sequencing decision - due 2026-04-18 - P2
   [00:41:10] "I'll write it up and send it round by Friday"
2. ...

Someone else's (stay in the note only):
- Share ticket data with design - #Priya

Unowned (go to Open Questions unless you claim one):
3. Check whether enterprise customers need a downtime notice
   [00:52:03] "someone should check that"

Already tracked or done (skipped):
- ...

Reply: "ok" to add 1-2, a list like "1,3" to pick, or "3 mine" to claim an unowned item.
```

Priorities: P2 if it blocks someone or has a deadline this week, P3 for normal work, P4 for nice-to-have. Default P3. No deadline in the meeting means no due date. Resolve relative dates ("next Wednesday") from the meeting date, and if a due date is already in the past, say so in the proposal.

## Step 6: Apply

- Append the confirmed tasks to "This week" in `Dashboard/tasks.md`:
  `- [ ] Action - source: [[YYYY-MM-DD - Title]] - due: YYYY-MM-DD - priority: P3`
- Move claimed unowned items into the note's Action Items; leave the rest in Open Questions.
- If a decision touches an initiative in `Initiatives/`, propose the exact line to add under its "Decisions made" section. Never apply it without a yes.

## Output

Write prose, not a form. Name the note with a backtick path, say how many tasks were added and how many items are unowned, and end with the next step, for example: "Run `/follow-ups` on Friday to see what slipped."

Inside the note file, keep `[[wikilinks]]` for Related and `source:` fields.

## Notes

- Use the meeting's date, not today's.
- If attendees are unclear, ask once.
- Long transcript or several meetings at once: process each meeting as a helper agent if your tool has them, each writing a draft you review before saving.
