#!/usr/bin/env python3
"""Deterministic repository checks for the Entropia chronicle.

Usage:
    python scripts/validate.py                    # run all checks
    python scripts/validate.py --manifest-diff    # which source files differ from the manifest (writes nothing)
    python scripts/validate.py --write-manifest   # (re)create the source manifest after YOUR approved edits
    python scripts/validate.py --git-base main    # also diff 01-source-sessions against a Git ref

Exit code 1 if any ERROR was found, otherwise 0. WARNINGs never fail the run.
Stdlib only, Python 3.9+.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import (ROOT, SESSION_RE, anchors, links, md_files, read, rel,  # noqa: E402
                     sha256_normalized, mask_fences)

SRC = ROOT / "01-source-sessions"
COR = ROOT / "02-corrected-sessions"
MANIFEST = ROOT / "00-project" / "source-manifest.sha256"
NPC_FILE_RE = re.compile(r"^(npc-(\d{3,}))-.+\.md$")
DATE_FILE_RE = re.compile(r"^\d{3,4}-(?:[a-z]+-\d{1,2}|[a-z]+)\.md$")   # 1499-eleint-25.md or a festival day such as 1499-highharvestide.md

errors, warnings = [], []
err = lambda m: errors.append(m)
warn = lambda m: warnings.append(m)


def check_links():
    cache = {}
    for p in md_files():
        if p.name == "TEMPLATE.md":
            continue  # templates contain placeholder links (they are copied one level deeper)
        text = read(p)
        for no, target in links(text):
            if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I) or target.startswith("//"):
                continue  # http(s), mailto, ...
            path_part, _, frag = target.partition("#")
            path_part = urllib.parse.unquote(path_part)
            if not path_part:
                dest = p
            else:
                dest = (p.parent / path_part).resolve()
            try:
                dest.relative_to(ROOT)
            except ValueError:
                err("%s:%d link leaves the repository: %s" % (rel(p), no, target))
                continue
            if not dest.exists():
                err("%s:%d broken link: %s" % (rel(p), no, target))
                continue
            if frag and dest.suffix == ".md" and dest.is_file():
                if dest not in cache:
                    cache[dest] = anchors(read(dest))
                if urllib.parse.unquote(frag).lower() not in cache[dest]:
                    warn("%s:%d anchor not found: %s" % (rel(p), no, target))


STRICT_CORRECTED = ("03-characters", "04-world", "05-timeline", "06-campaign", "08-combat-chronology")   # folders whose source references must point to 02-corrected-sessions/
# Other folders may cite either 01-source-sessions/ or 02-corrected-sessions/ until they are migrated;
# add a folder name here when its records have been switched to 02-corrected-sessions/.


def check_source_links():
    """Source references: strict folders cite 02-corrected-sessions/, the others may cite either."""
    for p in md_files(exclude_top=("00-project", "01-source-sessions", "02-corrected-sessions", "scripts")):
        top = rel(p).split("/")[0]
        if top not in STRICT_CORRECTED:
            continue
        for no, target in links(read(p)):
            if "01-source-sessions/" in urllib.parse.unquote(target):
                err("%s:%d points to 01-source-sessions/, but %s/ cites 02-corrected-sessions/: %s"
                    % (rel(p), no, top, target))


def check_sessions():
    src = {p.name: p for p in SRC.glob("*.md")} if SRC.exists() else {}
    cor = {p.name: p for p in COR.glob("*.md")} if COR.exists() else {}
    nums = {}
    for name in src:
        m = SESSION_RE.match(name)
        if not m:
            warn("01-source-sessions/%s does not match NNN-DD.MM.YYYY-title.md" % name)
            continue
        nums.setdefault(m.group(1), []).append(name)
    for n, names in nums.items():
        if len(names) > 1:
            err("duplicate session number %s in 01-source-sessions: %s" % (n, ", ".join(names)))
    for name in cor:
        if not SESSION_RE.match(name):
            warn("02-corrected-sessions/%s does not match the session filename convention" % name)
        if name not in src:
            err("02-corrected-sessions/%s has no source file with the same name" % name)
    if nums:
        ints = sorted(int(n) for n in nums)
        gaps = sorted(set(range(ints[0], ints[-1] + 1)) - set(ints))
        if gaps:
            warn("gaps in source session numbering: %s" % ", ".join("%03d" % g for g in gaps))


def _load_manifest():
    saved = {}
    if MANIFEST.exists():
        for line in read(MANIFEST).splitlines():
            if line.strip():
                h, _, n = line.partition("  ")
                saved[n.strip()] = h.strip()
    return saved


def manifest_diff():
    """Return (changed, added, removed) source file names compared with the saved manifest."""
    files = sorted(SRC.glob("*.md")) if SRC.exists() else []
    current = {p.name: sha256_normalized(p) for p in files}
    saved = _load_manifest()
    changed = sorted(n for n in saved if n in current and current[n] != saved[n])
    added = sorted(n for n in current if n not in saved)
    removed = sorted(n for n in saved if n not in current)
    return current, saved, changed, added, removed


def check_manifest(write: bool):
    current, saved, changed, added, removed = manifest_diff()
    if write:
        if saved:
            print("Compared with the old manifest: %d changed, %d new, %d removed, %d unchanged."
                  % (len(changed), len(added), len(removed), len(current) - len(changed) - len(added)))
            for tag, names in (("changed", changed), ("new", added), ("removed", removed)):
                for n in names:
                    print("  %-8s %s" % (tag, n))
        MANIFEST.write_text("".join("%s  %s\n" % (h, n) for n, h in sorted(current.items())),
                            encoding="utf-8", newline="\n")
        print("Manifest written: %s (%d files)" % (rel(MANIFEST), len(current)))
        print("Commit it together with the source changes, in a PR that you review yourself. "
              "Agents never update the manifest.")
        return
    if not MANIFEST.exists():
        warn("source manifest missing - run `python scripts/validate.py --write-manifest` on a trusted "
             "state of main and commit it; until then source immutability cannot be verified")
        return
    for n in removed:
        err("source file missing or renamed: %s" % n)
    for n in changed:
        err("SOURCE FILE CONTENT CHANGED: 01-source-sessions/%s" % n)
    for n in added:
        warn("source file not in manifest (new or renamed; update the manifest only after user approval): %s" % n)
    if len(changed) >= 5:
        warn("%d source files differ from the manifest. If you edited them on purpose, review `git diff --stat "
             "-- 01-source-sessions` and then run `python scripts/validate.py --write-manifest`." % len(changed))


def _git(*args):
    """Run git in the repository root and return stdout as bytes (raises on failure)."""
    out = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, timeout=60)
    if out.returncode != 0:
        raise OSError(out.stderr.decode("utf-8", "replace").strip() or "git failed")
    return out.stdout


def _norm(b: bytes) -> bytes:
    return b.replace(b"\r\n", b"\n")


def check_git_base(base: str):
    """Compare 01-source-sessions (working tree) with a Git ref.

    Content is compared with CRLF and LF treated as equal:
      identical content, different line endings -> one summarizing WARNING
      different content / deleted file          -> ERROR per file
      renamed with identical content            -> WARNING (needs user approval)
      new file                                  -> WARNING (fine only for an approved new session)
    """
    try:
        raw = _git("diff", "--name-status", "-z", "-M", base, "--", "01-source-sessions")
    except (OSError, subprocess.SubprocessError) as e:
        warn("git comparison skipped: %s" % e)
        return
    tok = [t for t in raw.decode("utf-8").split("\0") if t != ""]
    eol_only, i = [], 0
    while i < len(tok):
        status = tok[i]
        if status[0] in "RC":
            old, new, i = tok[i + 1], tok[i + 2], i + 3
        else:
            old = new = tok[i + 1]
            i += 2
        if status[0] == "A":
            warn("new source file (OK only for an approved new session): %s" % new)
        elif status[0] == "D":
            err("source file deleted compared to %s: %s" % (base, old))
        elif status[0] in "MRC":
            try:
                before = _git("show", "%s:%s" % (base, old))
                after = (ROOT / new).read_bytes()
            except (OSError, subprocess.SubprocessError) as e:
                warn("could not compare %s: %s" % (new, e))
                continue
            same_text = _norm(before) == _norm(after)
            if status[0] == "R":
                if same_text:
                    warn("source renamed with identical content (needs user approval): %s -> %s" % (old, new))
                else:
                    err("source renamed AND content changed: %s -> %s" % (old, new))
            elif not same_text:
                err("SOURCE CONTENT differs from %s: %s" % (base, new))
            elif before != after:
                eol_only.append(new)
        else:
            err("01-source-sessions: unexpected change '%s' for %s" % (status, new))
    if eol_only:
        warn("%d source file(s) differ from %s only in line endings (content identical), e.g. %s"
             % (len(eol_only), base, ", ".join(eol_only[:3])))


NPC_TIERS = ("major", "important", "minor")
NPC_STAV_MAX = 40


def check_npcs():
    """03-characters: profiles in npc/, register in README.md grouped by `Skupina`, one source line per profile."""
    chars = ROOT / "03-characters"
    reg = chars / "README.md"
    npc_dir = chars / "npc"
    if not npc_dir.exists():
        return
    known = set()
    for folder in ("02-corrected-sessions", "01-source-sessions"):
        fd = ROOT / folder
        if fd.exists():
            known |= {p.name[:3] for p in fd.glob("*.md")}
    for tier in NPC_TIERS:
        if (chars / tier).exists() and any((chars / tier).glob("npc-*.md")):
            err("03-characters/%s/ still contains profiles; profiles live in 03-characters/npc/" % tier)
    files = {}
    for p in sorted(npc_dir.glob("*.md")):
        r = rel(p)
        m = NPC_FILE_RE.match(p.name)
        if not m:
            warn("%s does not match npc-NNN-slug.md" % r)
            continue
        npc_id = m.group(2)
        if npc_id in files:
            err("duplicate NPC id npc-%s: %s and %s" % (npc_id, rel(files[npc_id]), r))
        files[npc_id] = p
        text = mask_fences(read(p))
        lines = text.split("\n")
        if not lines[0].startswith("# "):
            err("%s must start with a '# ' title" % r)
        meta = {}
        for l in lines[1:]:
            mm = re.match(r"^- \*\*([^*]+):\*\*\s*(.*)$", l)
            if mm:
                meta.setdefault(mm.group(1), mm.group(2).strip())
            elif l.startswith("## "):
                break
        for f in ("ID", "Kategória", "Skupina", "Stav", "Rola"):
            if not meta.get(f):
                err("%s has no '- **%s:**' field" % (r, f))
        if meta.get("ID") and meta["ID"] != "npc-" + npc_id:
            err("%s: ID field %s does not match the filename" % (r, meta["ID"]))
        if meta.get("Kategória") and meta["Kategória"] not in NPC_TIERS:
            err("%s: Kategória must be major / important / minor" % r)
        if len(meta.get("Rola", "")) > 110:
            warn("%s: Rola is longer than 110 characters (it should be a few words)" % r)
        if len(meta.get("Stav", "")) > NPC_STAV_MAX:
            warn("%s: Stav is longer than %d characters" % (r, NPC_STAV_MAX))
        heads = re.findall(r"(?m)^## (.*)$", text)
        for need in ("Súhrn", "Postoj k družine"):
            if need not in heads:
                err("%s has no '## %s' section" % (r, need))
        mp = re.search(r"(?ms)^## Postoj k družine\n(.*?)(?=^## |\n  <sub>Zdroj|\Z)", text)
        if mp and not re.match(r"\s*\*\*(Spojenecký|Naklonený|Neutrálny|Nedôverčivý|Nepriateľský|Neznámy)\*\*", mp.group(1)):
            err("%s: 'Postoj k družine' must start with **Spojenecký / Naklonený / Neutrálny / Nedôverčivý / Nepriateľský / Neznámy**" % r)
        tag = [l for l in lines if l.startswith("  <sub>Zdroj:")]
        if len(tag) != 1:
            err("%s must end with exactly one source line '  <sub>Zdroj: ...</sub>' (has %d)" % (r, len(tag)))
        else:
            if lines[-1:] and not lines[-1].startswith("  <sub>Zdroj:") and any(x.strip() for x in lines[lines.index(tag[0]) + 1:]):
                warn("%s: the source line should be the last line" % r)
            nums = set(re.findall(r"Sedenie (\d{3}) –", tag[0]))
            ml = re.match(r"^  <sub>Zdroj: sedenia ([\d, ]+) \(", tag[0])
            if ml:
                nums |= set(re.findall(r"\d{3}", ml.group(1)))
            if not nums:
                err("%s: the source line lists no sessions" % r)
            for n in sorted(nums - known) if known else []:
                err("%s: cites session %s which does not exist" % (r, n))
        if re.search(r"\]\((?:\.\./)+01-source-sessions/", text):
            err("%s links 01-source-sessions/ (cite sessions in parentheses and in the source line)" % r)
        body_cites = set(re.findall(r"\((\d{3})(?:, \d{3})*\)", text))
        if "Neznáme" == meta.get("Iné mená"):
            warn("%s: 'Iné mená: Neznáme' - omit the field when there is no alias" % r)
        META_BY_ID[npc_id] = meta
    if not reg.exists():
        err("03-characters/README.md (register) missing")
        return
    rtext = read(reg)
    rows = re.findall(r"(?m)^\| (npc-\d{3}) \| \[([^\]]*)\]\(npc/([^)]+)\) \| (major|important|minor) \| ([^|]*) \| ([^|]*) \|", rtext)
    reg_ids = {}
    for rid, rname, rfile, rtier, rstav, rrola in rows:
        reg_ids[rid[4:]] = (rfile, rtier, rstav.strip(), rrola.strip())
    for npc_id, p in files.items():
        if npc_id not in reg_ids:
            err("%s is not in the NPC register (03-characters/README.md)" % rel(p))
            continue
        rfile, rtier, rstav, rrola = reg_ids[npc_id]
        meta = META_BY_ID.get(npc_id, {})
        if rfile != p.name:
            err("register links %s but the profile is %s" % (rfile, p.name))
        if meta.get("Kategória") and meta["Kategória"] != rtier:
            err("%s: Kategória %s differs from the register (%s)" % (rel(p), meta["Kategória"], rtier))
        if meta.get("Stav") and meta["Stav"] != rstav:
            warn("%s: Stav differs from the register ('%s' vs '%s')" % (rel(p), meta["Stav"], rstav))
        if meta.get("Rola") and meta["Rola"] != rrola:
            warn("%s: Rola differs from the register" % rel(p))
    for npc_id in sorted(set(reg_ids) - set(files)):
        err("register lists npc-%s but no profile file exists" % npc_id)
    groups = re.findall(r"(?m)^### (.+)$", rtext.split("## Register podľa skupín", 1)[-1].split("## Abecedný zoznam", 1)[0])
    seen_in_group = {}
    sect = rtext.split("## Register podľa skupín", 1)[-1].split("## Abecedný zoznam", 1)[0]
    for gname, block in re.findall(r"(?ms)^### (.+?)\n(.*?)(?=^### |\Z)", sect):
        for rid in re.findall(r"(?m)^\| (npc-\d{3}) \|", block):
            seen_in_group.setdefault(rid[4:], []).append(gname.strip())
    for npc_id, meta in META_BY_ID.items():
        gs = seen_in_group.get(npc_id, [])
        if len(gs) != 1:
            err("npc-%s must be listed in exactly one register group (found %d)" % (npc_id, len(gs)))
        elif meta.get("Skupina") and meta["Skupina"] != gs[0]:
            err("npc-%s: Skupina '%s' differs from its register group '%s'" % (npc_id, meta["Skupina"], gs[0]))
    alpha = set(re.findall(r"(?m)^\| [^|]+ \| (npc-\d{3}) \| [^|]+ \|$", rtext.split("## Abecedný zoznam", 1)[-1]))
    for npc_id in files:
        if "npc-" + npc_id not in alpha:
            warn("npc-%s is missing in the alphabetical list of the register" % npc_id)
    for pname in ("gorim", "kalten", "tristan"):
        if re.search(r"npc-\d+-%s\b" % pname, rtext, re.I):
            err("player character %s appears in the NPC register" % pname)
    if files:
        nums = sorted(int(i) for i in files)
        gaps = sorted(set(range(1, nums[-1] + 1)) - set(nums))
        if gaps:
            warn("NPC id gaps (fine if ids were retired): %s" % ", ".join("npc-%03d" % g for g in gaps))


META_BY_ID = {}


TAG_RE = re.compile(
    r"^  <sub>Zdroj: \[Sedenie (\d{3}) – ([^\]\n]+)\]\(\.\./\.\./02-corrected-sessions/((?:[^()\s]|\([^()]*\))+\.md)\)(?:;[^\n]*?)?</sub>$")
DAY_SESSIONS = {}      # date document stem -> list of session numbers (filled by check_timeline)
SESSION_TITLES = {}    # session number -> title used in the source lines of the date documents


def check_timeline():
    tl = ROOT / "05-timeline"
    idx = tl / "timeline.md"
    dates = tl / "dates"
    DAY_SESSIONS.clear()
    if not dates.exists():
        return
    names = sorted(p.name for p in dates.glob("*.md"))
    itext = urllib.parse.unquote(read(idx)) if idx.exists() else ""
    if not idx.exists():
        err("05-timeline/timeline.md missing")
    index_titles = {f: re.sub(r"\s+", " ", t).strip() for t, f in re.findall(r"- \[([^\]\n]*)\]\(dates/([^)\n]+\.md)\)", itext)}
    titles = SESSION_TITLES
    titles.clear()
    for n in names:
        r = "05-timeline/dates/%s" % n
        if n != "unknown.md" and not DATE_FILE_RE.match(n):
            warn("%s does not look like YYYY-month-DD.md" % r)
        if idx.exists() and n not in itext:
            err("timeline index does not link %s" % r)
        lines = read(dates / n).split("\n")
        if not lines[0].startswith("## ") or any(l.startswith("#") for l in lines[1:]):
            err("%s: the file must start with one '## ' heading and have no other headings" % r)
        elif n in index_titles and lines[0][3:].strip() != index_titles[n]:
            warn("%s: heading differs from its entry in timeline.md" % r)
        pending, last, sessions = 0, None, []
        for no, l in enumerate(lines[1:], 2):
            if not l.strip():
                continue
            if l.startswith("- "):
                pending += 1
                if l.count("**") % 2:
                    err("%s:%d unbalanced bold markers" % (r, no))
                continue
            m = TAG_RE.match(l)
            if not m:
                err("%s:%d unexpected line (only '- ' bullets and '  <sub>Zdroj: [Sedenie NNN – Názov](../../02-corrected-sessions/…)</sub>' lines are allowed): %.70s" % (r, no, l))
                continue
            num, title, fname = m.group(1), m.group(2).strip(), m.group(3)
            if not fname.startswith(num + "-"):
                err("%s:%d source line says session %s but links %s" % (r, no, num, fname))
            if lines[no - 2].strip():
                warn("%s:%d source line should be preceded by one blank line" % (r, no))
            if pending == 0:
                err("%s:%d source line without bullets before it" % (r, no))
            pending = 0
            if last is not None and int(num) <= last:
                err("%s:%d sessions must be in ascending order, each only once per day (%s after %03d)" % (r, no, num, last))
            last = int(num)
            sessions.append(num)
            if num in titles and titles[num] != title:
                err("%s:%d title of session %s differs from the one used elsewhere ('%s' vs '%s')" % (r, no, num, title, titles[num]))
            titles.setdefault(num, title)
        if pending:
            err("%s: bullets at the end of the file have no source line" % r)
        if not sessions:
            err("%s: no source lines found" % r)
        DAY_SESSIONS[n[:-3]] = sessions
    for m in re.finditer(r"dates/([\w\-.]+\.md)", itext):
        if m.group(1) not in names:
            err("timeline index links missing date file %s" % m.group(1))


NEW_FORMAT_FROM = 107   # first session written in the new format (heading + bold in-world dates)
ASCII_NAME_RE = re.compile(r"^\d{3}-\d{2}\.\d{2}\.\d{4}-[A-Za-z0-9_()&\-]+\.md$")
WORD = r"[^\W\d_]+"
DATE_CORE_RE = re.compile(r"^%s(?: %s)*(?: \d{1,2}(?:st|nd|rd|th))?, \d{4} DR(?: \([^)]*\))?$" % (WORD, WORD))


HEAD_PREFIX_RE = re.compile(r"^Sedenie\s+\d{3}\s*[-–—:]\s*")


def heading_title(line):
    """Title of a session heading line ('# Title' or '# Sedenie NNN - Title')."""
    return HEAD_PREFIX_RE.sub("", line[2:].strip()) if line.startswith("# ") else ""


def _session_head(p):
    lines = read(p).split("\n")
    dates = []
    for i, l in enumerate(lines):
        core = l.strip().replace("*", "")
        if core and DATE_CORE_RE.match(core):
            dates.append((i + 1, l.strip()))
    return lines, dates


def check_new_sessions():
    """Sessions >= NEW_FORMAT_FROM: ASCII file name, '# Title' on line 1, in-world dates as bold lines,
    corrected copy keeps both exactly, title equals the title used in the date documents."""
    heads = {}
    for folder, label in ((SRC, "01-source-sessions"), (COR, "02-corrected-sessions")):
        if not folder.exists():
            continue
        for p in sorted(folder.glob("*.md")):
            m = SESSION_RE.match(p.name)
            if not m or int(m.group(1)) < NEW_FORMAT_FROM:
                continue
            r = "%s/%s" % (label, p.name)
            num = m.group(1)
            if not ASCII_NAME_RE.match(p.name):
                err("%s: file name must be NNN-DD.MM.YYYY-Title_in_ASCII.md (no diacritics, spaces, quotes or colons)" % r)
            if not (1 <= int(m.group(2)) <= 31 and 1 <= int(m.group(3)) <= 12):
                err("%s: the session date in the file name is not a valid DD.MM" % r)
            lines, dates = _session_head(p)
            if not lines[0].startswith("# ") or not lines[0][2:].strip():
                err("%s: line 1 must be the heading '# Title' (or '# Sedenie NNN - Title')" % r)
            elif len(lines) < 2 or lines[1].strip():
                err("%s: line 2 must be empty (after the heading)" % r)
            if not dates:
                warn("%s: no in-world date line found (expected e.g. **Eleint 25th, 1499 DR (25.9.1499)**)" % r)
            for no, l in dates:
                if l != "**" + l.replace("*", "") + "**":
                    err("%s:%d in-world date line must be exactly **%s** (the whole line bold)" % (r, no, l.replace("*", "")))
            heads.setdefault(num, {})[label] = (lines[0], [l for _no, l in dates])
    for num, h in heads.items():
        if "01-source-sessions" in h and "02-corrected-sessions" in h:
            s, c = h["01-source-sessions"], h["02-corrected-sessions"]
            if s[0] != c[0]:
                err("session %s: the heading of the corrected copy differs from the source ('%s' vs '%s')" % (num, c[0][:60], s[0][:60]))
            if s[1] != c[1]:
                err("session %s: the in-world date lines of the corrected copy differ from the source (dates are never changed)" % num)
        title = heading_title((h.get("01-source-sessions") or h.get("02-corrected-sessions") or ("",))[0])
        if num in SESSION_TITLES and title and SESSION_TITLES[num] != title:
            err("session %s: title in the date documents ('%s') differs from the heading ('%s')" % (num, SESSION_TITLES[num], title))
        if "02-corrected-sessions" in h and num not in SESSION_TITLES and DAY_SESSIONS:
            warn("session %s has a corrected copy but is not cited in any date document yet (05-timeline/dates/)" % num)


def check_short_timeline():
    p = ROOT / "05-timeline" / "timeline-short.md"
    if not p.exists():
        if DAY_SESSIONS:
            warn("05-timeline/timeline-short.md is missing (short version of the timeline)")
        return
    cur, cov = None, {}
    for no, l in enumerate(read(p).split("\n"), 1):
        m = re.match(r"^## \[[^\]\n]*\]\(dates/([^)\n]+)\.md\)", l)
        if m:
            cur = m.group(1)
            cov[cur] = set()
            if cur not in DAY_SESSIONS:
                err("05-timeline/timeline-short.md:%d day '%s' has no date document" % (no, cur))
        elif l.startswith("## "):
            warn("05-timeline/timeline-short.md:%d heading without a link to its date document" % no)
        elif l.startswith("- "):
            if l.count("**") % 2:
                err("05-timeline/timeline-short.md:%d unbalanced bold markers" % no)
            m = re.search(r"\((\d{3})(?:–(\d{3}))?\)$", l)
            if not m:
                err("05-timeline/timeline-short.md:%d bullet must end with (NNN) or (NNN–NNN) - the sessions it summarizes" % no)
            elif cur is None:
                err("05-timeline/timeline-short.md:%d bullet before the first day heading" % no)
            else:
                a = int(m.group(1)); b = int(m.group(2) or a)
                if b < a:
                    err("05-timeline/timeline-short.md:%d session range is reversed" % no)
                cov[cur].update("%03d" % x for x in range(a, b + 1))
    for day, sessions in DAY_SESSIONS.items():
        if day not in cov:
            err("05-timeline/timeline-short.md has no section for day '%s'" % day)
            continue
        missing = [s for s in sessions if s not in cov[day]]
        if missing:
            err("05-timeline/timeline-short.md: session(s) %s of dates/%s.md are not covered; add a story-relevant bullet ending with (NNN)"
                % (", ".join(missing), day))
        extra = sorted(cov[day] - set(sessions))
        if extra:
            warn("05-timeline/timeline-short.md: day '%s' cites session(s) %s that are not in dates/%s.md" % (day, ", ".join(extra), day))


WORLD_TAG_RE = re.compile(r"^  <sub>Zdroj: (?:sedenia [\d, ]+ \(|\[Sedenie (\d{3}) – ([^\]\n]+)\]\((?:\.\./){1,2}02-corrected-sessions/)")
WORLD_LABELS_ALL = ("Potvrdené používateľom", "Potvrdené", "Tvrdenie", "Domnienka", "Neznáme", "Rozpor")
WORLD_FILES = ("hlbina.md", "hlbina/sprava.md", "hlbina/skupiny.md", "hlbina/miesta.md", "hlbina/pod-mestom.md", "locations.md", "factions.md", "lore.md", "bestiary/aberracie-a-tvory-prazdnoty.md", "bestiary/demoni-a-diabli.md", "bestiary/nemrtvi.md", "bestiary/humanoidi.md", "bestiary/konstrukty-a-ozivene-tvory.md", "bestiary/podzemne-prisery.md", "bestiary/ostatne-prisery.md", "items.md")


def check_world_sources():
    """04-world: every `###` entry has a **Stav:**, ends with one source line, and cites existing sessions."""
    known = set()
    for folder in ("02-corrected-sessions", "01-source-sessions"):
        fd = ROOT / folder
        if fd.exists():
            known |= {p.name[:3] for p in fd.glob("*.md")}
    for f in WORLD_FILES:
        p = ROOT / "04-world" / f
        if not p.exists():
            continue
        r = "04-world/%s" % f
        text = mask_fences(read(p))
        lines = text.split("\n")
        if not lines[0].startswith("# "):
            err("%s must start with a '# ' title" % r)
        for no, l in enumerate(lines, 1):
            if l.startswith("#### "):
                warn("%s:%d level-4 heading (entries are '###', groups '##')" % (r, no))
        for b in re.split(r"(?m)^(?=### )", text)[1:]:
            title = b.split("\n", 1)[0][4:].strip()
            if not re.search(r"(?m)^- \*\*Stav:\*\*\s*\S", b):
                statue_stubs = ("Ctihodný rytier", "Grif", "Jastrabí muž", "Lapač bohov",
                                "Sahuagin pokorný", "Veľký opilec", "Zasnená dáma")
                if f != "hlbina/sprava.md" or title not in statue_stubs:
                    err("%s: entry '%s' has no '- **Stav:**' line" % (r, title))
            else:
                st = re.search(r"(?m)^- \*\*Stav:\*\*\s*(.+)$", b).group(1).strip()
                if f != "items.md" and not any(st.startswith(l) for l in WORLD_LABELS_ALL):
                    warn("%s: entry '%s' - Stav does not start with an evidence label (%s)" % (r, title, " / ".join(WORLD_LABELS_ALL)))
            tag = [l for l in b.split("\n") if l.startswith("  <sub>Zdroj:")]
            if len(tag) != 1:
                err("%s: entry '%s' must have exactly one source line '  <sub>Zdroj: ...</sub>' (has %d)" % (r, title, len(tag)))
                continue
            nums = set(re.findall(r"Sedenie (\d{3}) –", tag[0]))
            m = re.match(r"^  <sub>Zdroj: sedenia ([\d, ]+) \(", tag[0])
            if m:
                nums |= set(re.findall(r"\d{3}", m.group(1)))
            if not nums:
                err("%s: entry '%s' has a source line without session numbers" % (r, title))
            for n in sorted(nums - known) if known else []:
                err("%s: entry '%s' cites session %s which does not exist" % (r, title, n))
            for no2, l in enumerate(b.split("\n")):
                if "../01-source-sessions/" in l:
                    err("%s: entry '%s' links 01-source-sessions/ (04-world cites 02-corrected-sessions/)" % (r, title))
                    break
    hl = ROOT / "04-world" / "hlbina.md"
    if hl.exists() and "## Vývoj udalostí" not in read(hl):
        warn("04-world/hlbina.md has no '## Vývoj udalostí' section")


THREAD_THEMES = ("Hád, Tasha a Dráp", "Entropia a jej služobníci", "Shar, Selune a Podhorie",
                 "Vláda a spiklenci v Hlbine", "Staré záhady")
THREAD_MAX_KIB = 8.0
THREAD_WARN_KIB = 6.0


def check_threads():
    d = ROOT / "06-campaign" / "threads"
    if not d.exists():
        return
    seen = {}
    sessions_known = set()
    for folder in ("02-corrected-sessions", "01-source-sessions"):
        fd = ROOT / folder
        if fd.exists():
            sessions_known |= {p.name[:3] for p in fd.glob("*.md")}
    for p in sorted(d.glob("*.md")):
        r = rel(p)
        m = re.match(r"^(thread-(\d{3,}))-.+\.md$", p.name)
        if not m:
            warn("%s does not match thread-NNN-slug.md" % r)
            continue
        text = read(p)
        idm = re.search(r"(?m)^- \*\*ID:\*\*\s*(thread-\d+)\s*$", text)
        if not idm:
            err("%s has no '- **ID:** thread-NNN' line" % r)
        elif idm.group(1) != m.group(1):
            err("%s: ID field %s does not match the filename" % (r, idm.group(1)))
        if m.group(1) in seen:
            err("duplicate thread id %s: %s and %s" % (m.group(1), seen[m.group(1)], r))
        seen[m.group(1)] = r
        sm = re.search(r"(?m)^- \*\*Stav:\*\*\s*(Aktívna|Otvorená|Uzavretá)\s*$", text)
        if not sm:
            err("%s has no valid '- **Stav:**' (exactly Aktívna / Otvorená / Uzavretá)" % r)
        tm = re.search(r"(?m)^- \*\*Téma:\*\*\s*(.+?)\s*$", text)
        if not tm:
            err("%s has no '- **Téma:**' line" % r)
        elif tm.group(1) not in THREAD_THEMES:
            warn("%s: theme '%s' is not one of the known themes (%s)" % (r, tm.group(1), "; ".join(THREAD_THEMES)))
        closed = bool(sm and sm.group(1) == "Uzavretá")
        need = "Výsledok" if closed else "Posledný známy stav"
        if not re.search(r"(?m)^- \*\*%s:\*\*\s*\S" % need, text):
            err("%s has no '- **%s:**' (required for status %s)" % (r, need, sm.group(1) if sm else "?"))
        for field in ("Priebeh", "Otvorené otázky", "Nevyriešené", "Zdroje"):
            pass
        if not re.search(r"(?m)^- \*\*Priebeh:\*\*", text):
            warn("%s has no '- **Priebeh:**' block" % r)
        if not re.search(r"(?m)^- \*\*(Otvorené otázky|Nevyriešené):\*\*", text):
            warn("%s has no open-questions block" % r)
        zm = re.search(r"(?m)^- \*\*Zdroje:\*\*\s*(.*)$", text)
        if not zm:
            err("%s has no '- **Zdroje:**' line" % r)
        else:
            body = re.sub(r"\[[^\]]*\]\([^)]*\)", "", zm.group(1))
            nums = set()
            for a, b2 in re.findall(r"(\d{3})(?:\s*–\s*(\d{3}))?", body):
                nums.update("%03d" % x for x in range(int(a), int(b2 or a) + 1))
            if not nums:
                err("%s: the Zdroje line lists no session numbers" % r)
            elif sessions_known:
                for n in sorted(nums - sessions_known):
                    err("%s: Zdroje cites session %s which does not exist" % (r, n))
        kib = len(text.encode("utf-8")) / 1024.0
        if kib > THREAD_MAX_KIB:
            err("%s is %.1f KiB (limit %.0f KiB): split off a sub-thread into its own file" % (r, kib, THREAD_MAX_KIB))
        elif kib > THREAD_WARN_KIB:
            warn("%s is %.1f KiB (over %.0f KiB): consider splitting off a sub-thread or shortening Priebeh" % (r, kib, THREAD_WARN_KIB))
        if re.search(r"\]\((?:\.\./)+0[12]-", text):
            err("%s links a source/corrected session; cite session numbers in Zdroje instead" % r)
    idx = ROOT / "06-campaign" / "INDEX.md"
    if not idx.exists():
        warn("06-campaign/INDEX.md missing - run `python scripts/build_indexes.py`")
    else:
        itext = read(idx)
        for p in sorted(d.glob("thread-*.md")):
            if p.name not in itext:
                warn("06-campaign/INDEX.md is stale: %s not listed - run `python scripts/build_indexes.py`" % p.name)


def _strip_link_noise(text: str) -> str:
    """Remove fenced code, link targets and link texts that are file names, so only prose is checked."""
    t = mask_fences(text)
    t = re.sub(r"\]\((?:[^()\s\n]|\([^()\n]*\))+\)", "](…)", t)
    return re.sub(r"\[[^\]\n]*\.md\]", "[…]", t)


def check_glossary():
    gl = ROOT / "00-project" / "glossary.md"
    if not gl.exists():
        return
    banned = {}
    for line in read(gl).splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if line.startswith("|") and len(cells) >= 2 and cells[0] not in ("Kanonický tvar", "---", ""):
            if set(cells[0]) <= set("-: "):
                continue
            for v in re.split(r"\s*,\s*", cells[1]):
                if v:
                    banned[v] = cells[0]
    if not banned:
        return
    for p in md_files(exclude_top=("00-project", "01-source-sessions", "02-corrected-sessions", "scripts")):
        if p.name == "INDEX.md":
            continue
        text = _strip_link_noise(read(p))
        for no, line in enumerate(text.split("\n"), 1):
            for v, canon in banned.items():
                if re.search(r"(?<!\w)%s(?!\w)" % re.escape(v), line):
                    warn("%s:%d uses '%s'; canonical form is '%s' (00-project/glossary.md)" % (rel(p), no, v, canon))


WORLD_LABELS = ("Potvrdené používateľom", "Potvrdené", "Tvrdenie", "Domnienka", "Neznáme", "Rozpor")


def check_world_labels():
    """Entries in locations/factions/lore/bestiary must start their **Stav:** with an evidence label (items.md is exempt)."""
    files = [("locations.md", "## "), ("factions.md", "## "), ("lore.md", "### ")] + [
        ("bestiary/%s.md" % name, "### ") for name in (
            "aberracie-a-tvory-prazdnoty", "demoni-a-diabli", "nemrtvi", "humanoidi",
            "konstrukty-a-ozivene-tvory", "podzemne-prisery", "ostatne-prisery"
        )
    ]
    for f, lvl in files:
        p = ROOT / "04-world" / f
        if not p.exists():
            continue
        text = mask_fences(read(p))
        for b in re.split(r"(?m)^(?=#{2,3}\s)", text):
            if not b.startswith(lvl):
                continue
            title = b.split("\n", 1)[0][len(lvl):].strip()
            m = re.search(r"\*\*Stav:\*\*\s*([^\n]+)", b)
            if not m:
                continue  # pointer/cross-reference entries have no evidence label
            if not any(m.group(1).strip().startswith(l) for l in WORLD_LABELS):
                warn("04-world/%s: entry '%s' - Stav does not start with an evidence label (%s)"
                     % (f, title, " / ".join(WORLD_LABELS)))


DATE_RE = re.compile(r"\d{1,2}\.\s?\d{1,2}\.\s?\d{4}")
USER_STMT = re.compile(r"(potvrd\w+|upresn\w+|doplnil|poskytol|výslovne potvrdil)\s+(?:to\s+)?používateľ\w*|používateľ\w*\s+(?:upresn\w+|potvrd\w+|doplni\w+|poskytol)|potvrden\w+\s+používateľ\w*|potvrdenia používateľa|používateľov\w+\s+upresnen\w+", re.I)


def check_user_statements():
    """Statements 'confirmed by the user' need a date (rules.md R3). Generic rule texts are skipped."""
    for p in md_files(exclude_top=("00-project", "01-source-sessions", "02-corrected-sessions", "scripts")):
        if p.name in ("INDEX.md", "party.md"):
            continue
        for no, line in enumerate(mask_fences(read(p)).split("\n"), 1):
            if USER_STMT.search(line) and not DATE_RE.search(line) and "sub>" not in line:
                warn("%s:%d statement from the user without a date (add 'DD. MM. YYYY'; see rules.md R3)" % (rel(p), no))


def check_line_endings():
    """Warn about CRLF in what Git stores (index), not in the Windows working tree.

    01-source-sessions is excluded from this warning: never change those files just to fix line endings.
    Falls back to the working tree when Git is not available.
    """
    bad, how = [], "index"
    try:
        out = subprocess.run(["git", "ls-files", "--eol"], cwd=ROOT, capture_output=True, text=True, timeout=30)
        if out.returncode != 0:
            raise OSError(out.stderr)
        for line in out.stdout.splitlines():
            meta, _, path = line.partition("\t")
            if path.endswith(".md") and not path.startswith("01-source-sessions/") \
                    and re.match(r"i/(crlf|mixed)\b", meta.strip()):
                bad.append(path)
    except (OSError, subprocess.SubprocessError):
        how = "working tree"
        bad = [rel(p) for p in md_files(exclude_top=("01-source-sessions",)) if b"\r\n" in p.read_bytes()]
    if bad:
        warn("%d Markdown files have CRLF line endings in the %s (outside 01-source-sessions), e.g. %s. "
             "Fix once: commit .gitattributes, then `git add --renormalize .` in a separate commit"
             % (len(bad), how, ", ".join(bad[:3])))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--write-manifest", action="store_true",
                    help="store the hashes of the current 01-source-sessions (after YOUR approved edits)")
    ap.add_argument("--manifest-diff", action="store_true",
                    help="only list which source files differ from the manifest; writes nothing")
    ap.add_argument("--git-base", metavar="REF")
    a = ap.parse_args()
    if a.manifest_diff:
        _cur, saved, changed, added, removed = manifest_diff()
        print("changed: %d, new: %d, removed: %d" % (len(changed), len(added), len(removed)))
        for tag, names in (("changed", changed), ("new", added), ("removed", removed)):
            for n in names:
                print("  %-8s %s" % (tag, n))
        return 1 if (changed or removed) else 0
    if a.write_manifest:
        check_manifest(True)
        return 0
    check_links()
    check_source_links()
    check_sessions()
    check_manifest(False)
    if a.git_base:
        check_git_base(a.git_base)
    check_npcs()
    check_timeline()
    check_short_timeline()
    check_new_sessions()
    check_world_sources()
    check_threads()
    check_glossary()
    check_user_statements()
    check_line_endings()
    for m in warnings:
        print("WARNING  " + m)
    for m in errors:
        print("ERROR    " + m)
    print("\nvalidate: %d error(s), %d warning(s)" % (len(errors), len(warnings)))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
