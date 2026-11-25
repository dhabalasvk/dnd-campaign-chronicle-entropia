#!/usr/bin/env python3
"""One-off link/name fixes found by the first `validate.py` run. Run from anywhere, then delete this file.

    python scripts/fix_known_issues.py --dry-run   # show what would change
    python scripts/fix_known_issues.py             # apply

Edits are byte-exact replacements (CRLF/LF and encoding are preserved). Source sessions are never touched.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DRY = "--dry-run" in sys.argv
OLD = "Najzapascovanejsia_chodba_v_tej_sfere_existencie"
NEW = "Najzapascovanejsia_chodba_v_tejto_sfere_existencie"

EDITS = [
    # one `../` too many (link left the repository)
    ("03-characters/important/npc-029-illina-draslen.md", "../../../01-source-sessions/", "../../01-source-sessions/"),
    # links used the corrected-copy filename; the source file is named "..._v_tejto_sfere_..."
    ("03-characters/important/npc-033-sorikin.md", OLD, NEW),
    ("04-world/locations.md", OLD, NEW),
    # conventions.md was replaced by format-world.md
    ("04-world/items.md", "../00-project/conventions.md#záznamy-predmetov", "../00-project/format-world.md#items-itemsmd"),
]

for relpath, old, new in EDITS:
    p = ROOT / relpath
    if not p.exists():
        print("SKIP   %s (file not found)" % relpath)
        continue
    raw = p.read_bytes()
    text = raw.decode("utf-8")
    n = text.count(old)
    if n == 0:
        print("SKIP   %s (pattern not found - already fixed?)" % relpath)
        continue
    print("%s %s: %d replacement(s)" % ("WOULD " if DRY else "FIXED ", relpath, n))
    if not DRY:
        p.write_bytes(text.replace(old, new).encode("utf-8"))

# the corrected copy must have the same filename as the source (it was missing "-to-")
a = ROOT / "02-corrected-sessions" / ("023-04.08.2021-%s.md" % OLD)
b = ROOT / "02-corrected-sessions" / ("023-04.08.2021-%s.md" % NEW)
src = ROOT / "01-source-sessions" / ("023-04.08.2021-%s.md" % NEW)
if a.exists() and not b.exists() and src.exists():
    print("%s rename corrected copy -> %s" % ("WOULD " if DRY else "DONE  ", b.name))
    if not DRY:
        a.rename(b)
else:
    print("SKIP   rename of corrected copy (nothing to do or unexpected state: old=%s new=%s source=%s)"
          % (a.exists(), b.exists(), src.exists()))
print("\nNext: python scripts/validate.py")
