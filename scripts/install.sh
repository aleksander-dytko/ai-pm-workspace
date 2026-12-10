#!/usr/bin/env bash
# Install the AI PM workspace kit into a folder you already have (a notes vault, a repo).
# It never overwrites your files: anything that already exists is skipped and listed.
#
#   git clone https://github.com/aleksander-dytko/ai-pm-workspace /tmp/ai-pm-workspace
#   /tmp/ai-pm-workspace/scripts/install.sh ~/path/to/your/folder
#
# Flags: --dry-run (show what would happen), --with-samples (copy the ShiftSwap practice data)
set -euo pipefail
KIT="$(cd "$(dirname "$0")/.." && pwd)"
DRY=0; SAMPLES=0; TARGET=""
for a in "$@"; do
  case "$a" in
    --dry-run) DRY=1 ;;
    --with-samples) SAMPLES=1 ;;
    -h|--help) sed -n 2,9p "$0"; exit 0 ;;
    *) TARGET="$a" ;;
  esac
done
[[ -z "$TARGET" ]] && { echo "Usage: $0 <folder> [--dry-run] [--with-samples]"; exit 1; }
mkdir -p "$TARGET"; TARGET="$(cd "$TARGET" && pwd)"
[[ "$TARGET" == "$KIT" ]] && { echo "Target is the kit itself. Pick your own folder."; exit 1; }

ADDED=(); SKIPPED=()
do_cp() {  # do_cp <relative path in kit> [relative path in target]
  local src="$KIT/$1" dst="$TARGET/${2:-$1}"
  if [[ -e "$dst" || -L "$dst" ]]; then SKIPPED+=("${2:-$1}"); return; fi
  ADDED+=("${2:-$1}")
  [[ $DRY -eq 1 ]] && return
  mkdir -p "$(dirname "$dst")"; cp -R "$src" "$dst"
}

# Instructions, skills, hooks, scripts
do_cp AGENTS.md
for skill in "$KIT"/.agents/skills/*/; do do_cp ".agents/skills/$(basename "$skill")"; done
do_cp .agents/memory/README.md
do_cp .agents/hooks.json
do_cp .claude/settings.json
for f in guardrail.py health.py install.sh; do do_cp "scripts/$f"; done
do_cp .guardrail/blocklist.example.txt
do_cp .guardrail/shared-paths.txt
do_cp shared/README.md

# Claude Code reads skills from .claude/skills: link it to .agents/skills (copy if links fail)
if [[ ! -e "$TARGET/.claude/skills" ]]; then
  ADDED+=(".claude/skills -> .agents/skills")
  if [[ $DRY -eq 0 ]]; then
    mkdir -p "$TARGET/.claude"
    ln -s ../.agents/skills "$TARGET/.claude/skills" 2>/dev/null || cp -R "$TARGET/.agents/skills" "$TARGET/.claude/skills"
  fi
else
  SKIPPED+=(".claude/skills (exists - copy new skills from .agents/skills yourself)")
fi

# Structure and templates
for f in Dashboard/tasks.md "Dashboard/Weekly P-Tasks.md" Dashboard/people-profiles.md; do do_cp "$f"; done
for f in "$KIT"/templates/*.md; do do_cp "templates/$(basename "$f")"; done
for f in "$KIT"/docs/*.md; do do_cp "docs/$(basename "$f")"; done
for f in "$KIT"/research/personas/*.md; do do_cp "research/personas/$(basename "$f")"; done
[[ $SAMPLES -eq 1 ]] && do_cp samples
if [[ $DRY -eq 0 ]]; then
  for d in Meetings journals "Loose Notes/Work" Initiatives epics research/personas research/journeys; do mkdir -p "$TARGET/$d"; done
  if ! grep -qs "^.guardrail/blocklist.txt$" "$TARGET/.gitignore"; then
    printf "\n# Guardrail: your private terms never leave this machine\n.guardrail/blocklist.txt\n" >> "$TARGET/.gitignore"
    ADDED+=(".gitignore: .guardrail/blocklist.txt")
  fi
fi

[[ $DRY -eq 1 ]] && echo "Dry run - nothing written."
echo "Added (${#ADDED[@]}):"; printf '  %s\n' "${ADDED[@]}"
if [[ ${#SKIPPED[@]} -gt 0 ]]; then
  echo "Skipped because they already exist (${#SKIPPED[@]}):"; printf '  %s\n' "${SKIPPED[@]}"
  printf '%s\n' "${SKIPPED[@]}" | grep -q "^AGENTS.md$" && \
    echo "  -> You already have AGENTS.md. Copy the sections you want from $KIT/AGENTS.md."
  printf '%s\n' "${SKIPPED[@]}" | grep -q "^.claude/settings.json$" && \
    echo "  -> You already have .claude/settings.json. Add the PreToolUse guardrail hook from $KIT/.claude/settings.json."
fi
command -v python3 >/dev/null || echo "Note: python3 not found. The guardrail and /health need it."
echo
echo "Next: open $TARGET in Claude Code, Grok or Antigravity and type /personalize."
