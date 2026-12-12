# AI PM Workspace

A workspace that runs your product management week on 3 loops: the meeting loop, the day loop and the week loop. Your notes are the memory, your AI tool does the legwork, and a guardrail keeps private names out of anything you share.

It works in **Claude Code, Grok CLI and Antigravity**. Every tool reads the same `AGENTS.md` and the same skills.

> **v3 is live** (see [CHANGELOG.md](CHANGELOG.md)): the 3 loops, a guardrail for all three tools, `AGENTS.md` instead of `CLAUDE.md`, an installer for folders you already have, and a new practice company. Upgrading from v2? See [Migrating from v2](#migrating-from-v2).

## The 3 loops

| Loop | Skills | What it saves you |
|---|---|---|
| **Meeting loop** | `/prep-meeting` -> `/meeting` -> `/follow-ups` | Walking in without a goal, action items nobody owned, promises you forgot by Friday. |
| **Day loop** | `/today` | Ten "priorities" a day. It closes yesterday, counts the hours left from now and picks at most 3. |
| **Week loop** | `/health`, `/weekly-plan`, `/red-team` | Unlinked notes, overplanned weeks, and plans that die on an assumption nobody tested. |

One skill saves minutes. The loops save the week: the prep brief reads the last meeting note, the meeting note decides what `/follow-ups` checks, and Friday's checks feed Monday's plan.

**The guardrail** sits under all three. Put anything meant for other people in `shared/`. If it contains a name from your private blocklist, the write is blocked before it happens.

## Get started in 10 minutes

https://github.com/user-attachments/assets/9d7ceda5-142b-441b-bea7-9022fd2cfd05

### 1. Get the workspace (pick one)

**New workspace** (recommended):
- **No terminal**: click **Use this template** at the top of this page, create a private repo, and clone it with [GitHub Desktop](https://desktop.github.com/).
- **Terminal**:
  ```bash
  gh repo create my-pm-workspace --private --template aleksander-dytko/ai-pm-workspace
  gh repo clone my-pm-workspace && cd my-pm-workspace
  ```

**Add it to a folder you already have** (an Obsidian vault, a notes repo):
```bash
git clone https://github.com/aleksander-dytko/ai-pm-workspace /tmp/ai-pm-workspace
/tmp/ai-pm-workspace/scripts/install.sh ~/path/to/your/folder --with-samples
```
The installer never overwrites your files. It lists what it added and what it skipped. Try `--dry-run` first.

### 2. Open it in your AI tool

| Tool | Start it | Note |
|---|---|---|
| Claude Code | `claude` in the folder, or open the folder in the desktop app | Accept the **trust this folder** prompt the first time, or the guardrail hook and permissions stay off. Skills load from `.claude/skills` (a link to `.agents/skills`). |
| Grok CLI | `grok` in the folder | Accept **trust this folder**, or skills and the guardrail hook stay off. |
| Antigravity | open the folder, or `agy` in it | Skills load from `.agents/skills`, the hook from `.agents/hooks.json`. It asks before the first file write; approve it (or allow writes in its settings) so skills can save notes. |

If a slash command doesn't appear, say it in words: "run the meeting skill".

### 3. Run `/personalize` (3 minutes)

Three quick choices (role, who you write to, language) and one line about you: name, company, focus. It fills `AGENTS.md` and writes your guardrail blocklist (`.guardrail/blocklist.txt`, never committed).

### 4. Run `/guide` (8 short modules)

A hands-on tour of the loops on **ShiftSwap**, a made-up startup in `samples/shiftswap/`. You process its kickoff meeting, find what slipped from earlier meetings, prep the next one, plan a day, watch the guardrail block a leak and red-team the plan. Each module builds on the files the last one made.

Requirements: one of the three tools with a paid plan that includes it, Git, and Python 3 for the guardrail and `/health` (preinstalled on macOS and most Linux).

## What's inside

```
AGENTS.md              Instructions every tool reads: who you are, conventions, rules
.agents/skills/        16 skills (Claude Code sees them through .claude/skills)
.claude/settings.json  Guardrail hook for Claude Code and Grok
.agents/hooks.json     Guardrail hook for Antigravity
.guardrail/            Your blocklist (gitignored) and the list of shared places
scripts/               guardrail.py, health.py, install.sh
Dashboard/             tasks.md, Weekly P-Tasks.md, people-profiles.md
Meetings/ journals/ Loose Notes/ Initiatives/ epics/ research/
shared/                Anything meant to leave the workspace
samples/shiftswap/     Practice company: transcript, earlier meetings, profiles, a plan
templates/             Daily note, meeting note, epic, initiative, loose note
```

Everything is plain Markdown. Open the folder in [Obsidian](https://obsidian.md/) if you want links and a graph view.

## The skills

### Meeting loop

| Skill | What it does |
|---|---|
| `/prep-meeting [title \| next]` | Asks what you want out of the meeting, then builds a 30-line brief around it: how to land it with each person, what's open from last time, 2-3 questions to ask. Read-only. |
| `/meeting [file \| paste]` | Transcript first, AI summary second. Writes the note and sorts every action item into yours, someone else's or unowned, each with a timestamped quote. Only yours become tasks, after you confirm. |
| `/follow-ups [days]` | Checks your action items from recent meetings against `Dashboard/tasks.md`: done, in progress or missing. Read-only. |

### Day loop

| Skill | What it does |
|---|---|
| `/today [morning \| evening]` | Morning closes yesterday from evidence, counts the focus hours left from now and picks at most 3 focus items (2 on a low-energy day). Evening close-out is optional. |

### Week loop

| Skill | What it does |
|---|---|
| `/health [quick]` | Friday check: unlinked notes, action items that never became tasks, empty journals, priority drift. Reply `fix 1,2` to apply fixes. |
| `/weekly-plan [light]` | Reviews last week, runs the follow-up check, triages `Dashboard/tasks.md`, plans 3-5 priorities and challenges you when you plan too much. `light` for short weeks. |
| `/red-team [file]` | Finds the 3-7 assumptions a plan can't survive without. Each gets the observable way it fails and a test you can run this week. |

### Craft

| Skill | What it does |
|---|---|
| `/decision [topic]` | Options with trade-offs, a decision note, follow-up tasks. |
| `/communicate [topic + audience + channel]` | A Slack, email or async draft with the tone matched to the audience. |
| `/create-epic [idea]` | A raw idea into a structured epic draft. |
| `/user-journey [flow]` | A persona-grounded journey map. |
| `/competitive-research [topic]` | A competitive matrix where every observation cites a source. |
| `/opportunity-solution-tree [outcome]` | Teresa Torres' discovery framework, ported from [phuryn/pm-skills](https://github.com/phuryn/pm-skills) under MIT. |

### Onboarding and feedback

| Skill | What it does |
|---|---|
| `/personalize [quick \| deep]` | Quick fills your identity and blocklist; deep adds integrations, initiatives and people profiles. |
| `/guide [module \| next \| reset]` | The 8-module tour on ShiftSwap. |
| `/report [description]` | Files a bug or idea as an issue on this repo. |

## The guardrail

Private content leaks in boring ways: an agent copies a meeting note into a team doc, or a "quick update" for Slack still has a customer's name in it. The guardrail checks at the moment of the write.

- **What's private**: any term in `.guardrail/blocklist.txt` (your company, products, customers, colleagues; one per line, gitignored) and any note with `visibility: private` in its frontmatter.
- **What's shared**: `shared/` plus any path you add to `.guardrail/shared-paths.txt`, such as a team repo or a synced drive folder.
- **Where it runs**:
  - Claude Code and Grok: the `PreToolUse` hook in `.claude/settings.json`.
  - Antigravity: `.agents/hooks.json`.
  - Any tool, or none: `python3 scripts/guardrail.py check`.
  - A shared git repo: `python3 scripts/guardrail.py install-git-hook ~/path/to/team-repo` adds a pre-commit check, so a leak fails at commit time whoever wrote it.

It is a seatbelt, not a vault: it only knows the terms you give it. Keep the blocklist current.

## Integrations (optional)

Skills look for tools by what they do, not by name. With a calendar connector, `/today` and `/prep-meeting` read your events; with a meeting recorder, `/meeting` lists recordings that have no note yet; with GitHub, `/decision` and `/create-epic` read issues. Without them, the skill asks you to paste and says so. Setup notes: [setup/SETUP-GUIDE.md](setup/SETUP-GUIDE.md).

Tasks stay in `Dashboard/tasks.md` by default. Optional Todoist sync: [docs/todoist-sync.md](docs/todoist-sync.md).

## Claude Code mods (optional, Claude Code only)

Three plugins that put your plan where you work: a closing-time band, follow-up chips and a weekly focus pane.

```
/plugin marketplace add aleksander-dytko/ai-pm-workspace
/plugin install end-of-work@ai-pm-workspace
/plugin install next-steps@ai-pm-workspace
/plugin install weekly-focus@ai-pm-workspace
/reload-plugins
```

Details: [mods/README.md](mods/README.md). Mods run with your permissions, so read the code before installing.

## Write your own skills

A skill is a folder in `.agents/skills/<name>/` with a `SKILL.md`: frontmatter (`name`, `description`) and the workflow. Write the description as a router: what it does, when to use it, and "Not for X (use /y)". Rule of thumb: when you've done the same thing three times, it's a skill. Module 8 of `/guide` walks you through it.

## Migrating from v2

1. `git mv CLAUDE.md AGENTS.md` (keep your filled-in identity), then copy the new sections from this repo's `AGENTS.md`: "The 3 loops", "How skills work in any tool", "Privacy rules".
2. Move your skills: `git mv .claude/skills .agents/skills && ln -s ../.agents/skills .claude/skills`. Same for `.claude/memory` to `.agents/memory`.
3. Run `scripts/install.sh` from a fresh clone of this repo into your workspace. It adds the new skills, scripts, hooks and `.guardrail/` and skips everything you already have.
4. If you kept your own `.claude/settings.json`, add the `PreToolUse` guardrail hook from this repo's copy.

The last v2 version stays browsable at [commit 410ca83](https://github.com/aleksander-dytko/ai-pm-workspace/tree/410ca83996a3c2cd3251caf9a36e276d2f165912).

On Windows, Git may check out `.claude/skills` as a plain file instead of a link. Delete it and copy `.agents/skills` to `.claude/skills`, or run `scripts/install.sh` from Git Bash, which copies when it can't link.

## Background reading

- [Your AI Has No Memory. Mine Does.](https://productpeak.substack.com/p/your-ai-has-no-memory-mine-does) - the architecture behind this template.
- [The Four Claude Code Building Blocks](https://productpeak.substack.com/p/the-four-claude-code-building-blocks) - instructions, MCP, skills, agents.
- [Claude Has 5 Memory Layers](https://productpeak.substack.com/p/claude-has-5-memory-layers-most-people) - how the tool remembers you.

## Contributing

PRs with skills, patterns or integrations others could use are welcome. Stuck somewhere? Open an issue or run `/report` from your workspace.

## License

MIT - see [LICENSE](LICENSE).
