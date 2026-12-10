---
name: prep-meeting
description: Meeting loop, step 1. Asks what you want out of an upcoming meeting, then builds a short brief around that goal - who's there and how they like to work, recent context, open items from last time, and 2-3 questions to ask. Read-only. Use for "prep my next meeting" or "brief me on the 2pm". Not for processing a meeting that happened (use /meeting).
argument-hint: "[meeting title | next]"
---

# Prep a meeting

A brief is only useful if it is built around what you want out of the meeting. So this skill asks for the goal first, then gathers only what serves it. It writes nothing.

## Step 1: Find the meeting

- If a calendar tool is available, find the event matching `$ARGUMENTS` (title words) in the next 7 days, or the next event if the argument is `next` or empty. Take title, time, attendees and agenda from it.
- If not, ask the user to paste the invite or say who is coming and what it's about. Say in one line that no calendar tool was found.

## Step 2: Ask for the goal (one question)

"What do you want out of this meeting?" Offer 2-3 goals you infer from the title and agenda (for example "Get a yes on the pilot scope", "Unblock the API estimate") plus "Just brief me". This is a small choice, so a question picker is fine.

## Step 3: Gather (in parallel, read-only)

- `Dashboard/people-profiles.md`: role, working style, preferred channel and tone for each attendee. Note anyone without a profile.
- The last note in `Meetings/` with the same title or the same attendees: its open Action Items, Tasks for Others and Open Questions.
- `Dashboard/tasks.md`: your open tasks that mention an attendee or the topic.
- `Initiatives/` and `Loose Notes/Work/`: notes from the last 30 days that match the topic.
- Optional, if a search tool for docs or chat exists: one or two searches for the topic over the past week. Link what you find; don't paste it.

## Step 4: Write the brief in chat

At most about 30 lines. No file. In this order:

1. **Goal** - the user's answer, one line.
2. **When / who** - time, length, attendees with one-line role.
3. **How to land it** - for each key person, what they care about and how to frame your ask for them (from the profile). Skip people with no profile and say so.
4. **Context** - 3-5 bullets of what changed since last time, each with its source note.
5. **Open from last time** - open items with owner, especially yours. Flag anything overdue.
6. **Ask these** - 2-3 questions that move the goal forward.

End with one line: "After the meeting, run `/meeting` on the transcript or your notes."

## Notes

- Never invent context. If there is no prior meeting or profile, say "first meeting on record" and keep the brief shorter.
- Don't fetch whole recordings or long docs; link them.
