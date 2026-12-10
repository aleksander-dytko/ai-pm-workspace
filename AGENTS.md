# AI PM Workspace

This is the operating system for an AI-powered product management workspace. Your AI tool reads this file at the start of every session, so it knows who you are, how the workspace is organized and how to behave. It works the same in Claude Code, Grok CLI and Antigravity (all three read `AGENTS.md`).

If you just cloned this repo, run `/personalize` (or say "personalize my workspace") to fill in your identity. Everything below is the template a fresh user sees.

## Identity & Context

**Owner**: [YOUR NAME], [YOUR ROLE] at [YOUR COMPANY]
**Focus areas**: [YOUR PRODUCT AREAS - e.g., "Core Platform, API strategy, customer onboarding"]
**Workspace purpose**: Personal PM workspace - private, never referenced externally

**Language**: English

---

## Company Context

**What [YOUR COMPANY] does**: [Brief description of what your company does - 1-2 sentences]

**Target customers**: [Who your customers are - e.g., "Enterprise SaaS companies", "SMB retailers"]

**Core products**:
- **[Product 1]**: [Brief description]
- **[Product 2]**: [Brief description]

**Target users**:
- **[User type 1]**: [Brief description]
- **[User type 2]**: [Brief description]

---

## The 3 loops

The skills are built to feed each other. One skill saves minutes; the loops save the week.

| Loop | Skills | What flows between them |
|---|---|---|
| **Meeting loop** | `/prep-meeting` -> `/meeting` -> `/follow-ups` | The prep brief sets the goal, the meeting note records who owns what, the follow-up check finds what slipped. |
| **Day loop** | `/today` (morning closes yesterday and plans today; evening is optional) | Focus items come from the week plan and from yesterday's "start with". |
| **Week loop** | `/weekly-plan`, `/health`, `/red-team` | Friday checks the workspace and last week's follow-ups; Monday plans 3-5 priorities; red-team attacks a plan before you commit to it. |

**Guardrails** sit under all three: `scripts/guardrail.py` blocks private content from landing in a shared place. See "Privacy rules".

---

## How tasks live in this repo

Tasks live in [Dashboard/tasks.md](Dashboard/tasks.md) - a plain-markdown checklist with three sections:

- **This week** - what you've committed to.
- **Next** - intended soon, not this week.
- **Backlog** - unscheduled.

Each task line looks like:

```
- [ ] Action description - source: [[note title]] - due: YYYY-MM-DD - priority: P3
```

Priority, due date and source are all optional.

**Optional Todoist sync**: see `docs/todoist-sync.md`. The default template works without it.

---

## Integrations (MCP servers, all optional)

### GitHub MCP (recommended)
**Use for**: repository and issue management - implementation status on epics, engineering comments, related PRs.

### [Optional] Calendar, meeting recorder, docs, Notion / Linear / Jira

Skills never hardcode a tool name. They look for a tool by what it does ("a calendar tool", "a meeting recording tool"). If one is missing, the skill asks you to paste the information instead, and says so in one line.

---

## Workspace structure & conventions

### Folder organization

```
/
|-- AGENTS.md              # This file - read by every AI tool
|-- .agents/skills/        # The skills (Claude Code sees them through .claude/skills)
|-- .agents/memory/        # State that skills keep between sessions
|-- .agents/hooks.json     # Guardrail hook for Antigravity
|-- .claude/settings.json  # Guardrail hook + permissions for Claude Code and Grok
|-- .guardrail/            # Your blocklist (gitignored) and the list of shared places
|-- scripts/               # guardrail.py, install.sh, health checks
|-- Dashboard/
|   |-- tasks.md           # In-repo task list (skills write here)
|   |-- Weekly P-Tasks.md  # Weekly priorities (P1-P5)
|   `-- people-profiles.md # Stakeholder communication profiles
|-- Initiatives/           # Working files for active initiatives
|-- epics/                 # Epic drafts (created by /create-epic)
|-- research/              # Competitive research, journeys, personas
|-- journals/              # Daily notes (YYYY/MM-Month/DD-MM-YYYY.md)
|-- Loose Notes/Work/      # Decisions, drafts, analysis
|-- Meetings/              # Meeting notes
|-- shared/                # Anything meant to leave the workspace (guardrail-checked)
|-- samples/               # Practice data: a fictional company called ShiftSwap
|-- templates/             # Note templates
`-- docs/                  # Reference docs
```

### Naming conventions

| Type | Format | Example | Location |
|------|--------|---------|----------|
| Daily note | `DD-MM-YYYY.md` | `14-02-2026.md` | `journals/2026/02-February/` |
| Work note | `YYYY-MM-DD - Title.md` | `2026-02-14 - Decision - API scope.md` | `Loose Notes/Work/` |
| Meeting note | `YYYY-MM-DD - Meeting description.md` | `2026-02-14 - Customer sync.md` | `Meetings/` |
| Initiative file | `[initiative-slug].md` | `billing-migration.md` | `Initiatives/` |
| Epic file | `YYYY-MM-DD - [Title].md` | `2026-04-20 - Unified onboarding dashboard.md` | `epics/` |
| User journey | `YYYY-MM-DD - [Persona] - [Flow].md` | `2026-04-20 - Dana - First API integration.md` | `research/journeys/` |
| Competitive research | `YYYY-MM-DD - Competitive - [Topic].md` | `2026-04-20 - Competitive - Onboarding UX.md` | `research/` |
| Red-team report | `YYYY-MM-DD - Red-team - [Topic].md` | `2026-04-20 - Red-team - Shift swap.md` | `Loose Notes/Work/` |
| Persona | `[persona-name].md` | `example-developer.md` | `research/personas/` |

### P-Tasks system
Weekly priorities live in `Dashboard/Weekly P-Tasks.md`, P1 (critical) to P5 (optional). Status markers added during review: `✅` done, `🔄` carried over, `❌` not done / deprioritized. Subtasks and standalone tasks go into `Dashboard/tasks.md` under "This week".

### Tags
`DailyNote`, `LooseNotes`, `MeetingNotes`, `Initiative`, `Epic`, `Persona`, `Journey`, `Research`, `Competitive`, `RedTeam`.

---

## How skills work in any tool

- **Running a skill**: type `/name` (Claude Code, Antigravity, Grok in a trusted folder). If slash commands don't load, say it in words ("run the meeting skill") and open `.agents/skills/<name>/SKILL.md` yourself.
- **`$ARGUMENTS`** in a skill means whatever the user typed after the command.
- **Asking the user**: small self-contained choices (4 options or fewer) may use your tool's question picker if it has one. Anything with context - lists, tables, triage - is plain text that ends with a reply format such as "ok", "1,3" or "2 Fri, 3 delete". Pickers hide the text above them.
- **Gather first, ask once**: read every file a step needs (in parallel where your tool allows) before asking anything.
- **Time**: run `date` for the current time. Count capacity from now, never from the start of the day.
- **Helpers**: where a skill says "run as a helper agent", use a subagent if your tool has one; otherwise do the work inline.
- **Missing source**: if a tool or file a skill needs is unavailable, say so in one line and continue with what you have. Never skip it silently.
- **Ending**: every skill ends with one line naming the file it made and the next step.

---

## Interaction rules

### Confirm before writing tasks
- **Never write to `Dashboard/tasks.md` without showing the proposed list first.** Number it so the user can reply "1,3,5".
- Check all three sections for duplicates before proposing.
- Mechanical workspace edits (a journal link, a status marker, an index line) need no confirmation. Anything that leaves the workspace always does.

### Formatting
- **Never use the em-dash character (Unicode U+2014).** Use a regular hyphen (`-`).
- **Slack**: single-asterisk bold (`*bold*`), `-` bullets, `:emoji_name:` format.
- **File references in chat**: wrap paths in backticks, e.g. `` `Meetings/2026-04-15 - Quarterly sync.md` ``. No markdown links with spaces, no `[[wikilinks]]` in chat. Wikilinks are still correct *inside* workspace files.
- **Chat output tone**: prose and short lists, not a fenced form with emoji headers. Code fences only for text meant to be copied verbatim.

### Style
- Lead with the action or answer, not the reasoning.
- Don't summarize what you just did; the user can see the files.
- Batch questions; avoid constant confirmation prompts.

---

## Privacy rules

1. **Never reference this workspace** in shared repositories or documents.
2. **Never copy workspace content** into other repos, shared drives or chats without the user's go-ahead.
3. **Write anything meant for others into `shared/`** (or another path in `.guardrail/shared-paths.txt`). The guardrail checks it.
4. If the guardrail blocks a write, do not work around it. Write a clean version without the private names, or ask the user.

The guardrail reads `.guardrail/blocklist.txt` (your company, product, customer and colleague names, one per line, gitignored) and blocks notes marked `visibility: private`. `/personalize` creates the blocklist for you. Run `python3 scripts/guardrail.py check` any time.

---

## Quality standards for notes and artifacts

### Every note
- Lead with the result or recommendation, not background.
- Name the owner of any follow-up action.
- Cite sources - wikilink related notes, link external docs or issues.
- Short paragraphs; bullets when it helps skimming.

### Decisions
- The decision in one line at the top, 2-3 options with pros and cons, who was involved, and a "Follow-up" section with concrete tasks.

### Meeting notes
- **Transcript beats summary.** When a transcript exists, it is the source of truth; an AI summary is only a scaffold.
- Attendees tagged with `#FirstName`. Explicit "Decisions" and "Action Items" sections.
- **Action Items holds only the owner's own items as checkboxes.** Other people's items go under "Tasks for Others" as plain bullets, so `/follow-ups` never mistakes them for yours. Items nobody owned go to "Open Questions".
- Quality bar: could someone who missed the call follow it?

### Communications
- Match tone to audience: engineering technical and specific, design user-focused, leadership strategic and concise, customers benefits-focused with no internal jargon.
- Under 200 words for Slack. Email: clear subject line, inverted-pyramid body.

---

## Available skills

### Meeting loop (3)

| Skill | Command | When to use |
|-------|---------|-------------|
| **Prep Meeting** | `/prep-meeting [title \| next]` | Before a meeting: asks what you want out of it, builds a 30-line brief around that goal. Read-only. |
| **Process Meeting** | `/meeting [file \| paste \| browse]` | After a meeting: transcript-first note, three ownership buckets, your tasks proposed for `Dashboard/tasks.md`. |
| **Follow-ups** | `/follow-ups [days \| folder]` | Friday or before a 1:1: checks your action items from recent meetings against `Dashboard/tasks.md`. Read-only. |

### Day loop (1)

| Skill | Command | When to use |
|-------|---------|-------------|
| **Plan Today** | `/today [morning \| evening]` | Morning: close yesterday, capacity check, max 3 focus items. Evening: optional close-out. |

### Week loop (3)

| Skill | Command | When to use |
|-------|---------|-------------|
| **Plan Week** | `/weekly-plan [light]` | Weekly P-Tasks planning with an overplanning challenge and triage of `Dashboard/tasks.md`. |
| **Health** | `/health [quick]` | Workspace audit: unlinked notes, orphaned action items, empty journals, priority drift. Read-only unless you say "fix 1,2". |
| **Red-team** | `/red-team [file \| pasted plan]` | Attack a plan before you commit: 3-7 kill-assumptions, each with a test you can run this week. |

### Craft (6)

| Skill | Command | When to use |
|-------|---------|-------------|
| **Make Decision** | `/decision [topic]` | Gather context, draft options with trade-offs, create a decision note. |
| **Draft Communication** | `/communicate [topic + audience + channel]` | Draft Slack, email or async update, tone matched to the audience. |
| **Create Epic** | `/create-epic [idea]` | Raw idea into a structured epic draft (`templates/epic-template.md`). |
| **User Journey** | `/user-journey [flow]` | Persona-grounded journey map from `research/personas/`. |
| **Competitive Research** | `/competitive-research [topic]` | Sourced competitive matrix. Every observation cites a source. |
| **Opportunity-Solution Tree** | `/opportunity-solution-tree [outcome]` | Teresa Torres discovery framework. Ported from [phuryn/pm-skills](https://github.com/phuryn/pm-skills) under MIT. |

### Onboarding and feedback (3)

| Skill | Command | When to use |
|-------|---------|-------------|
| **Personalize** | `/personalize [quick \| deep]` | Quick (3 min) fills identity and the guardrail blocklist; deep adds integrations, initiatives and people. |
| **Guide** | `/guide [module \| next \| reset]` | Interactive learning path through the loops, on the ShiftSwap sample data. |
| **Report** | `/report [short description]` | File feedback as a GitHub issue on the template repo. |

---

## How AI should work with this workspace

### Do
- Look for patterns across days, not single entries.
- Be specific - reference concrete notes.
- Follow the naming conventions; link new notes in today's journal under `## Notes`.
- Write work notes in `Loose Notes/Work/`.

### Don't
- Don't give generic productivity advice.
- Don't create files outside the folder structure.
- Don't assume empty daily note fields mean a bad day.
- Don't write to external repositories or chats from this workspace without the user's go-ahead.
- Don't use em-dashes.

---

## Important patterns

### Overplanning
Most PMs plan too much. When `/weekly-plan` sees more than 5 P-tasks, under 60% completion last week, low energy or a week over 50% in meetings, it challenges: "Which 3-5 are truly critical?"

### Ownership
An action item belongs to someone, someone else, or nobody. Unowned items are the ones that vanish, so `/meeting` makes them visible as open questions instead of guessing.

### Capacity from now
Plans count the hours left from the current time, not from 9 AM. Low energy or mood under 6 means at most 2 focus items.
