---
name: red-team
description: Week loop. Attacks a plan, epic, decision or initiative before you commit to it - finds the 3-7 load-bearing assumptions that would kill it, each with the observable way it fails and a test you can run this week. Use for "red-team this", "poke holes in", "what could kill this". Not for a generic risk list.
argument-hint: "[file | pasted plan]"
---

# Red-team

Five real kill-assumptions with tests beat twenty generic risks. Attack the artifact, not the author, and don't soften findings.

## Step 1: Load

- The artifact: the file in `$ARGUMENTS`, or the pasted text. If neither, ask for it.
- Its parent context: the initiative file it belongs to (`Initiatives/`), especially any "Product beliefs" already validated (those are not findings), and decisions in `Loose Notes/Work/` it depends on.

## Step 2: Find load-bearing assumptions

List 3-7 assumptions the plan needs to be true. Look across these lenses:
- **Customer priority** - do they want this more than the other things they'd ask for?
- **Behavior** - will people actually do the new thing, or keep the workaround?
- **Adoption** - who has to change what, and why would they?
- **Dependencies and sequencing** - what must land first, owned by whom?
- **Effort and scope** - what makes this twice as big as planned?

Qualification test: for each assumption, write the specific, observable way it fails. If you can't, drop it. "Adoption may be low" is banned; "fewer than 1 in 5 pilot clinics post a swap in week 2" qualifies.

## Step 3: Attack table

| # | Claim the plan relies on | Fails if (observable) | Evidence to get this week | Impact | Testability |
|---|---|---|---|---|---|
| 1 | Clinic managers want staff to swap without approval | 4 of 5 managers interviewed insist on approving every swap | 5 x 15-min calls with managers from the support queue | High | High |

Rank by impact times testability. Anything you could settle in two minutes from files already in the workspace, settle it and list it under "Settled during red-team" instead.

## Step 4: Report

In chat: the table, the settled items, and a 1-2 line verdict (proceed / proceed after test N / rethink).

Then offer numbered next steps; the user picks with "1,3":
1. Save the report as `Loose Notes/Work/YYYY-MM-DD - Red-team - [Topic].md` and link it in today's journal.
2. Add the top assumptions to the initiative file's beliefs or open questions (show the exact lines first).
3. Propose validation tasks for `Dashboard/tasks.md`.
