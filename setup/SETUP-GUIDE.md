# Setup Guide

The detailed version of the Quick Start in the [README](../README.md). If anything fails, this file is where to look.

## Prerequisites checklist

Before you start, make sure you have:

- [ ] One AI tool that can read and write files in a folder: **Claude Code** (Claude Pro, Max or Team plan), **Grok CLI** or **Antigravity**. The workspace works the same in all three.
- [ ] Python 3 for the guardrail and `/health` (preinstalled on macOS and most Linux; on Windows install it from [python.org](https://www.python.org/downloads/)).
- [ ] A GitHub account.
- [ ] (Optional) [Obsidian](https://obsidian.md/) if you want the vault to render as a proper knowledge base.

You do **not** need to know Git or have any terminal experience to get started - The "no terminal" option in Step 3 is fully UI-based once your AI tool is installed.

## Step 1: Install your AI tool

Pick one. You can switch later; the workspace doesn't change.

- **Grok CLI**: follow xAI's [getting started guide](https://docs.x.ai/build/overview). Start it with `grok` in the workspace folder and accept **trust this folder** (otherwise project skills and hooks stay off).
- **Antigravity**: follow Google's [install guide](https://antigravity.google/docs/cli/install). Start it with `agy` in the folder, or open the folder in the Antigravity app.
- **Claude Code**: three install paths below.

### Option A: VS Code extension (easiest for first-time users)

1. Open VS Code (install it first if needed: [code.visualstudio.com](https://code.visualstudio.com/)).
2. Open the Extensions view (`Cmd+Shift+X` / `Ctrl+Shift+X`).
3. Search for **"Claude Code"** by Anthropic. Install it.
4. The extension installs the CLI behind the scenes.
5. Open a folder in VS Code and look for the Claude Code panel in the sidebar.

Pros: no terminal, diff view for edits, click-to-open file references.

### Option B: Native install (for power users)

**macOS / Linux**:

```bash
npm install -g @anthropic-ai/claude-code
```

Then authenticate:

```bash
claude login
```

Follow the browser flow to log into your Anthropic account.

**Windows**:

- Install [Node.js](https://nodejs.org/) (includes npm).
- Open PowerShell or Command Prompt and run the same `npm install -g ...` command as above.

Verify:

```bash
claude --version
```

If you see a version number, you're good.

### Option C: Claude Desktop (GUI-first)

1. Download [Claude Desktop](https://claude.ai/download) for macOS or Windows.
2. Sign in with your Claude account.
3. Claude Desktop includes Claude Code under the hood; open any folder and the same commands work.

Best for users who prefer a chat-first interface over a code editor.

## Step 2: Install GitHub tooling

You need **one** of the following:

### Option A: GitHub Desktop (no terminal)

1. Download [GitHub Desktop](https://desktop.github.com/).
2. Open it and sign in with your GitHub account.
3. Done - use this for the "no terminal" option in Step 3.

Ref for non-developers: Hannah Stulberg's [Tool School: GitHub 101](https://hannahstulberg.substack.com/p/tool-school-github-101) is an excellent primer if you've never used GitHub before. Covers how repos work, why branches exist, and the typical get-stuck moments.

### Option B: GitHub CLI (`gh`)

**macOS**:

```bash
brew install gh
gh auth login
```

**Windows**:

```powershell
winget install GitHub.cli
gh auth login
```

**Linux**: see [cli.github.com](https://cli.github.com/).

Verify:

```bash
gh auth status
```

You should see "Logged in to github.com as [your username]".

## Step 3: Clone the template

See [Get started in 10 minutes](../README.md#get-started-in-10-minutes) in the README: a new workspace from the template (with or without a terminal), or `scripts/install.sh` into a folder you already have.

## Step 4: Run `/personalize`

1. Open your cloned repo folder in your AI tool (Claude Code, Grok CLI or Antigravity).
2. Type: `/personalize`
3. Follow the prompts. Three minutes.

The skill updates `AGENTS.md` with your identity and writes your guardrail blocklist. You're now ready to use the other skills.

## Step 5: Run `/guide`

Type `/guide`. Eight short modules walk you through the loops on ShiftSwap, the practice company in `samples/shiftswap/`.

Prefer real work right away? Paste a transcript or a few lines of notes from your last meeting after `/meeting`. It writes the note, sorts the action items by owner and asks before adding anything to `Dashboard/tasks.md`.

## Configure MCP servers (optional)

MCP (Model Context Protocol) servers let your AI tool connect to external tools. The template works without any MCPs; these are enhancements.

### GitHub MCP (recommended for epic work)

```bash
claude mcp add github --transport streamable-http --url https://api.githubcopilot.com/mcp
```

Requires a GitHub Copilot subscription for the official MCP endpoint. Alternative: let your AI tool run `gh` CLI commands.

### Other MCPs

The commands in this section are for Claude Code. Grok CLI and Antigravity add MCP servers in their own settings; see their docs ([Grok](https://docs.x.ai/build/overview), [Antigravity](https://antigravity.google/docs/cli/install)). Any MCP-compatible tool can be added:

```bash
claude mcp add [name] --transport streamable-http --url [url]
```

Browse available MCPs at [mcp.so](https://mcp.so) or the [official MCP servers directory](https://github.com/modelcontextprotocol/servers).

Common additions: Notion, Linear, Jira, Confluence, company-specific docs APIs.

Run `/personalize deep` to detect connected MCPs and wire them into `AGENTS.md`.

## Troubleshooting

### "My AI tool can't find my files"

Make sure you start your AI tool from the workspace root directory, not from a parent folder. Check that file paths in `AGENTS.md` match your actual folder structure.

### "`gh auth status` says I'm not logged in"

Run `gh auth login` and follow the browser flow. If you've just installed `gh`, you may need to restart your terminal.

### "GitHub Desktop can't clone my repo"

Check that you've accepted the invite to your own repo (GitHub sometimes pops this). Sign out and back in to GitHub Desktop. If still stuck, use the terminal option in the README instead.

### "MCP server not responding"

Check `claude mcp list` to verify the server is configured. For any OAuth-based MCP, the token can expire - remove and re-add:

```bash
claude mcp remove [name]
claude mcp add [name] --transport streamable-http --url [url]
```

### "Skills not showing up when I type `/`"

Skills live in `.agents/skills/[name]/SKILL.md` (Claude Code reads them through the `.claude/skills` link). The `SKILL.md` file needs valid frontmatter with `name` and `description`. Restart your AI tool after adding or editing skills. In Grok, skills only load in a trusted folder. On Windows, if `.claude/skills` is a plain text file, replace it with a copy of `.agents/skills`.

### "I got stuck at step X"

Open an issue on this repo, or run `/report` from within your workspace - the skill opens a GitHub issue with the context pre-filled.

## Architecture Overview

```
+-------------------+    +---------------------+    +-------------------+
|                   |    |                     |    |                   |
|   YOUR VAULT      |<-->|    CLAUDE CODE      |<-->|   MCP BRIDGES     |
|   (persistent     |    |    (executor)       |    |   (optional)      |
|    memory)        |    |                     |    |                   |
+-------------------+    +---------------------+    +-------------------+
        ^                         |
        |       writes back       |
        +-------------------------+
```

- **Vault** = your persistent knowledge base (Markdown files).
- **Your AI tool** (Claude Code, Grok CLI or Antigravity) = the executor that reads your workspace and acts on it.
- **MCP** = optional bridges to external tools (GitHub, etc.).

See [AGENTS.md](../AGENTS.md) for the full operating manual your AI tool reads at each session.
