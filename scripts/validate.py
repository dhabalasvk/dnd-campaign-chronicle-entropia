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
DATE_FILE_RE = re.compile(r"^\d{3,4}-[a-z]+-\d{1,2}\.md$")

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


def check_source_links():
    """Evidence links must point to 01-source-sessions, not to corrected copies."""
    for p in md_files(exclude_top=("00-project", "01-source-sessions", "02-corrected-sessions")):
        for no, target in links(read(p)):
            if "02-corrected-sessions/" in urllib.parse.unquote(target):
                err("%s:%d source reference points to a corrected copy: %s" % (rel(p), no, target))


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


def check_npcs():
    chars = ROOT / "03-characters"
    reg = chars / "README.md"
    files = {}
    for cat in ("major", "important", "minor"):
        for p in sorted((chars / cat).glob("*.md")) if (chars / cat).exists() else []:
            m = NPC_FILE_RE.match(p.name)
            if not m:
                warn("%s does not match npc-NNN-slug.md" % rel(p))
                continue
            npc_id = m.group(1)
            if npc_id in files:
                err("duplicate NPC id %s: %s and %s" % (npc_id, rel(files[npc_id][0]), rel(p)))
            files[npc_id] = (p, cat)
            text = read(p)
            idm = re.search(r"\*\*ID:\*\*\s*(npc-\d+)", text)
            catm = re.search(r"\*\*Kategória:\*\*\s*(major|important|minor)", text, re.I)
            if not idm:
                warn("%s has no **ID:** field" % rel(p))
            elif idm.group(1) != npc_id:
                err("%s: ID field %s does not match filename" % (rel(p), idm.group(1)))
            if catm and catm.group(1).lower() != cat:
                err("%s: category %s does not match folder %s/" % (rel(p), catm.group(1), cat))
            if "01-source-sessions/" not in text:
                warn("%s has no link to a source session" % rel(p))
            if "## Postoj k družine" not in text:
                warn("%s has no 'Postoj k družine' section" % rel(p))
    if not reg.exists():
        err("03-characters/README.md (register) missing")
        return
    rtext = read(reg)
    reg_ids = set(re.findall(r"\bnpc-\d{3,}\b", rtext))
    for npc_id, (p, cat) in files.items():
        if npc_id not in reg_ids:
            err("%s is not in the NPC register" % rel(p))
        elif ("%s/%s" % (cat, p.name)) not in urllib.parse.unquote(rtext):
            warn("register does not link %s/%s (category or path may be out of sync)" % (cat, p.name))
    for npc_id in sorted(reg_ids - set(files)):
        warn("register mentions %s but no profile file exists" % npc_id)
    for pname in ("gorim", "kalten", "tristan"):
        if re.search(r"npc-\d+-%s\b" % pname, rtext, re.I):
            err("player character %s appears in the NPC register" % pname)
    if files:
        nums = sorted(int(i.split("-")[1]) for i in files)
        gaps = sorted(set(range(1, nums[-1] + 1)) - set(nums))
        if gaps:
            warn("NPC id gaps (fine if ids were retired): %s" % ", ".join("npc-%03d" % g for g in gaps))


def check_timeline():
    tl = ROOT / "05-timeline"
    idx = tl / "timeline.md"
    dates = tl / "dates"
    if not dates.exists():
        return
    names = sorted(p.name for p in dates.glob("*.md"))
    itext = urllib.parse.unquote(read(idx)) if idx.exists() else ""
    if not idx.exists():
        err("05-timeline/timeline.md missing")
    for n in names:
        if n != "unknown.md" and not DATE_FILE_RE.match(n):
            warn("05-timeline/dates/%s does not look like YYYY-month-DD.md" % n)
        if idx.exists() and n not in itext:
            err("timeline index does not link 05-timeline/dates/%s" % n)
        text = read(dates / n)
        if "01-source-sessions/" not in text:
            warn("05-timeline/dates/%s has no source-session link" % n)
        if "02-corrected-sessions/" in text:
            err("05-timeline/dates/%s links a corrected copy" % n)
        if re.search(r"\]\((?:\.\./)?(?:03-characters|04-world|01-source-sessions)/", text):
            err("05-timeline/dates/%s uses a link without the required ../../ prefix" % n)
    for m in re.finditer(r"dates/([\w\-.]+\.md)", itext):
        if m.group(1) not in names:
            err("timeline index links missing date file %s" % m.group(1))


def check_world_sources():
    skip_titles = {"súvisiace záznamy", "zdroje", "súvisiace"}
    for f in ("locations", "factions", "items", "lore", "hlbina"):
        p = ROOT / "04-world" / ("%s.md" % f)
        if not p.exists():
            continue
        text = mask_fences(read(p))
        if f == "hlbina":
            # thematic profile: sections may share sources; require at least some source links in the file
            if "01-source-sessions/" not in text:
                warn("04-world/hlbina.md has no source-session link at all")
            continue
        for b in re.split(r"(?m)^(?=##\s)", text):
            if not b.startswith("## "):
                continue
            title = b.split("\n", 1)[0][3:].strip()
            if title.lower() in skip_titles:
                continue
            if "01-source-sessions/" not in b:
                warn("04-world/%s.md: entry '%s' has no source-session link" % (f, title))
    hl = ROOT / "04-world" / "hlbina.md"
    if hl.exists() and re.search(r"(?m)^\s*[-*]?\s*\**\d{1,2}\.\s?\d{1,2}\.\s?\d{4}", read(hl)):
        warn("04-world/hlbina.md contains lines that look like dated events (hlbina must be non-chronological)")


def check_threads():
    d = ROOT / "06-campaign" / "threads"
    if not d.exists():
        return
    seen = {}
    for p in sorted(d.glob("*.md")):
        m = re.match(r"^(thread-(\d{3,}))-.+\.md$", p.name)
        if not m:
            warn("%s does not match thread-NNN-slug.md" % rel(p))
            continue
        text = read(p)
        idm = re.search(r"\*\*ID:\*\*\s*(thread-\d+)", text)
        if not idm:
            err("%s has no '- **ID:** thread-NNN' line" % rel(p))
        elif idm.group(1) != m.group(1):
            err("%s: ID field %s does not match the filename" % (rel(p), idm.group(1)))
        if m.group(1) in seen:
            err("duplicate thread id %s: %s and %s" % (m.group(1), seen[m.group(1)], rel(p)))
        seen[m.group(1)] = rel(p)
        if not re.search(r"\*\*Stav:\*\*\s*(Aktívn|Otvoren|Uzavret)", text):
            err("%s has no valid '- **Stav:**' (Aktívna / Otvorená / Uzavretá)" % rel(p))
        if "01-source-sessions/" not in text:
            warn("%s has no source-session link" % rel(p))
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
    """Entries in locations/factions/lore must start their **Stav:** with an evidence label (items.md is exempt)."""
    for f, lvl in (("locations", "## "), ("factions", "## "), ("lore", "### ")):
        p = ROOT / "04-world" / ("%s.md" % f)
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
                warn("04-world/%s.md: entry '%s' - Stav does not start with an evidence label (%s)"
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
    check_world_sources()
    check_threads()
    check_glossary()
    check_world_labels()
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
