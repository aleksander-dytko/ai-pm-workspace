#!/usr/bin/env python3
"""Guardrail: stop private workspace content from reaching a shared place.

A "shared place" is any folder other people can read: the `shared/` folder in
this workspace, a team repo, a synced drive folder. You list them in
`.guardrail/shared-paths.txt` (one path per line, `~` allowed).

Content is private when it either:
  - contains a term from `.guardrail/blocklist.txt` (your company, customer,
    product and colleague names - one per line, never committed), or
  - is marked `visibility: private` in its frontmatter.

Three ways to run it (standard library only, Python 3.8+):

  python3 scripts/guardrail.py hook
      Agent hook. Reads the tool call as JSON on stdin and exits 2 to block it.
      Claude Code and Grok load it from .claude/settings.json.

  python3 scripts/guardrail.py hook-agy
      The same check in Antigravity's hook format (.agents/hooks.json).

  python3 scripts/guardrail.py check [PATH ...]
      Scan files or folders (default: every shared path). Exit 1 on a hit.
      Works with any AI tool, or none.

  python3 scripts/guardrail.py install-git-hook REPO
      Add a pre-commit hook to a shared git repo, so a commit with private
      content fails no matter which tool (or person) wrote it.
"""
import json
import os
import re
import shlex
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONF = ROOT / ".guardrail"
BLOCKLIST = Path(os.environ.get("GUARDRAIL_BLOCKLIST", CONF / "blocklist.txt"))
SHARED_LIST = CONF / "shared-paths.txt"
PRIVATE_MARK = re.compile(r"^visibility:\s*private\s*$", re.MULTILINE | re.IGNORECASE)
TEXT_SUFFIXES = {".md", ".txt", ".csv", ".json", ".yaml", ".yml", ".html", ".tsv", ""}


def read_lines(path):
    if not path.is_file():
        return []
    out = []
    for line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
        line = line.split("#", 1)[0].strip()
        if line:
            out.append(line)
    return out


def blocklist():
    return read_lines(BLOCKLIST)


def shared_paths():
    paths = read_lines(SHARED_LIST) or ["shared/"]
    out = []
    for p in paths:
        p = Path(os.path.expanduser(p))
        out.append((p if p.is_absolute() else ROOT / p).resolve())
    return out


def is_shared(target):
    try:
        target = Path(os.path.expanduser(str(target)))
        target = (target if target.is_absolute() else Path.cwd() / target).resolve()
    except (OSError, RuntimeError):
        return False
    return any(target == s or s in target.parents for s in shared_paths())


def findings(text):
    """Return a list of reasons this text is private (empty list = clean)."""
    reasons = []
    if PRIVATE_MARK.search(text[:2000]):
        reasons.append("it is marked 'visibility: private'")
    low = text.lower()
    for term in blocklist():
        if term.lower() in low:
            reasons.append(f"it contains a blocked term ('{term[:2]}...')")
    return reasons


def private_sources_in(command):
    """Files under this workspace that a shell command reads and that are private."""
    hits = []
    for token in re.findall(r"[\"']([^\"']+)[\"']|(\S+)", command):
        token = token[0] or token[1]
        path = Path(os.path.expanduser(token))
        path = path if path.is_absolute() else Path.cwd() / path
        try:
            if path.is_file() and ROOT in path.resolve().parents and not is_shared(path):
                if findings(path.read_text(encoding="utf-8", errors="ignore")):
                    hits.append(token)
        except OSError:
            continue
    return hits


def block(message):
    print(f"GUARDRAIL BLOCKED: {message}\n"
          "Write a clean version without private names, or ask the user to edit "
          ".guardrail/ if this place is not actually shared.", file=sys.stderr)
    sys.exit(2)


PATH_KEYS = ("file_path", "path", "notebook_path", "target_file", "targetfile", "file", "filepath",
             "absolutepath", "target")
COMMAND_KEYS = ("command", "commandline", "cmd")


def split_args(data):
    """Pull target paths, written text and shell commands out of any tool's arguments."""
    targets, texts, commands = [], [], []

    def walk(value, key=""):
        k = key.lower().replace("-", "_")
        if isinstance(value, dict):
            for kk, vv in value.items():
                walk(vv, kk)
        elif isinstance(value, list):
            for vv in value:
                walk(vv, key)
        elif isinstance(value, str):
            if k in PATH_KEYS or k.replace("_", "") in PATH_KEYS:
                targets.append(value)
            elif k in COMMAND_KEYS or k.replace("_", "") in COMMAND_KEYS:
                commands.append(value)
            elif not k.startswith("old"):
                texts.append(value)

    walk(data)
    return targets, "\n".join(texts), commands



def write_targets(command):
    """Paths a shell command writes to: redirect targets, tee args, cp/mv/rsync destinations."""
    targets = []
    for part in re.split(r"&&|\|\||;|\n", command):
        part = re.sub(r"\d*>&\d+", " ", part)  # 2>&1 and similar
        for m in re.finditer(r"\d*>>?\s*(\S+)", part):
            targets.append(m.group(1))
        for seg in part.split("|"):
            try:
                words = shlex.split(seg)
            except ValueError:
                words = seg.split()
            if not words:
                continue
            words = [w for w in words if not re.match(r"\d*>", w)]
            cmd = os.path.basename(words[0]) if words else ""
            args = [w for w in words[1:] if not w.startswith("-")]
            if cmd == "tee":
                targets.extend(args)
            elif cmd in ("cp", "mv", "rsync") and args:
                targets.append(args[-1])
    return [t.strip("'\"") for t in targets if t.strip("'\"") not in ("/dev/null", "/dev/stderr", "/dev/stdout")]


def decide(tool, data):
    """Return a block message, or None to allow."""
    targets, text, commands = split_args(data)
    for target in targets:
        if is_shared(target):
            reasons = findings(text)
            if reasons:
                return f"{tool} to shared path {target} - " + "; ".join(reasons)
    for command in commands:
        # Only commands that write INTO a shared path can leak. Read-only commands
        # (cat, ls, grep), redirects to /dev/null and writes elsewhere are never blocked.
        if not any(is_shared(t) for t in write_targets(command)):
            continue
        sources = private_sources_in(command)
        if sources:
            return f"shell command copies private file(s) {', '.join(sources)} into a shared path"
        reasons = findings(command)
        if reasons:
            return "shell command writes private text into a shared path - " + "; ".join(reasons)
    return None


def run_hook(fmt="claude"):
    """Claude Code and Grok: exit 2 + stderr blocks. Antigravity: JSON decision on stdout."""
    try:
        event = json.load(sys.stdin)
    except (json.JSONDecodeError, ValueError):
        if fmt == "agy":
            print(json.dumps({"decision": "allow"}))
        sys.exit(0)
    if fmt == "agy":
        call = event.get("toolCall", {}) or {}
        tool, data = call.get("name", ""), call.get("args", {}) or {}
    else:
        tool, data = event.get("tool_name", ""), event.get("tool_input", {}) or {}
    os.chdir(os.environ.get("CLAUDE_PROJECT_DIR") or event.get("cwd") or ROOT)
    message = decide(tool, data)
    if fmt == "agy":
        # Antigravity treats a reply without a decision as deny. "allow" here does not
        # override its own permission prompts (tested 2026-12-10).
        out = {"decision": "deny", "reason": "GUARDRAIL BLOCKED: " + message} if message else {"decision": "allow"}
        print(json.dumps(out))
        sys.exit(0)
    if message:
        block(message)
    sys.exit(0)


def iter_files(paths):
    for p in paths:
        p = Path(p)
        if p.is_file():
            yield p
        elif p.is_dir():
            for f in p.rglob("*"):
                if f.is_file() and ".git" not in f.parts and f.suffix.lower() in TEXT_SUFFIXES:
                    yield f


def run_check(args):
    targets = args or [str(p) for p in shared_paths()]
    if not blocklist():
        print(f"guardrail: no blocklist at {BLOCKLIST} - only 'visibility: private' is checked.",
              file=sys.stderr)
    bad = 0
    for f in iter_files(targets):
        reasons = findings(f.read_text(encoding="utf-8", errors="ignore"))
        if reasons:
            bad += 1
            print(f"PRIVATE: {f} - " + "; ".join(reasons))
    if bad:
        print(f"guardrail: {bad} file(s) would leak. Fix them before sharing.")
        return 1
    print("guardrail: clean")
    return 0


def run_staged():
    """Used by the git pre-commit hook inside a shared repo."""
    names = subprocess.run(["git", "diff", "--cached", "--name-only", "--diff-filter=ACM"],
                           capture_output=True, text=True).stdout.split()
    bad = 0
    for name in names:
        blob = subprocess.run(["git", "show", f":{name}"], capture_output=True).stdout
        reasons = findings(blob.decode("utf-8", errors="ignore"))
        if reasons:
            bad += 1
            print(f"PRIVATE: {name} - " + "; ".join(reasons))
    if bad:
        print("guardrail: commit blocked. Remove the private content, then commit again.")
        return 1
    return 0


def install_git_hook(repo):
    repo = Path(os.path.expanduser(repo)).resolve()
    hooks = repo / ".git" / "hooks"
    if not hooks.is_dir():
        print(f"guardrail: {repo} is not a git repo")
        return 1
    hook = hooks / "pre-commit"
    if hook.exists() and "guardrail.py" not in hook.read_text(errors="ignore"):
        print(f"guardrail: {hook} already exists - add this line to it yourself:\n"
              f"  python3 '{Path(__file__).resolve()}' staged || exit 1")
        return 1
    hook.write_text("#!/bin/sh\n# Added by the AI PM workspace guardrail\n"
                    f"python3 '{Path(__file__).resolve()}' staged || exit 1\n")
    hook.chmod(0o755)
    print(f"guardrail: pre-commit hook installed in {repo}")
    return 0


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "check"
    if mode == "hook":
        run_hook()
    elif mode == "hook-agy":
        run_hook("agy")
    elif mode == "check":
        sys.exit(run_check(sys.argv[2:]))
    elif mode == "staged":
        sys.exit(run_staged())
    elif mode == "install-git-hook" and len(sys.argv) > 2:
        sys.exit(install_git_hook(sys.argv[2]))
    else:
        print(__doc__)
        sys.exit(1)
