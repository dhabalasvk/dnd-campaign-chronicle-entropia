#!/usr/bin/env python3
"""Compare a source session with its corrected copy without reading both files.

Usage:
    python scripts/session_diff.py 026            # compact word-level diff + checks
    python scripts/session_diff.py 026 --summary  # only the checks and counts

Marks: [-removed-] {+added+}. Checks: dates, numbers, line structure, headings.
Stdlib only, Python 3.9+.
"""
from __future__ import annotations

import argparse
import difflib
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import ROOT, read  # noqa: E402

DATE_RE = re.compile(r"\d{1,2}\s*\.\s*\d{1,2}\s*\.\s*\d{2,4}")
NUM_RE = re.compile(r"\d+")
WORD_RE = re.compile(r"\s+|\w+|[^\w\s]", re.U)


def find(folder: str, num: str):
    d = ROOT / folder
    hits = sorted(d.glob("%s-*.md" % num)) if d.exists() else []
    return hits[0] if hits else None


def word_diff(a: str, b: str) -> str:
    ta, tb = WORD_RE.findall(a), WORD_RE.findall(b)
    out = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ta, tb, autojunk=False).get_opcodes():
        if op == "equal":
            out.append("".join(ta[i1:i2]))
        else:
            if i2 > i1:
                out.append("[-%s-]" % "".join(ta[i1:i2]).strip())
            if j2 > j1:
                out.append("{+%s+}" % "".join(tb[j1:j2]).strip())
    return "".join(out)


def counter_diff(a: Counter, b: Counter):
    return a - b, b - a


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("number", help="session number, e.g. 26 or 026")
    ap.add_argument("--summary", action="store_true", help="skip the line-by-line diff")
    a = ap.parse_args()
    num = "%03d" % int(a.number)
    s, c = find("01-source-sessions", num), find("02-corrected-sessions", num)
    if not s:
        print("No source session %s found in 01-source-sessions/." % num)
        return 2
    print("source   : %s" % s.relative_to(ROOT).as_posix())
    if not c:
        print("corrected: (none) - no corrected copy exists yet; this session is NOT processed.")
        return 0
    print("corrected: %s" % c.relative_to(ROOT).as_posix())
    if s.name != c.name:
        print("WARNING  filenames differ")
    st, ct = read(s), read(c)
    sl, cl = st.split("\n"), ct.split("\n")
    print("\nlines    : source %d, corrected %d" % (len(sl), len(cl)))
    print("words    : source %d, corrected %d" % (len(st.split()), len(ct.split())))

    problems = 0
    sd = Counter(re.sub(r"\s+", "", d) for d in DATE_RE.findall(st))
    cd = Counter(re.sub(r"\s+", "", d) for d in DATE_RE.findall(ct))
    lost, added = counter_diff(sd, cd)
    if lost or added:
        problems += 1
        print("\nDATES DIFFER (must be identical):")
        for d, n in lost.items():
            print("  only in source   : %s (x%d)" % (d, n))
        for d, n in added.items():
            print("  only in corrected: %s (x%d)" % (d, n))
    else:
        print("dates    : identical (%d)" % sum(sd.values()))

    sn, cn = Counter(NUM_RE.findall(st)), Counter(NUM_RE.findall(ct))
    lost, added = counter_diff(sn, cn)
    if lost or added:
        problems += 1
        print("NUMBERS DIFFER (quantities must be preserved):")
        for d, n in lost.items():
            print("  only in source   : %s (x%d)" % (d, n))
        for d, n in added.items():
            print("  only in corrected: %s (x%d)" % (d, n))
    else:
        print("numbers  : identical")

    # heading line and in-world date lines (new format: '# Title' + bold date lines, copied exactly)
    core_re = re.compile(r"^[^\W\d_]+(?: [^\W\d_]+)*(?: \d{1,2}(?:st|nd|rd|th))?, \d{4} DR(?: \([^)]*\))?$")
    def head_dates(lines):
        h = lines[0].strip() if lines and lines[0].startswith("# ") else None
        ds = [l.strip() for l in lines if l.strip() and core_re.match(l.strip().replace("*", ""))]
        return h, ds
    (hs_, ds_), (hc_, dc_) = head_dates(sl), head_dates(cl)
    new_format = int(num) >= 107
    if hs_ != hc_ or ds_ != dc_:
        what = []
        if hs_ != hc_: what.append("heading line ('%s' vs '%s')" % (hs_, hc_))
        if ds_ != dc_: what.append("in-world date lines (%d in source, %d in corrected)" % (len(ds_), len(dc_)))
        if new_format:
            problems += 1
            print("HEADING / IN-WORLD DATE LINES DIFFER (they must be copied exactly): " + "; ".join(what))
        else:
            print("note (legacy session): " + "; ".join(what))
    elif hs_ or ds_:
        print("heading/date lines: identical (%s, %d date line(s))" % ("heading present" if hs_ else "no heading", len(ds_)))
    if new_format and (not hs_ or not ds_):
        problems += 1
        print("NEW-FORMAT SESSION WITHOUT HEADING OR DATE LINES (needs '# Title' and bold in-world date lines)")

    sh = [l.strip() for l in sl if l.lstrip().startswith("#")]
    ch = [l.strip() for l in cl if l.lstrip().startswith("#")]
    if len(sh) != len(ch):
        problems += 1
        print("HEADING COUNT DIFFERS: source %d, corrected %d (structural change?)" % (len(sh), len(ch)))
    if len(sl) != len(cl):
        problems += 1
        print("LINE COUNT DIFFERS by %+d (structural change? paragraphs added/removed/merged)" % (len(cl) - len(sl)))

    sm = difflib.SequenceMatcher(None, sl, cl, autojunk=False)
    changed = [op for op in sm.get_opcodes() if op[0] != "equal"]
    nchg = sum(max(i2 - i1, j2 - j1) for _o, i1, i2, j1, j2 in changed)
    ratio = difflib.SequenceMatcher(None, st.split(), ct.split(), autojunk=False).ratio()
    print("changed  : %d of %d lines; word similarity %.1f%%" % (nchg, len(sl), ratio * 100))
    if ratio < 0.85 and len(st.split()) >= 80:
        problems += 1
        print("WARNING  similarity below 85%: corrected text may deviate beyond language corrections")

    if not a.summary:
        print("\n--- changes ([-source-] {+corrected+}) ---")
        shown = 0
        for op, i1, i2, j1, j2 in changed:
            if op == "replace" and (i2 - i1) == (j2 - j1):
                for k in range(i2 - i1):
                    print("L%d: %s" % (i1 + k + 1, word_diff(sl[i1 + k], cl[j1 + k])))
                    shown += 1
            else:
                for k in range(i1, i2):
                    print("L%d: [-LINE REMOVED/CHANGED-] %s" % (k + 1, sl[k]))
                for k in range(j1, j2):
                    print("C%d: {+LINE ADDED/CHANGED+} %s" % (k + 1, cl[k]))
                    shown += 1
        if not changed:
            print("(files are identical)")
    print("\nResult: %s" % ("REVIEW NEEDED (%d check(s) flagged)" % problems if problems else "no structural/date/number problems detected"))
    print("Note: this tool cannot judge whether a change is a correct language correction; a human/AI review of the shown changes is still required.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
