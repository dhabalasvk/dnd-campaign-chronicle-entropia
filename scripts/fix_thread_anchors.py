#!/usr/bin/env python3
"""One-off: re-point links `...06-campaign/active-threads.md#<anchor>` to the new thread files.

The anchors of the old single file no longer exist after the split. The mapping is built from the files in
06-campaign/threads/ (title + number), so it needs no hard-coded names.

    python scripts/fix_thread_anchors.py --dry-run
    python scripts/fix_thread_anchors.py

Byte-exact edits (CRLF/LF and encoding preserved). Delete the script afterwards.
"""
import re
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
THREADS = ROOT / "06-campaign" / "threads"
DRY = "--dry-run" in sys.argv
LINK = re.compile(r"(\]\()([^()\s]*?06-campaign/)active-threads\.md#([^)\s]+)(\))")
SKIP_DIRS = {".git", ".idea", "node_modules", "venv", ".venv", "__pycache__"}


def gh_slug(title):
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", title)
    t = re.sub(r"[*`~]", "", t).strip().lower()
    t = re.sub(r"[^\w\- ]", "", t)
    return t.replace(" ", "-")


mapping = {}
for p in sorted(THREADS.glob("thread-*.md")):
    text = p.read_bytes().decode("utf-8")
    title = next((l[2:].strip() for l in text.splitlines() if l.startswith("# ")), None)
    m = re.match(r"thread-(\d+)-", p.name)
    if not title or not m:
        continue
    slug, num = gh_slug(title), int(m.group(1))
    mapping[slug] = p.name                    # old H3 anchor (e.g. "astris-...")
    mapping["%d-%s" % (num, slug)] = p.name   # old numbered H2 anchor (e.g. "9-vyprava-...")
if not mapping:
    sys.exit("No thread files found in 06-campaign/threads/ - run split_threads.py first.")

total = unresolved = 0
for p in sorted(ROOT.rglob("*.md")):
    rel = p.relative_to(ROOT)
    if any(part in SKIP_DIRS for part in rel.parts) or rel.parts[0] == "01-source-sessions":
        continue
    raw = p.read_bytes().decode("utf-8")
    n = 0

    def repl(m):
        global unresolved
        nonlocal_n[0] += 1
        anchor = urllib.parse.unquote(m.group(3)).lower()
        if anchor in mapping:
            return "%s%sthreads/%s%s" % (m.group(1), m.group(2), mapping[anchor], m.group(4))
        unresolved += 1
        print("UNRESOLVED %s: #%s" % (rel.as_posix(), anchor))
        nonlocal_n[0] -= 1
        return m.group(0)

    nonlocal_n = [0]
    out = LINK.sub(repl, raw)
    if nonlocal_n[0]:
        total += nonlocal_n[0]
        print("%s %s: %d link(s)" % ("WOULD FIX" if DRY else "FIXED    ", rel.as_posix(), nonlocal_n[0]))
        if not DRY:
            p.write_bytes(out.encode("utf-8"))
print("\n%s %d link(s); unresolved: %d" % ("Would fix" if DRY else "Fixed", total, unresolved))
print("Next: python scripts/validate.py")
