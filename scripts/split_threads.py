#!/usr/bin/env python3
"""One-off migration: split 06-campaign/active-threads.md into one file per thread.

Result:
    06-campaign/threads/thread-NNN-slug.md   one file per thread (stable ID thread-NNN)
    06-campaign/active-threads.md            slim entry page: intro + navigation + maintenance rules
    (then run `python scripts/build_indexes.py` to generate 06-campaign/INDEX.md)

Content is MOVED, not rewritten. The only changes are:
  * `../` links get one more `../` (the files are one directory deeper),
  * links to headings of the old file (`#7-patranie-...`) become links to the thread files,
  * a `- **ID:**` line is added, a stray single leading space before `- **Field:**` bullets is removed.
The script verifies that every non-empty content line survived and refuses to write otherwise.

Usage:
    python scripts/split_threads.py --dry-run             # plan + verification, writes nothing
    python scripts/split_threads.py                       # write
    python scripts/split_threads.py --source old.md       # read the old file from elsewhere
                                                          # (e.g. after `git show main:06-campaign/active-threads.md > old.md`)

Stdlib only, Python 3.9+. Delete this file after the migration.
"""
import argparse
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CAMP = ROOT / "06-campaign"
OUT = CAMP / "threads"
LINK_TARGET = re.compile(r"\]\(((?:[^()\s]|\([^()]*\))+)\)")
NUMBERED = re.compile(r"^(\d+)\.\s+(.*)$")
STATUS_RE = re.compile(r"\*\*Stav:\*\*\s*(Aktívn\w*|Otvoren\w*|Uzavret\w*)", re.I)


def gh_slug(title: str) -> str:
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", title)
    t = re.sub(r"[*`~]", "", t).strip().lower()
    t = re.sub(r"[^\w\- ]", "", t)
    return t.replace(" ", "-")


def ascii_slug(title: str, words: int = 6) -> str:
    t = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode()
    t = re.sub(r"[^a-zA-Z0-9]+", " ", t).strip().lower().split()
    return "-".join(t[:words])


def parse(text: str):
    """Return (intro_lines, sections[list of dict], rules_lines). Sections are H2/H3 blocks."""
    lines = text.split("\n")
    heads = [(i, len(m.group(1)), m.group(2).strip()) for i, l in enumerate(lines)
             if (m := re.match(r"^(#{1,6})\s+(.+?)\s*$", l))]
    h2 = [(i, t) for i, lv, t in heads if lv == 2]
    if not h2:
        sys.exit("No '##' headings found - is this already migrated?")
    intro = lines[: h2[0][0]]
    sections = []  # each: dict(title, level, start, end, parent)
    for k, (i, title) in enumerate(h2):
        end = h2[k + 1][0] if k + 1 < len(h2) else len(lines)
        kids = [(j, t) for j, lv, t in heads if lv == 3 and i < j < end]
        sections.append({"title": title, "start": i, "end": end, "kids": kids})
    return lines, intro, sections


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--source", metavar="FILE")
    a = ap.parse_args()
    src = Path(a.source) if a.source else CAMP / "active-threads.md"
    raw = src.read_bytes().decode("utf-8")
    crlf = "\r\n" in raw
    text = raw.replace("\r\n", "\n")
    if "06-campaign/threads" in str(src).replace("\\", "/") or ("## Navigácia" in text and "(threads/)" in text):
        sys.exit("This file is already the slim entry page - the migration was already done. "
                 "To re-run it, use --source with the OLD file (git show main:06-campaign/active-threads.md > old.md).")
    lines, intro, sections = parse(text)

    # ---- classify blocks -------------------------------------------------------------------
    blocks = []   # dict(title, number|None, a, b, old_slug)  a..b = line range of body (heading excluded)
    rules = None
    for s in sections:
        t = s["title"]
        if t.lower().startswith("pravidlá"):
            rules = s
            continue
        m = NUMBERED.match(t)
        if s["kids"]:  # group heading (e.g. "6. Ďalšie otvorené pozorovania", "Uzavreté línie")
            pre = [l for l in lines[s["start"] + 1: s["kids"][0][0]] if l.strip()]
            if pre:
                sys.exit("Group heading '%s' has its own text; cannot split automatically." % t)
            group_no = int(m.group(1)) if m else None
            for n, (j, kt) in enumerate(s["kids"]):
                end = s["kids"][n + 1][0] if n + 1 < len(s["kids"]) else s["end"]
                blocks.append({"title": kt, "number": group_no if n == 0 else None, "a": j + 1, "b": end,
                               "old_slug": gh_slug(kt), "group": t})
        else:
            blocks.append({"title": (m.group(2) if m else t), "number": int(m.group(1)) if m else None,
                           "a": s["start"] + 1, "b": s["end"], "old_slug": gh_slug(t), "group": None})
    if rules is None:
        sys.exit("Section 'Pravidlá priebežnej údržby' not found.")

    # ---- assign stable IDs -------------------------------------------------------------------
    used = {b["number"] for b in blocks if b["number"]}
    if len(used) != len([b for b in blocks if b["number"]]):
        sys.exit("Duplicate thread numbers in headings.")
    nxt = max(used) if used else 0
    for b in blocks:
        if not b["number"]:
            nxt += 1
            b["number"] = nxt
        b["id"] = "thread-%03d" % b["number"]
        b["file"] = "%s-%s.md" % (b["id"], ascii_slug(b["title"]))
    anchors = {}
    for b in blocks:
        anchors[b["old_slug"]] = b["file"]
    # full-heading slugs for numbered H2 (e.g. "1-urias-...")
    for s in sections:
        m = NUMBERED.match(s["title"])
        for b in blocks:
            if b["group"] is None and b["title"] == (m.group(2) if m else s["title"]) and not s["kids"]:
                anchors[gh_slug(s["title"])] = b["file"]

    # ---- build thread files ---------------------------------------------------------------------
    unresolved, fixed_space = [], 0

    def rewrite(line: str) -> str:
        def f(m):
            tg = m.group(1)
            if tg.startswith("../"):
                return "](../" + tg + ")"
            if tg.startswith("#"):
                key = tg[1:]
                if key in anchors:
                    return "](%s)" % anchors[key]
                unresolved.append(tg)
            return m.group(0)
        return LINK_TARGET.sub(f, line)

    files = {}
    for b in blocks:
        body = lines[b["a"]: b["b"]]
        while body and not body[0].strip():
            body.pop(0)
        while body and not body[-1].strip():
            body.pop()
        new_body = []
        for l in body:
            if re.match(r"^ - \*\*", l):
                l = l[1:]
                fixed_space += 1
            new_body.append(rewrite(l))
        if not STATUS_RE.search("\n".join(new_body)):
            sys.exit("Thread '%s' has no '- **Stav:**' line." % b["title"])
        content = ["# " + b["title"], "", "- **ID:** " + b["id"]] + new_body
        files[b["file"]] = "\n".join(content) + "\n"
        b["body"] = body

    # ---- slim entry page ----------------------------------------------------------------------------
    rules_body = [l for l in lines[rules["start"] + 1: rules["end"]]]
    while rules_body and not rules_body[0].strip():
        rules_body.pop(0)
    while rules_body and not rules_body[-1].strip():
        rules_body.pop()
    new_rules, changed_rules = [], []
    for l in rules_body:
        l2 = l.strip()
        if l2.startswith("- Vyriešené línie presuň do sekcie"):
            nl = ("- Vyriešenú líniu nemaž ani nepresúvaj: v jej súbore nastav `- **Stav:** Uzavretá`, doplň "
                  "`- **Výsledok:**` (stručne) a zdroje. Súbor ostáva v `threads/`, ID sa nikdy nemení ani nepoužije znova.")
            changed_rules.append((l, nl))
            new_rules.append(nl)
        elif l2.startswith("- Udržuj tento dokument ako stručný stavový prehľad."):
            nl = l.replace("tento dokument", "každý súbor línie").replace("tento dokument", "každý súbor línie")
            changed_rules.append((l, nl))
            new_rules.append(nl)
        elif l2.startswith("- Tento dokument má byť") or "Tento dokument má byť stručný" in l2:
            nl = l.replace("Tento dokument má byť", "Súbory línií majú byť")
            changed_rules.append((l, nl))
            new_rules.append(nl)
        else:
            new_rules.append(l.rstrip())
    new_rules.append("- Po každej zmene v `threads/` spusti `python scripts/build_indexes.py`, aby sa pregeneroval "
                     "`06-campaign/INDEX.md` (generovaný súbor, neupravuj ručne).")
    new_rules.append("- Novej línii pridel nasledujúce voľné ID `thread-NNN` (pozri `INDEX.md`), súbor pomenuj "
                     "`thread-NNN-kratky-nazov.md`, štruktúra podľa existujúcich súborov (ID, Stav, Posledný známy stav, "
                     "Potvrdené udalosti a poznatky, Tvrdenia a domnienky, Možné stopy, Otvorené otázky, Súvisiace záznamy, Zdroje).")
    intro_txt = "\n".join(intro).rstrip() + "\n"
    entry = (intro_txt + "\n## Navigácia\n\n"
             "- [Index línií](INDEX.md) – jeden riadok na líniu (ID, stav, posledný zdroj, začiatok aktuálneho stavu). "
             "Generovaný súbor.\n"
             "- Jednotlivé línie sú samostatné súbory v [threads/](threads/) (`thread-NNN-nazov.md`). "
             "Čítaj len tie, ktorých sa úloha týka.\n\n"
             "## Pravidlá priebežnej údržby\n\n" + "\n".join(new_rules) + "\n")

    # ---- verification: no content line lost ------------------------------------------------------------
    def canon(l: str) -> str:
        l = l.strip()
        l = re.sub(r"\]\(\.\./\.\./", "](../", l)
        l = re.sub(r"\]\((?:#[^)]*|thread-[^)]*\.md)\)", "](LOCAL)", l)
        return l

    def bag(ls):
        return Counter(canon(l) for l in ls if l.strip())

    orig_threads = bag([l for b in blocks for l in lines[b["a"]: b["b"]]])
    new_threads = bag([l for fn, c in files.items() for l in c.split("\n")[3:]])
    lost = orig_threads - new_threads
    extra = new_threads - orig_threads
    orig_rules = bag(rules_body)
    new_rules_bag = bag(new_rules)
    lost_rules = {k: v for k, v in (orig_rules - new_rules_bag).items()}
    orig_intro = bag(intro[1:])
    ok_intro = not (orig_intro - bag(entry.split("\n")))
    problems = []
    if lost:
        problems.append("LOST thread lines: %d, e.g. %r" % (sum(lost.values()), list(lost)[:2]))
    if extra:
        problems.append("UNEXPECTED thread lines: %d, e.g. %r" % (sum(extra.values()), list(extra)[:2]))
    expected_lost_rules = {canon(o) for o, _n in changed_rules}
    if set(lost_rules) - expected_lost_rules:
        problems.append("LOST rule lines: %r" % (set(lost_rules) - expected_lost_rules))
    if not ok_intro:
        problems.append("intro text changed")
    covered = sum(b["b"] - b["a"] for b in blocks)
    total_body = len(lines)

    print("Source: %s (%d lines, %s)" % (src, len(lines), "CRLF" if crlf else "LF"))
    print("\nPlan (%d threads):" % len(blocks))
    for b in blocks:
        st = STATUS_RE.search("\n".join(lines[b["a"]: b["b"]]))
        print("  %s  %-8s %6.1f KiB  %s" % (b["id"], st.group(1) if st else "?",
              len(files[b["file"]].encode()) / 1024.0, b["file"]))
    print("\nstray leading spaces fixed: %d" % fixed_space)
    print("anchor links rewritten to files; unresolved: %s" % (sorted(set(unresolved)) or "none"))
    print("changed/added rule bullets: %d changed, +2 added" % len(changed_rules))
    for o, n in changed_rules:
        print("  - was: %s\n    now: %s" % (o.strip()[:110], n.strip()[:110]))
    print("entry page: %.1f KiB (was %.1f KiB in total)" % (len(entry.encode()) / 1024.0, len(raw.encode()) / 1024.0))
    if problems:
        print("\nVERIFICATION FAILED - nothing written:")
        for p in problems:
            print("  " + p)
        sys.exit(1)
    print("\nVerification OK: every non-empty content line of every thread, the intro and all unchanged rule bullets "
          "were preserved.")
    if unresolved:
        print("WARNING: unresolved in-document links left untouched - fix by hand: %s" % sorted(set(unresolved)))
    if a.dry_run:
        print("\n--dry-run: nothing written.")
        return
    OUT.mkdir(parents=True, exist_ok=True)
    nl = "\r\n" if False else "\n"
    for fn, c in files.items():
        (OUT / fn).write_bytes(c.encode("utf-8"))
    (CAMP / "active-threads.md").write_bytes(entry.encode("utf-8"))
    print("\nWritten %d files to %s and the new %s." % (len(files), OUT.relative_to(ROOT), "06-campaign/active-threads.md"))
    print("Next: python scripts/build_indexes.py && python scripts/validate.py")


if __name__ == "__main__":
    main()
