"""Shared helpers for the Entropia repository scripts (stdlib only, Python 3.9+)."""
from __future__ import annotations

import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", ".idea", "node_modules", "venv", ".venv", "__pycache__"}
SESSION_RE = re.compile(r"^(\d{3})-(\d{2})\.(\d{2})\.(\d{4})-(.+)\.md$")
SESSION_REF_RE = re.compile(r"\b(\d{3})-\d{2}\.\d{2}\.\d{4}-")


def read(path: Path) -> str:
    """Read UTF-8 text; universal newlines turn CRLF into LF."""
    return path.read_text(encoding="utf-8")


def sha256_normalized(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def md_files(exclude_top=()):
    for p in sorted(ROOT.rglob("*.md")):
        rel = p.relative_to(ROOT)
        if any(part in SKIP_DIRS for part in rel.parts):
            continue
        if rel.parts[0] in exclude_top:
            continue
        yield p


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def mask_fences(text: str) -> str:
    """Blank out fenced code blocks, keeping line numbers."""
    out, fence = [], False
    for line in text.split("\n"):
        if line.strip().startswith(("```", "~~~")):
            fence = not fence
            out.append("")
        else:
            out.append("" if fence else line)
    return "\n".join(out)


def mask_inline(text: str) -> str:
    return re.sub(r"`[^`\n]*`", lambda m: " " * len(m.group(0)), text)


LINK_RE = re.compile(
    r"!?\[[^\]]*\]\(\s*(<[^>]+>|(?:[^()\s]|\([^()]*\))+)(?:\s+\"[^\"]*\")?\s*\)"
)


def links(text: str):
    """Yield (line_no, target) for Markdown links outside code."""
    masked = mask_inline(mask_fences(text))
    for no, line in enumerate(masked.split("\n"), 1):
        for m in LINK_RE.finditer(line):
            t = m.group(1)
            if t.startswith("<") and t.endswith(">"):
                t = t[1:-1]
            yield no, t


def headings(text: str):
    """Return [(level, title, line_no)] outside fenced code."""
    res = []
    for no, line in enumerate(mask_fences(text).split("\n"), 1):
        m = re.match(r"^(#{1,6})\s+(.+?)\s*#*\s*$", line)
        if m:
            res.append((len(m.group(1)), m.group(2).strip(), no))
    return res


def slugify(title: str) -> str:
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", title)
    t = re.sub(r"[*`~]", "", t).strip().lower()
    t = re.sub(r"[^\w\- ]", "", t)
    return t.replace(" ", "-")


def anchors(text: str) -> set:
    seen, res = {}, set()
    for _lvl, title, _no in headings(text):
        s = slugify(title)
        n = seen.get(s, 0)
        seen[s] = n + 1
        res.add(s if n == 0 else "%s-%d" % (s, n))
    return res


STATUS_WORD = re.compile(r"(Aktívn\w*|Otvoren\w*|Uzavret\w*)", re.I)
STATUS_FIELD = re.compile(r"Stav[^:\n]{0,20}:\**\s*(Aktívn\w*|Otvoren\w*|Uzavret\w*)", re.I)


def norm_status(word: str) -> str:
    w = word.lower()
    if w.startswith("aktívn"):
        return "Aktívna"
    if w.startswith("otvoren"):
        return "Otvorená"
    return "Uzavretá"


def parse_threads(text: str):
    """Detect threads in active-threads.md.

    A thread is a heading whose own text (up to 12 lines, until the next heading)
    names a status, or a direct child of a section heading such as 'Uzavreté línie'.
    Returns list of dicts: title, level, start, end, status, last_session.
    """
    lines = text.split("\n")
    hs = headings(text)
    threads = []
    for i, (lvl, title, start) in enumerate(hs):
        nxt_any = hs[i + 1][2] - 1 if i + 1 < len(hs) else len(lines)
        end = len(lines)
        for lv2, _t2, s2 in hs[i + 1:]:
            if lv2 <= lvl:
                end = s2 - 1
                break
        has_child = i + 1 < len(hs) and hs[i + 1][0] > lvl
        parent = None
        for lv0, t0, s0 in reversed(hs[:i]):
            if lv0 < lvl:
                parent = (lv0, t0)
                break
        own = "\n".join(lines[start: min(nxt_any, start + 12)])
        is_section = bool(STATUS_WORD.search(title)) and has_child
        if is_section or lvl == 1:
            continue
        m = STATUS_FIELD.search(own) or STATUS_WORD.search(own)
        status = norm_status(m.group(1)) if m else None
        if status is None and parent and STATUS_WORD.search(parent[1]) and lvl == parent[0] + 1:
            status = norm_status(STATUS_WORD.search(parent[1]).group(1))
        if status is None:
            continue
        block = "\n".join(lines[start - 1: end])
        nums = [int(x) for x in SESSION_REF_RE.findall(block)]
        threads.append({"title": title, "level": lvl, "start": start, "end": end,
                        "status": status, "last_session": max(nums) if nums else None})
    return threads
