#!/usr/bin/env python3
"""Deterministic workspace checks for the /health skill. Read-only. Python 3.8+, stdlib only.

  python3 scripts/health.py [--days N]

Prints one line per finding: SEVERITY<TAB>CHECK<TAB>detail
"""
import argparse
import datetime as dt
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NOTE_DIRS = ["Meetings", "Loose Notes/Work", "Initiatives", "epics", "research"]
DATE_IN_NAME = re.compile(r"^(\d{4}-\d{2}-\d{2})")
JOURNAL_NAME = re.compile(r"^(\d{2})-(\d{2})-(\d{4})\.md$")


def journals():
    out = {}
    base = ROOT / "journals"
    if base.is_dir():
        for f in base.rglob("*.md"):
            m = JOURNAL_NAME.match(f.name)
            if m:
                out[dt.date(int(m[3]), int(m[2]), int(m[1]))] = f
    return out


def file_date(f):
    m = DATE_IN_NAME.match(f.name)
    if m:
        try:
            return dt.date.fromisoformat(m[1])
        except ValueError:
            pass
    return dt.date.fromtimestamp(f.stat().st_mtime)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=14)
    days = ap.parse_args().days
    today = dt.date.today()
    since = today - dt.timedelta(days=days)
    js = journals()
    journal_text = "\n".join(p.read_text(encoding="utf-8", errors="ignore") for p in js.values())
    findings = []

    # 1. Unlinked notes: recent notes no journal links to.
    for d in NOTE_DIRS:
        for f in (ROOT / d).rglob("*.md") if (ROOT / d).is_dir() else []:
            # Only dated notes (YYYY-MM-DD - Title.md) count; templates and personas don't.
            if f.name.startswith(".") or not DATE_IN_NAME.match(f.name) or file_date(f) < since:
                continue
            if f"[[{f.stem}" not in journal_text:
                findings.append(("HIGH", "unlinked-note", str(f.relative_to(ROOT))))

    # 2. Incomplete journals: weekdays in the window with no journal or an empty focus list.
    first = min(js) if js else today
    if not js:
        findings.append(("INFO", "no-journals", "no daily notes yet - run /today to start one"))
    for i in range(1, days + 1):
        day = today - dt.timedelta(days=i)
        if day.weekday() >= 5 or day < first:
            continue
        f = js.get(day)
        if not f:
            findings.append(("MEDIUM", "missing-journal", day.isoformat()))
            continue
        text = f.read_text(encoding="utf-8", errors="ignore")
        focus = re.search(r"max 3\):\*\*\s*\n(.*?)\n\s*\n", text, re.S)
        if focus and not re.search(r"^\s*\d\.\s*\S", focus.group(1), re.M):
            findings.append(("MEDIUM", "empty-focus", str(f.relative_to(ROOT))))

    # 3. Open action items in recent meeting notes (the skill fuzzy-matches them against tasks).
    meetings = ROOT / "Meetings"
    for f in meetings.glob("*.md") if meetings.is_dir() else []:
        if file_date(f) < since:
            continue
        text = f.read_text(encoding="utf-8", errors="ignore")
        sec = re.search(r"## Action Items\s*\n(.*?)(\n## |\Z)", text, re.S)
        for line in (sec.group(1).splitlines() if sec else []):
            m = re.match(r"\s*- \[ \] (.+)", line)
            if m and "[Action]" not in m[1]:
                findings.append(("CANDIDATE", "open-action-item", f"{f.relative_to(ROOT)} :: {m[1].strip()}"))

    # 4. Stale initiatives: not touched for 30 days.
    inits = ROOT / "Initiatives"
    for f in inits.glob("*.md") if inits.is_dir() else []:
        age = (today - dt.date.fromtimestamp(f.stat().st_mtime)).days
        if age > 30:
            findings.append(("LOW", "stale-initiative", f"{f.relative_to(ROOT)} ({age} days)"))

    for sev, check, detail in findings:
        print(f"{sev}\t{check}\t{detail}")
    if not findings:
        print("OK\tall\tno findings")


if __name__ == "__main__":
    main()
