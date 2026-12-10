---
name: guide
description: Interactive 8-module learning path through the 3 loops (meeting, day, week) and the guardrail, run on the ShiftSwap practice company in samples/. Use for "/guide", "teach me the workspace", "where do I start".
argument-hint: "[module number 1-8, or 'next', or 'reset']"
---

# Guide

An interactive tour through the 3 loops. Each module runs a real skill on the made-up ShiftSwap company in `samples/shiftswap/`, and modules build on each other's files. Designed for PMs, designers, analysts, or engineers - the skill adapts framing to the role set in `AGENTS.md`.

## Pre-emit checklist (run BEFORE every chat message in this skill)

Before you send any message while `/guide` is active, audit your draft against these rules. If any fails, fix it before sending.

1. **Vault paths are backticked.** Any token that looks like a file path (contains `/` or ends in `.md`) must be wrapped in backticks so the editor renders it as a clickable reference. A path without backticks is a bug - it renders as plain text and the user can't click it.
2. **File-argument commands use a plain path.** Write `` `/meeting samples/shiftswap/transcript-swap-kickoff.txt` ``, without an `@` prefix: `@` attaches files in Claude Code but is passed literally in Grok and Antigravity.
3. **Module intros below are printed verbatim.** Each module has a literal intro block in this file. Print that block exactly as written - do not rephrase, do not add extra paragraphs, do not strip backticks. The blocks are short on purpose.
4. **Gate order.** If the current turn is a first-run orientation, a resume, or a numeric jump, the message ends with `Ready to start Module N? (y/n/skip)` and nothing else - no module intro on the same turn. If the user just typed `next`, there is NO gate - go straight to the next module's verbatim intro.

## Progress tracking

Progress is stored in `.agents/memory/guide-progress.md`. The `.agents/memory/` directory ships with the template (see its `README.md`), so do NOT run `mkdir` or `ls` to check - read it directly, and if it does not exist, treat it as a first run and create it.

When you create the progress file for the first time, use this content (substitute today's date for `YYYY-MM-DD`):

```markdown
---
tags: GuideProgress
started: YYYY-MM-DD
---

# /guide progress

- [ ] Module 1: /meeting
- [ ] Module 2: /follow-ups
- [ ] Module 3: /prep-meeting
- [ ] Module 4: /today
- [ ] Module 5: Guardrail
- [ ] Module 6: /red-team
- [ ] Module 7: Week loop (/health + /weekly-plan light)
- [ ] Module 8: Extend your workspace
```

Mark a module complete (`[x]`) only once the user finishes it (see "End-of-module recap" for the specific moment).

## Mode selection

Keep tool calls minimal and silent - no shell `ls`, no `mkdir`, no "let me check..." narration. The user wants a coach, not a script.

Check `$ARGUMENTS`:

- **Empty** (`/guide` with no args):
  - Read `.agents/memory/guide-progress.md`.
  - If Read returns "file does not exist", it's a first run: show the **First-run orientation block** (verbatim), create the progress file with `Write`, then stop. The orientation block ends with the "Ready to start Module 1? (y/n/skip)" prompt. On the user's next turn with `y`, print the **Module 1 verbatim intro** and stop.
  - If progress exists, show the **Resume line** (one line: `` You're on Module N of 8 - [Module title]. `/guide <n>` to jump, `/guide reset` to start over. ``), then ask `Ready to start Module N? (y/n/skip)`, then stop. On `y`, print the **Module N verbatim intro**.

- **`next`**:
  - Read `.agents/memory/guide-progress.md`.
  - If missing, treat exactly like empty (first-run flow).
  - If progress exists, find the first uncompleted module and print its **verbatim intro** directly - NO "Ready?" gate. The user already said `next`; asking again is friction.

- **A number 1-8** (e.g. `/guide 3`):
  - Read (or create) progress file.
  - Print one line: `Jumping to Module N - [title].`
  - Ask `Ready to start Module N? (y/n/skip)` and stop.
  - On `y`, print the **Module N verbatim intro**.

- **`reset`**:
  - Overwrite `guide-progress.md` with a fresh copy (all modules unchecked, `started:` = today).
  - Print one line: `Progress reset.`
  - Then show the **First-run orientation block**.

The "Ready?" prompt at a gate is the ONLY prompt for that turn. Do not preview the intro on the same turn as a gate - that buries the gate.

Answers at a "Ready?" gate:
- `y` - print the module's verbatim intro on the next turn
- `n` - stop (one-line acknowledgement)
- `skip` - mark the current module `[x]`, move to the next gate

---

## First-run orientation block (print verbatim)

```
Welcome to **/guide** - an interactive tour of the shipped skills.

**What this is**: 8 short modules (~5-10 min each) through the 3 loops, run on ShiftSwap, a made-up startup in `samples/shiftswap/` (you play Alex, its PM). Do 1-2 per session over days, not all at once. Progress is saved in `.agents/memory/guide-progress.md`, so you can stop and resume. The framing adapts to the role set in `AGENTS.md`.

**The 8 modules**:
Meeting loop
1. `/meeting` - a transcript into a note where every action item has an owner (or visibly doesn't)
2. `/follow-ups` - what you promised in earlier meetings and never tracked
3. `/prep-meeting` - a brief built around what you want out of the next meeting
Day loop
4. `/today` - close yesterday, capacity from now, max 3 focus items
Guardrail
5. Watch the guardrail block a private note from reaching a shared folder
Week loop
6. `/red-team` - attack a plan before you commit to it
7. `/health` + `/weekly-plan light` - Friday check, Monday plan
Beyond the loops
8. Extend your workspace - the craft skills, and how to write your own

**Commands**:
- `/guide` - continue / resume (or start at Module 1 the first time)
- `/guide next` - go to the next uncompleted module (no confirmation)
- `/guide <n>` - jump to a specific module (e.g. `/guide 3`)
- `/guide reset` - wipe progress and start over

**At a "Ready?" gate**: `y` start, `n` stop, `skip` mark done and move on.

Ready to start Module 1? (y/n/skip)
```

Print this block and STOP on the same turn. Do not append the Module 1 intro here - it's for the next turn, after `y`.

---

## Module verbatim intros

Each intro below is printed verbatim when the user is ready to start that module (after `y` to a gate, or directly after `next`). Do not rephrase, do not strip backticks, do not add extra paragraphs.

### Module 1 intro

```
**Module 1 of 8 - Meeting loop: the note** (~5 min)

`/meeting` reads the transcript first, writes the note, and sorts every action item into yours, someone else's or unowned. Only yours become tasks. Input: `samples/shiftswap/transcript-swap-kickoff.txt` - a 6-minute kickoff where two things get said and nobody owns them.

**To run now**: type `/meeting samples/shiftswap/transcript-swap-kickoff.txt` yourself, or say `run it`.
```

### Module 2 intro

```
**Module 2 of 8 - Meeting loop: what slipped** (~3 min)

`/follow-ups` checks the action items from earlier meetings against `Dashboard/tasks.md`: done, in progress, or missing. It changes nothing. Input: two earlier ShiftSwap syncs in `samples/shiftswap/meetings/`.

**To run now**: type `/follow-ups samples/shiftswap/meetings` yourself, or say `run it`.
```

### Module 3 intro

```
**Module 3 of 8 - Meeting loop: the prep** (~4 min)

`/prep-meeting` asks what you want out of a meeting, then builds a short brief around that goal: how to land it with each person, what's open from last time, what to ask. It will find the kickoff note you made in Module 1.

**To run now**: type `/prep-meeting pilot scope review with Maya and Priya tomorrow - profiles in samples/shiftswap/people-profiles.md` yourself, or say `run it`. No calendar needed.
```

### Module 4 intro

```
**Module 4 of 8 - Day loop** (~5 min)

`/today` in the morning closes yesterday if you forgot to, counts the focus hours left from now, and picks at most 3 focus items. Low energy means fewer. It uses the tasks you added in Modules 1-2.

**To run now**: type `/today morning` yourself, or say `run it`. Have a rough idea of today's meetings ready to paste.
```

### Module 5 intro

```
**Module 5 of 8 - Guardrail** (~3 min)

Anything meant for other people goes into `shared/`. The guardrail blocks a write there if it contains a name from `.guardrail/blocklist.txt` or a note marked `visibility: private`. To see it work, I'll add the practice name `Maya` (ShiftSwap's made-up CEO) to your blocklist, then try to copy your kickoff note into `shared/`. I remove the word afterwards.

**To run now**: say `run it`.
```

### Module 6 intro

```
**Module 6 of 8 - Week loop: red-team** (~5 min)

`/red-team` finds the 3-7 assumptions a plan can't survive without, each with the observable way it fails and a test you can run this week. Input: `samples/shiftswap/swap-plan.md`, the v1 plan from the kickoff.

**To run now**: type `/red-team samples/shiftswap/swap-plan.md` yourself, or say `run it`.
```

### Module 7 intro

```
**Module 7 of 8 - Week loop: Friday and Monday** (~8 min)

Friday: `/health` finds unlinked notes and action items that never became tasks. Monday: `/weekly-plan light` turns what's open into 3-5 priorities and pushes back if you plan too much. Both run on the files you made in Modules 1-6.

**To run now**: type `/health 400` yourself (the practice notes are dated January 2026, so look back 400 days), or say `run it`. I'll offer `/weekly-plan light` right after.
```

### Module 8 intro

```
**Module 8 of 8 - Extend your workspace** (~5 min)

The loops are the core. Six craft skills sit next to them: `/decision`, `/communicate`, `/create-epic`, `/user-journey`, `/competitive-research` and `/opportunity-solution-tree`. Then you write your own.

**To run now** (a decision from the kickoff): type `/decision request-and-approve vs auto-approve for shift swap v1` yourself, or say `run it`. After it runs, I'll show you how to add or write a skill.
```

---

## Role adaptation

Read `AGENTS.md` for the user's role. Adapt framing lightly - do NOT rewrite the verbatim intros. Add at most one sentence of role-framing AFTER the verbatim intro (on the same turn, before stopping) when the role is clearly non-default:

- **Designer**: "For your role, the meeting loop works the same for design critiques, and Module 8's `/user-journey` is your craft skill."
- **Analyst / Researcher**: "For your role, Module 6 (red-team) and Module 8's `/competitive-research` map most directly to your work."
- **Engineer**: "For your role, frame Module 6 as a pre-mortem on a technical plan."
- **PM / Senior PM / Head of Product** (default): no extra sentence needed.

Keep it to one sentence. The intros do the heavy lifting.

---

## Running a module (after the intro prints)

After the verbatim intro, stop and wait. The user drives from here:

- **"run it"** (or similar): you invoke the skill on their behalf. Narrate one short line first ("Running `/meeting` on the sample - it'll ask you to confirm any tasks before writing."). Let the other skill do its thing. When it's done, jump straight to the **end-of-module recap**.
- **User runs the command themselves**: step back, let the other skill run. When they return to the guide thread, print the **end-of-module recap**.
- **"skip"**: mark the module done and go to the next module's verbatim intro directly (no gate - same as `next`).
- **"stop" / "later" / "n"**: acknowledge in one line and exit. Do not mark the module done.

**Never create files, tasks, or notes without the per-skill confirmation the other skill already bakes in.** The guide itself never writes workspace content - it only invokes skills and updates `.agents/memory/guide-progress.md`. The one exception is Module 5, below.

### Module 5 (Guardrail) runtime rule

On `run it`:
1. Append the line `Maya  # guide practice name - remove after Module 5` to `.guardrail/blocklist.txt` (create the file if missing). Say so in one line.
2. Find the kickoff note from Module 1 in `Meetings/`. If it doesn't exist, use `samples/shiftswap/swap-plan.md` instead and say so.
3. Try to write a copy of it to `shared/kickoff-for-team.md` with your normal file-write tool. The guardrail should block it. Show the block message.
   - If nothing blocks it (the hook isn't loaded in this tool), delete the copy, run `python3 scripts/guardrail.py check` to show the same check by hand, and tell the user how to load hooks in their tool: Claude Code loads `.claude/settings.json` automatically; Grok needs the folder trusted (`/hooks-trust`); Antigravity reads `.agents/hooks.json`.
4. Remove the practice line from `.guardrail/blocklist.txt`.
5. Say what a clean version would look like: the same note with names and the company replaced by roles. Then go to the recap, and mention `python3 scripts/guardrail.py install-git-hook <team repo>` for a shared repo.

### Module 7 runtime rule

After `/health` finishes, say one line: `` Friday done. Ready for Monday (`/weekly-plan light`)? Say `run it` or run it yourself. `` After it finishes, go to the recap. If the user says `next` before the second step, ask once whether to run it or mark the module done.

---

## End-of-module recap

When a module finishes, print a short conversational recap - not a code-fenced card. Include:

1. **One line marking completion**: `Module N of 8 done (N/8 complete).`
2. **One or two lines on what was just created**, with real filenames in backticks.
3. **One short line on when to reach for this skill in real work** (the takeaway).
4. **One line pointing to the next module**: `` Next: Module N+1 - [title]. [One-line hook]. Say `next` to start. ``

Then update `.agents/memory/guide-progress.md` - mark this module `[x]`.

For **Module 8**, use the end-of-guide block below instead.

Example tone for Module 1 recap (write fresh each time, don't copy verbatim):

> Module 1 of 8 done (1/8 complete). The kickoff note is at `Meetings/2026-01-20 - Shift swap kickoff.md`, your scope task is in `Dashboard/tasks.md`, and the two things nobody owned (pilot clinics, consent wording) sit under Open Questions instead of vanishing. After every real call, reach for `/meeting` with the transcript. Next: Module 2 - what slipped from earlier meetings. Say `next` to start.

---

## End-of-guide block (use for Module 8 recap)

After Module 8's `/decision` run and the parts 2-3 narration, mark Module 8 complete and print:

```
**You've completed /guide.** All 8 modules done.

You now run on 3 loops:
- Meeting loop: `/prep-meeting` before, `/meeting` after, `/follow-ups` on Friday
- Day loop: `/today` every morning
- Week loop: `/health` Friday, `/weekly-plan` Monday, `/red-team` before you commit to a plan
- And the guardrail under all of them

**What to do next**:
1. Delete the practice notes from `Meetings/` and the practice tasks from `Dashboard/tasks.md` (or keep them as examples).
2. Add your real company, product, customer and colleague names to `.guardrail/blocklist.txt`.
3. Tomorrow morning, start with `/today`. After your first real meeting, run `/meeting`.
4. When you do the same thing three times, write a skill for it - copy a folder in `.agents/skills/` as a starter.

Go ship something.
```

Do NOT skip the prominent completion message. This is the moment the user has been working toward - they deserve a clear "done" signal.

---

## Module reference material

The blocks below are reference material - what each skill does and what artifacts to expect - NOT scripts to paste into chat. Use them for recaps and mid-module Q&A.

### Module 1 reference: /meeting
- **Artifacts**: `Meetings/2026-01-20 - Shift swap kickoff.md`, 1-2 tasks in `Dashboard/tasks.md`, a journal link if a journal for that date exists.
- **Expected buckets**: yours - the one-page scope by Friday; others' - Tomasz's overtime spike, Priya's ticket export; unowned - lining up 5 pilot clinics, the consent wording.
- **Recap point**: the unowned items are the ones that usually vanish. Mention the three input modes (file, paste, browse).

### Module 2 reference: /follow-ups
- **Expected**: the churn summary is done; "interview the two churned clinics", "draft the kickoff agenda" and "ask Priya for manager quotes" are missing because they never reached `Dashboard/tasks.md`. Tasks for Others are ignored on purpose.
- **Recap point**: this is why `/meeting` keeps others' items out of the checkboxes.

### Module 3 reference: /prep-meeting
- **Uses**: `samples/shiftswap/people-profiles.md` (named in the command, since `Dashboard/people-profiles.md` is still empty) and the Module 1 note. When you run it for the user, pass that path and tell the skill there is no calendar.
- **Recap point**: the goal question is what makes the brief short.

### Module 4 reference: /today
- **Artifacts**: today's journal filled, 🎯 on focus tasks in `Dashboard/tasks.md`.
- **Recap point**: capacity is counted from now, so a 4 PM plan is honest.

### Module 5 reference: Guardrail
- **Pieces**: `scripts/guardrail.py`, `.guardrail/blocklist.txt` (gitignored), `.guardrail/shared-paths.txt`, hooks in `.claude/settings.json` (Claude Code, Grok) and `.agents/hooks.json` (Antigravity), and `install-git-hook` for shared repos (works with any tool).

### Module 6 reference: /red-team
- **Likely kill-assumptions**: managers approve every swap anyway; staff keep texting; the notification service needs work for two-party flows; 5 pilot clinics with nobody owning recruitment.
- **Recap point**: one of these links back to an unowned item from Module 1.

### Module 7 reference: /health + /weekly-plan light
- **Expected health findings**: the kickoff note unlinked (no journal for 2026-01-20), orphaned action items if Module 1 tasks were declined.
- **Recap point**: the week loop reads what the meeting and day loops wrote.

### Module 8 reference: Extend your workspace
- **Part 1**: `/decision` on request-and-approve vs auto-approve, using the kickoff note as context.
- **Part 2 (narrate after the decision runs)**: how to add an external skill - check license (MIT / Apache OK), copy the folder into `.agents/skills/`, keep attribution, restart your AI tool, test it, add it to `AGENTS.md`. Browse [phuryn/pm-skills](https://github.com/phuryn/pm-skills); `/opportunity-solution-tree` is a worked example (see its `ATTRIBUTION.md`).
- **Part 3 (narrate after part 2)**: how to write your own - one skill per workflow you repeat 3+ times, `.agents/skills/[name]/SKILL.md` with frontmatter (`name`, `description`, `argument-hint`) and a workflow body. Write the description as a router: what it does, when to use it, and "Not for X (use /y)". Name it by the action (`/meeting`), not the object.
- **Recap**: use the **End-of-guide block** above. Mark Module 8 done.

---

## Notes

- Modules are designed to be done over days, not in one sitting. 1-2 per session is sustainable.
- The guide never writes workspace content - only skills do, after their own confirmation. The guide writes `.agents/memory/guide-progress.md`, plus the temporary practice line in Module 5.
- If a module's sample file is missing, tell the user and stop - do not invent sample content on the fly.
- `reset` starts over cleanly; `skip` moves on without completing.
