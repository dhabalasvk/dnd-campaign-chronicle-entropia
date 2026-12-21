#!/usr/bin/env python3
"""build_site.py - builds a static website (folder `_site/`) from the published parts of the chronicle.

    python scripts/build_site.py                 # build into _site/
    python scripts/build_site.py --out public    # another output folder
    python scripts/build_site.py --strict        # exit 1 on broken links or unknown anchors

Published: 02-corrected-sessions, 03-characters, 04-world, 05-timeline, 06-campaign, 07-media + site/home.md.
Never published: 00-project, 01-source-sessions, scripts, .agents, .github. Links to unpublished files are shown as plain text.

Stdlib only (Python 3.9+): a small Markdown converter for the subset used in this repository, relative links,
a left navigation tree (JavaScript), client-side search over all pages (index loaded on first use), light/dark theme.
"""
from __future__ import annotations

import argparse
import datetime
import fnmatch
import html
import html.entities
import json
import os
import posixpath
import re
import shutil
import sys
import urllib.parse
from urllib.parse import quote
from pathlib import Path

SOUNDCLOUD_DEFAULT_VOLUME = 25  # Počiatočná hlasitosť všetkých SoundCloud prehrávačov (0–100 %).

ROOT = Path(__file__).resolve().parent.parent
DEFAULTS = {
    "title": "Kronika Entropia",
    "subtitle": "D&D kampaň očami družiny: postavy, svet, časová os a dejové línie",
    "language": "sk",
    "include": ["02-corrected-sessions", "03-characters", "04-world", "05-timeline", "06-campaign", "07-media", "08-combat-chronology"],
    "exclude_files": ["03-characters/TEMPLATE.md", "04-world/INDEX.md", "06-campaign/INDEX.md"],
    "strip_sections": {"03-characters/README.md": ["Pravidlá registra"],
                       "05-timeline/timeline.md": ["Pravidlá"]},
    "dir_redirects": {"06-campaign/threads": "06-campaign/README.md", "05-timeline/dates": "05-timeline/timeline.md"},
    "noindex": True,
    "session_list_format": "{num} – {title}",
    "session_heading_format": "Sedenie {num} – {title}",
    "drop_paragraphs_containing": ["build_indexes.py", "scripts/", "grep"],
    "footer": "Kronika vychádza zo zápisov hráčov; tvrdenia postáv sú označené ako tvrdenia.",
}


def load_config():
    cfg = dict(DEFAULTS)
    p = ROOT / "site" / "site.json"
    if p.exists():
        cfg.update(json.loads(p.read_text(encoding="utf-8")))
    return cfg


# ------------------------------------------------------------------------------------------ helpers
def slugify(title: str) -> str:
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", title)
    t = re.sub(r"[*`~]", "", t).strip().lower()
    t = re.sub(r"[^\w\- ]", "", t)
    return t.replace(" ", "-")


def plain(s: str) -> str:
    s = re.sub(r"\[([^\]]*)\]\((?:[^()\s]|\([^()]*\))*\)", r"\1", s)
    s = re.sub(r"</?[a-zA-Z][^>]*>", "", s)
    return re.sub(r"[*`]", "", s).strip()


def read(p: Path) -> str:
    return p.read_bytes().decode("utf-8").replace("\r\n", "\n")


def fold(s: str) -> str:
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")


DATE_PARA = re.compile(r"^[^\W\d_]+(?: [^\W\d_]+)*(?: \d{1,2}(?:st|nd|rd|th))?, \d{4} DR(?: \([^)]*\))?$")
LABELED = re.compile(r"^\*\*([^*]+?):\*\*\s*(.*)$", re.S)
SRC_LINE = re.compile(r"^\s*<sub>Zdroj:")
INDENT_START = re.compile(r"^(?:\s*(?:&nbsp;|&ensp;|&emsp;|&#160;|&#xA0;|&#8194;|&#8195;)|[\u00a0\u2002\u2003])", re.I)


# ------------------------------------------------------------------------------------------ pages
class Page:
    def __init__(self, src, out, text):
        self.src, self.out, self.text = src, out, text   # src: repo-relative posix path or None (generated)
        self.title = ""
        self.html = ""
        self.headings = []      # (level, text, id)
        self.ids = set()
        self.section = ""
        self.plain_text = ""
        self.kind = ""          # session / npc / thread / world / date / other
        self.meta = {}


class Site:
    def __init__(self, cfg, out_dir):
        self.cfg, self.out_dir = cfg, out_dir
        self.pages = {}            # src -> Page
        self.by_out = {}
        self.warnings = []
        self.errors = []
        self.anchor_checks = []
        self.notes = []

    # ---------------------------------------------------------------- link resolution
    def href(self, cur: Page, url: str):
        """Return (href, external, ok)."""
        if re.match(r"^[a-z][a-z0-9+.-]*:", url, re.I) or url.startswith("//"):
            return url, True, True
        path, _, frag = url.partition("#")
        path = urllib.parse.unquote(path)
        frag = urllib.parse.unquote(frag)
        if not path:
            tgt = cur
        else:
            base = posixpath.dirname(cur.src) if cur.src else ""
            norm = posixpath.normpath(posixpath.join(base, path))
            red = self.cfg.get("dir_redirects", {}).get(norm.rstrip("/"))
            if red and red in self.pages:
                norm = red
            elif path.endswith("/") or (norm + "/index.md") in self.pages:
                norm = norm.rstrip("/") + "/README.md"
            tgt = self.pages.get(norm)
            if tgt is None:
                return None, False, False
        rel = quote(posixpath.relpath(tgt.out, posixpath.dirname(cur.out) or "."), safe="/.-_~()")
        if frag:
            self.anchor_checks.append((cur, tgt, frag))
            return rel + "#" + quote(frag, safe="-._~"), False, True
        return rel, False, True

    # ---------------------------------------------------------------- inline
    def inline(self, s: str, cur: Page) -> str:
        store = []

        def keep(h):
            store.append(h)
            return "\x00%d\x00" % (len(store) - 1)

        s = re.sub(r"\\([\\`*_{}\[\]()#+\-.!|~<>])", lambda m: keep(html.escape(m.group(1), quote=False)), s)
        s = re.sub(r"(`+)(.+?)\1", lambda m: keep("<code>%s</code>" % html.escape(m.group(2).strip(), quote=False)), s)
        out, i = [], 0
        while i < len(s):
            if s[i] == "[":
                j, depth = i + 1, 1
                while j < len(s) and depth:
                    depth += (s[j] == "[") - (s[j] == "]")
                    j += 1
                if depth == 0 and j < len(s) and s[j] == "(":
                    k, d2 = j + 1, 1
                    while k < len(s) and d2:
                        d2 += (s[k] == "(") - (s[k] == ")")
                        k += 1
                    if d2 == 0:
                        label, target = s[i + 1:j - 1], s[j + 1:k - 1].strip()
                        target = re.sub(r'\s+"[^"]*"$', "", target).strip("<>")
                        inner = self.inline(label, cur)
                        href, ext, ok = self.href(cur, target)
                        if ok and ext:
                            out.append(keep('<a href="%s" target="_blank" rel="noopener">%s</a>' % (html.escape(href), inner)))
                        elif ok:
                            out.append(keep('<a href="%s">%s</a>' % (html.escape(href), inner)))
                        else:
                            self.warnings.append("%s: link to an unpublished or missing file shown as text: %s" % (cur.src or cur.out, target))
                            out.append(keep('<span class="nolink">%s</span>' % inner))
                        i = k
                        continue
            out.append(s[i])
            i += 1
        s = "".join(out)
        s = html.escape(s, quote=False)
        # HTML entities written in the Markdown (e.g. &nbsp; used for indentation) stay entities
        s = re.sub(r"&amp;(#\d{1,6};|#[xX][0-9a-fA-F]{1,6};|[A-Za-z][A-Za-z0-9]{1,31};)",
                   lambda m: "&" + m.group(1) if (m.group(1)[0] == "#" or m.group(1) in html.entities.html5) else m.group(0), s)
        s = re.sub(r"&lt;(/?)(sub|sup|b|i|em|strong)&gt;", r"<\1\2>", s)
        s = re.sub(r"&lt;br\s*/?&gt;", "<br>", s)
        s = re.sub(r"\*\*(?=\S)(.+?)(?<=\S)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"(?<![*\w])\*(?=[^\s*])(.+?)(?<=[^\s*])\*(?![*\w])", r"<em>\1</em>", s)
        while True:
            n = re.sub(r"\x00(\d+)\x00", lambda m: store[int(m.group(1))], s)
            if n == s:
                break
            s = n
        return s

    # ---------------------------------------------------------------- blocks
    def blocks(self, lines, cur: Page):
        out = []
        i, n = 0, len(lines)
        while i < n:
            line = lines[i]
            if not line.strip():
                i += 1
                continue
            m = re.match(r"^\s*(```+|~~~+)\s*(\S*)", line)
            if m:
                fence, j, code = m.group(1), i + 1, []
                while j < n and not lines[j].strip().startswith(fence):
                    code.append(lines[j])
                    j += 1
                out.append(("code", "\n".join(code)))
                i = j + 1
                continue
            if re.match(r"^\s*<!--.*-->\s*$", line):
                i += 1
                continue
            m = re.match(r"^:::soundcloud\s+(https://\S+)\s*$", line)
            if m:
                embed_url = m.group(1)
                parsed = urllib.parse.urlsplit(embed_url)
                track_url = urllib.parse.parse_qs(parsed.query).get("url", [""])[0]
                track = urllib.parse.urlsplit(track_url)
                valid = (parsed.scheme == "https" and parsed.netloc == "w.soundcloud.com" and parsed.path == "/player/"
                         and track.scheme == "https" and track.netloc == "api.soundcloud.com" and track.path.startswith("/tracks/")
                         and not parsed.username and not parsed.password)
                if valid:
                    out.append(("soundcloud", embed_url))
                else:
                    self.warnings.append("%s: rejected invalid SoundCloud embed URL" % (cur.src or cur.out))
                    out.append(("p", "SoundCloud embed URL is invalid."))
                i += 1
                continue
            if re.match(r"^:::lyrics\s*$", line):
                lyrics, j = [], i + 1
                while j < n and lines[j].strip() != ":::":
                    lyrics.append(lines[j])
                    j += 1
                if j == n:
                    self.warnings.append("%s: unterminated lyrics block" % (cur.src or cur.out))
                    i = n
                else:
                    i = j + 1
                if not any(part.strip() for part in lyrics):
                    self.warnings.append("%s: empty lyrics block" % (cur.src or cur.out))
                out.append(("lyrics", self.blocks(lyrics, cur)))
                continue
            m = re.match(r"^(#{1,6})\s+(.*?)\s*#*\s*$", line)
            if m:
                out.append(("h", len(m.group(1)), m.group(2)))
                i += 1
                continue
            if re.match(r"^\s{0,3}([-*_])(\s*\1){2,}\s*$", line):
                out.append(("hr",))
                i += 1
                continue
            if SRC_LINE.match(line):
                out.append(("src", line.strip()))
                i += 1
                continue
            if "|" in line and i + 1 < n and re.match(r"^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$", lines[i + 1]):
                rows, j = [line], i + 2
                while j < n and "|" in lines[j] and lines[j].strip():
                    rows.append(lines[j])
                    j += 1
                out.append(("table", rows))
                i = j
                continue
            if line.startswith(">"):
                q, j = [], i
                while j < n and lines[j].startswith(">"):
                    q.append(re.sub(r"^>\s?", "", lines[j]))
                    j += 1
                out.append(("quote", q))
                i = j
                continue
            m = re.match(r"^(\s*)([-*+]|\d+[.)])\s+(.*)$", line)
            if m:
                items, j = [], i
                base = len(m.group(1))
                ordered = m.group(2)[0].isdigit()
                while j < n:
                    mm = re.match(r"^(\s*)([-*+]|\d+[.)])\s+(.*)$", lines[j])
                    if not (mm and len(mm.group(1)) == base):
                        break
                    off = len(mm.group(1)) + len(mm.group(2)) + 1
                    body = [mm.group(3)]
                    j += 1
                    while j < n:
                        l2 = lines[j]
                        if SRC_LINE.match(l2):
                            break
                        if not l2.strip():
                            k = j
                            while k < n and not lines[k].strip():
                                k += 1
                            if k < n and len(lines[k]) - len(lines[k].lstrip()) > base and not SRC_LINE.match(lines[k]):
                                body.append("")
                                j += 1
                                continue
                            break
                        ind = len(l2) - len(l2.lstrip())
                        if ind > base:
                            body.append(l2[min(ind, off):] if ind >= off else l2.lstrip())
                            j += 1
                            continue
                        break
                    items.append(body)
                    while j < n and not lines[j].strip() and j + 1 < n and re.match(r"^(\s*)([-*+]|\d+[.)])\s+", lines[j + 1]) \
                            and len(re.match(r"^(\s*)", lines[j + 1]).group(1)) == base:
                        j += 1
                    if j < n and not lines[j].strip():
                        break
                out.append(("list", ordered, [self.blocks(b, cur) for b in items]))
                i = j
                continue
            para, j = [], i
            while j < n and lines[j].strip() and not re.match(r"^(#{1,6})\s", lines[j]) and not SRC_LINE.match(lines[j]) \
                    and not re.match(r"^\s*([-*+]|\d+[.)])\s+", lines[j]) and not lines[j].startswith(">") \
                    and not re.match(r"^\s*(```|~~~)", lines[j]) and (j == i or not INDENT_START.match(lines[j])):
                para.append(lines[j].strip(" \t"))
                j += 1
            if not para:
                para, j = [line.strip(" \t")], i + 1
            out.append(("p", " ".join(para)))
            i = j
        return out

    def render(self, nodes, cur: Page, top=False):
        h = []
        soundcloud_index = 0
        for nd in nodes:
            t = nd[0]
            if t == "p":
                txt = nd[1]
                if DATE_PARA.match(txt.replace("*", "").strip()):
                    h.append('<p class="dateline">%s</p>' % self.inline(txt.replace("**", ""), cur))
                else:
                    h.append("<p>%s</p>" % self.inline(txt, cur))
            elif t == "h":
                lvl, txt = nd[1], nd[2]
                base = slugify(txt)
                sid, k = base, 0
                while sid in cur.ids:
                    k += 1
                    sid = "%s-%d" % (base, k)
                cur.ids.add(sid)
                cur.headings.append((lvl, plain(txt), sid))
                h.append('<h%d id="%s">%s<a class="anchor" href="#%s" aria-label="odkaz na sekciu">#</a></h%d>' % (lvl, html.escape(sid), self.inline(txt, cur), html.escape(sid), lvl))
            elif t == "soundcloud":
                soundcloud_index += 1
                src = html.escape(nd[1], quote=True)
                player_id = "soundcloud-player-%d" % soundcloud_index
                control_id = "soundcloud-volume-%d" % soundcloud_index
                h.append('<div class="soundcloud"><iframe id="%s" src="%s" title="SoundCloud audio player" width="100%%" height="166" scrolling="no" frameborder="0" loading="lazy" allow="autoplay; encrypted-media" referrerpolicy="strict-origin-when-cross-origin"></iframe><div class="soundcloud-controls"><label for="%s">Hlasitosť</label><input id="%s" class="soundcloud-volume" type="range" min="0" max="100" value="%d" step="1"><output for="%s">%d%%</output></div></div>' % (player_id, src, control_id, control_id, SOUNDCLOUD_DEFAULT_VOLUME, control_id, SOUNDCLOUD_DEFAULT_VOLUME))
            elif t == "lyrics":
                h.append('<details class="song-lyrics"><summary>Zobraziť text skladby</summary><div class="song-lyrics-content">%s</div></details>' % self.render(nd[1], cur))
            elif t == "src":
                inner = re.sub(r"^<sub>(.*)</sub>$", r"\1", nd[1])
                fmt = self.cfg["session_list_format"]
                inner = re.sub(r"\[Sedenie (\d{3}) – ([^\]]*)\]", lambda m: "[" + fmt.format(num=m.group(1), title=m.group(2)) + "]", inner)
                h.append('<p class="src">%s</p>' % self.inline(inner, cur))
            elif t == "list":
                h.append(self.render_list(nd, cur))
            elif t == "table":
                rows = [self.cells(r) for r in nd[1] if r.strip()]
                head, body = rows[0], rows[1:]
                x = ['<div class="tablewrap"><table><thead><tr>']
                x += ["<th>%s</th>" % self.inline(c, cur) for c in head]
                x.append("</tr></thead><tbody>")
                for r in body:
                    x.append("<tr>" + "".join("<td>%s</td>" % self.inline(c, cur) for c in r) + "</tr>")
                x.append("</tbody></table></div>")
                h.append("".join(x))
            elif t == "quote":
                h.append("<blockquote>%s</blockquote>" % self.render(self.blocks(nd[1], cur), cur))
            elif t == "code":
                h.append("<pre><code>%s</code></pre>" % html.escape(nd[1], quote=False))
            elif t == "hr":
                h.append("<hr>")
        return "\n".join(h)

    @staticmethod
    def cells(row: str):
        row = row.strip()
        if row.startswith("|"):
            row = row[1:]
        if row.endswith("|") and not row.endswith("\\|"):
            row = row[:-1]
        return [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", row)]

    def render_item(self, blocks, cur):
        if len(blocks) == 1 and blocks[0][0] == "p":
            return self.inline(blocks[0][1], cur)
        parts = []
        for k, b in enumerate(blocks):
            r = self.render([b], cur)
            if k == 0 and b[0] == "p":
                r = self.inline(b[1], cur)
            parts.append(r)
        return "".join(parts)

    def render_list(self, nd, cur):
        ordered, items = nd[1], nd[2]
        # labelled fields (- **Label:** value) -> field layout
        lab = []
        for blocks in items:
            first = blocks[0][1] if blocks and blocks[0][0] == "p" else ""
            m = LABELED.match(first)
            lab.append(m)
        if len(items) >= 2 and all(lab) and not ordered:
            x = ['<div class="fields">']
            for m, blocks in zip(lab, items):
                rest = [("p", m.group(2))] + blocks[1:] if m.group(2).strip() else blocks[1:]
                body = self.render_item(rest, cur) if rest else ""
                x.append('<div class="field"><div class="fl">%s</div><div class="fv">%s</div></div>' % (self.inline(m.group(1), cur), body))
            x.append("</div>")
            return "".join(x)
        tag = "ol" if ordered else "ul"
        return "<%s>%s</%s>" % (tag, "".join("<li>%s</li>" % self.render_item(b, cur) for b in items), tag)


# ------------------------------------------------------------------------------------------ build
def collect(site: Site):
    cfg = site.cfg
    for inc in cfg["include"]:
        base = ROOT / inc
        if not base.exists():
            continue
        for p in sorted(base.rglob("*.md")):
            rel = p.relative_to(ROOT).as_posix()
            if rel in cfg["exclude_files"]:
                continue
            out = rel[:-3] + ".html"
            if p.name == "README.md":
                out = posixpath.join(posixpath.dirname(rel), "index.html")
            pg = Page(rel, out, read(p))
            site.pages[rel] = pg
    home = ROOT / "site" / "home.md"
    hp = Page("site/home.md", "index.html", read(home) if home.exists() else "# %s\n\n%s\n" % (cfg["title"], cfg["subtitle"]))
    site.pages["site/home.md"] = hp
    # generated overview of the world files
    world = [pg for pg in site.pages.values() if pg.src.startswith("04-world/")]
    if world:
        order = ["hlbina.md", "hlbina/sprava.md", "hlbina/skupiny.md", "hlbina/miesta.md",
                 "hlbina/pod-mestom.md", "locations.md", "factions.md", "items.md", "lore.md"]
        desc = {
            "hlbina.md": "Rozcestník mesta a prehľad jeho kľúčových udalostí",
            "hlbina/sprava.md": "Správa, spoločnosť, obrana, pravidlá mágie, minulosť mesta a Kráčajúce sochy",
            "hlbina/skupiny.md": "Skupiny a organizácie pôsobiace v Hlbine",
            "hlbina/miesta.md": "Mestské budovy, štvrte, chrámy, hostince a ďalšie lokality",
            "hlbina/pod-mestom.md": "Stoky, Hlbinská hora, podmorské tunely, Chrám Lolth a Podhorie",
            "locations.md": "Miesta mimo Hlbiny", "factions.md": "Skupiny mimo Hlbiny",
            "items.md": "Významné predmety", "lore.md": "Svet, božstvá, Entropia, mágia, tvory a hrozby"
        }
        lines = ["# Svet", "", "Prehľad sveta kampane. Hlbina má vlastný rozcestník a štyri tematické stránky.", ""]
        for k in order:
            pg = site.pages.get("04-world/" + k)
            if not pg:
                continue
            heads = [ln for ln in pg.text.split("\n") if ln.startswith("## ")]
            ttl = pg.text.split("\n")[0].lstrip("# ").strip()
            lines.append("## [%s](%s)" % (ttl, k))
            lines.append("")
            lines.append(desc.get(k, ""))
            lines.append("")
            for hd in heads[:14]:
                t = hd[3:].strip()
                lines.append("- [%s](%s#%s)" % (re.sub(r"[\[\]]", "", t), k, slugify(t)))
            lines.append("")
        gp = Page("04-world/README.md", "04-world/index.html", "\n".join(lines))
        site.pages["04-world/README.md"] = gp
    for pg in site.pages.values():
        site.by_out[pg.out] = pg


def classify(pg: Page):
    s = pg.src
    if s.startswith("02-corrected-sessions/"):
        pg.kind, pg.section = "session", "Zápisy zo sedení"
    elif s.startswith("03-characters/npc/"):
        pg.kind, pg.section = "npc", "Postavy"
    elif s.startswith("03-characters/"):
        pg.kind, pg.section = "other", "Postavy" if not s.endswith("party.md") else "Družina"
    elif s.startswith("04-world/"):
        pg.kind, pg.section = "world", "Svet"
    elif s == "05-timeline/SESSIONS.md":
        pg.kind, pg.section = "other", "Zápisy zo sedení"
    elif s.startswith("05-timeline/dates/"):
        pg.kind, pg.section = "date", "Časová os"
    elif s.startswith("05-timeline/"):
        pg.kind, pg.section = "other", "Časová os"
    elif s.startswith("06-campaign/threads/"):
        pg.kind, pg.section = "thread", "Dejové línie"
    elif s.startswith("06-campaign/"):
        pg.kind, pg.section = "other", "Dejové línie"
    elif s.startswith("08-combat-chronology/"):
        pg.kind, pg.section = "other", "Chronológia súbojov"
    else:
        pg.kind, pg.section = "home", "Domov"


def session_titles(site: Site):
    titles = {}
    sp = site.pages.get("05-timeline/SESSIONS.md")
    if sp:
        for m in re.finditer(r"(?m)^\| (\d{3}) \| \[([^\]]*)\]", sp.text):
            titles[m.group(1)] = m.group(2)
    return titles


def prepare(site: Site):
    cfg = site.cfg
    titles = session_titles(site)
    for pg in site.pages.values():
        classify(pg)
        text = pg.text
        lines = text.split("\n")
        # strip sections
        strip = cfg["strip_sections"].get(pg.src, [])
        if strip:
            keep, skipping = [], False
            for l in lines:
                m = re.match(r"^(#{1,6})\s+(.*)$", l)
                if m:
                    skipping = m.group(2).strip() in strip
                if not skipping:
                    keep.append(l)
            lines = keep
        # drop maintenance paragraphs
        text = "\n".join(lines)
        paras = re.split(r"\n\s*\n", text)
        paras = [p for p in paras if not (any(k in p for k in cfg["drop_paragraphs_containing"]) and not p.lstrip().startswith("#")
                                          and "|" not in p[:3] and not p.lstrip().startswith(("-", "*", "<sub>")))]
        text = "\n\n".join(paras)
        # internal-only references (paths of the working repository, name glossary) and links to the unpublished originals
        text = re.sub(r"\s*\((?:pozri|viď) `?00-project/[^)]*\)", "", text)
        text = re.sub(r"\s*\(pozri \[slovník názvov\]\([^)]*glossary[^)]*\)\)", "", text)
        text = re.sub(r"(?m)^<sub>Zdroj: \[\d{3}-[^\]]*\.md\]\(\.\./01-source-sessions/[^)]*\)</sub>[ \t]*$", "", text)
        lines = text.split("\n")
        if pg.kind == "session":
            m = re.match(r"^(\d{3})-(\d{2})\.(\d{2})\.(\d{4})-", Path(pg.src).name)
            num = m.group(1) if m else ""
            first = next((i for i, l in enumerate(lines) if l.strip()), 0)
            head = lines[first][2:].strip() if lines and lines[first].startswith("# ") else ""
            head = re.sub(r"^Sedenie\s+\d{3}\s*[-–—:]\s*", "", head)
            title = head or titles.get(num) or (Path(pg.src).stem[4:].replace("_", " "))
            if lines and lines[first].startswith("# "):
                lines = lines[:first] + lines[first + 1:]
            pg.meta = {"num": num, "date": "%s. %s. %s" % (int(m.group(2)), int(m.group(3)), m.group(4)) if m else ""}
            pg.meta["title"] = title
            lines = ["# " + cfg["session_heading_format"].format(num=num, title=title), ""] + lines
        pg.text = "\n".join(lines)


def build_pages(site: Site):
    for pg in site.pages.values():
        nodes = site.blocks(pg.text.split("\n"), pg)
        # title = first h1
        for nd in nodes:
            if nd[0] == "h" and nd[1] == 1:
                pg.title = plain(nd[2])
                break
        pg.title = pg.title or Path(pg.src).stem
        if pg.kind == "session" and pg.meta.get("num"):
            pg.title = site.cfg["session_list_format"].format(num=pg.meta["num"], title=pg.meta.get("title") or pg.title)
        pg.html = site.render(nodes, pg)
        txt = re.sub(r"<[^>]+>", " ", pg.html)
        pg.plain_text = re.sub(r"\s+", " ", html.unescape(txt)).strip()


def nav_tree(site: Site):
    P = site.pages
    nav = []
    nav.append({"t": "Domov", "u": "index.html"})
    if "03-characters/party.md" in P:
        nav.append({"t": "Družina", "u": P["03-characters/party.md"].out})
    # characters grouped by the register
    reg = P.get("03-characters/README.md")
    if reg:
        kids = []
        txt = reg.text.split("## Register podľa skupín", 1)[-1].split("## Abecedný zoznam", 1)[0]
        for gname, block in re.findall(r"(?ms)^### (.+?)\n(.*?)(?=^### |\Z)", txt):
            items = []
            for m in re.finditer(r"(?m)^\| npc-\d{3} \| \[([^\]]*)\]\(([^)]*)\)", block):
                tgt = P.get(posixpath.normpath(posixpath.join("03-characters", m.group(2))))
                if tgt:
                    items.append({"t": m.group(1), "u": tgt.out})
            if items:
                kids.append({"t": gname.strip(), "c": items})
        nav.append({"t": "Postavy", "u": reg.out, "c": kids})
    world = []
    hub = P.get("04-world/hlbina.md")
    if hub:
        kids = [{"t": P[k].title, "u": P[k].out}
                for k in ["04-world/hlbina/sprava.md", "04-world/hlbina/skupiny.md",
                          "04-world/hlbina/miesta.md", "04-world/hlbina/pod-mestom.md"] if k in P]
        world.append({"t": hub.title, "u": hub.out, "c": kids})
    world.extend([{"t": P[k].title, "u": P[k].out}
                  for k in ["04-world/locations.md", "04-world/factions.md", "04-world/items.md", "04-world/lore.md"] if k in P])
    if world:
        nav.append({"t": "Svet", "u": "04-world/index.html", "c": world})
    tl = P.get("05-timeline/timeline.md")
    if tl:
        kids = []
        if "05-timeline/timeline-short.md" in P:
            kids.append({"t": "Skrátená verzia", "u": P["05-timeline/timeline-short.md"].out})
        days = []
        for m in re.finditer(r"- \[([^\]]*)\]\(dates/([^)]*\.md)\)", tl.text):
            pg = P.get("05-timeline/dates/" + m.group(2))
            if pg:
                days.append({"t": m.group(1).split(" – ")[0], "u": pg.out})
        if days:
            kids.append({"t": "Herné dni", "c": days})
        nav.append({"t": "Časová os", "u": tl.out, "c": kids})
    camp = P.get("06-campaign/README.md")
    if camp:
        groups = []
        current = None
        for line in camp.text.splitlines():
            heading = re.match(r"^##\s+(.+?)\s*$", line)
            if heading:
                current = {"t": heading.group(1), "c": []}
                groups.append(current)
                continue
            if current:
                row = re.match(r"^\|\s*\[([^\]]+)\]\((threads/[^)]+)\)\s*\|", line)
                if row:
                    target = "06-campaign/" + row.group(2)
                    pg = P.get(target)
                    groups[-1]["c"].append({"t": row.group(1), "u": pg.out if pg else target[:-3] + ".html"})
        nav.append({"t": "Dejové línie", "u": camp.out, "c": groups})
    chronology = P.get("08-combat-chronology/README.md")
    if chronology:
        nav.append({"t": "Chronológia súbojov", "u": chronology.out})
    bestiary = P.get("04-world/bestiary/README.md")
    if bestiary:
        # Bestiary categories are defined by the level-three headings in its README.
        # Match each heading to the dedicated category page by its H1 title.
        category_pages = {
            page.title[len("Beštiár – "):]: page
            for page in P.values()
            if page.src.startswith("04-world/bestiary/")
            and page.src != bestiary.src
            and page.title.startswith("Beštiár – ")
        }
        kids = []
        for match in re.finditer(r"(?m)^### (.+?)\s*$", bestiary.text):
            name = match.group(1).strip()
            page = category_pages.get(name)
            if page:
                kids.append({"t": name, "u": page.out})
        nav.append({"t": "Beštiár", "u": bestiary.out, "c": kids})
    media = P.get("07-media/hudba.md")
    if media:
        nav.append({"t": "Hudba", "u": media.out})
    sess = sorted([pg for pg in P.values() if pg.kind == "session"], key=lambda x: x.src)
    if sess:
        groups = []
        for a in range(0, len(sess), 20):
            chunk = sess[a:a + 20]
            groups.append({"t": "%s – %s" % (chunk[0].meta.get("num"), chunk[-1].meta.get("num")),
                           "c": [{"t": pg.title, "u": pg.out} for pg in chunk]})
        nav.append({"t": "Zápisy zo sedení", "u": P["05-timeline/SESSIONS.md"].out if "05-timeline/SESSIONS.md" in P else None, "c": groups})
    return nav


CSS = r"""
:root{--bg:#fbfaf7;--fg:#1f2328;--muted:#656d76;--line:#e3dfd6;--accent:#7a3b1e;--accent2:#a4562b;--card:#ffffff;--code:#f1ede4;--side:#f4f1ea;--hl:#fff3c4;color-scheme:light}
:root[data-theme="dark"]{--bg:#16181c;--fg:#e6e1d8;--muted:#9aa0a6;--line:#2c3036;--accent:#e0a070;--accent2:#f0b88a;--card:#1d2025;--code:#262a30;--side:#1a1d21;--hl:#4a3f12;color-scheme:dark}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:var(--header-offset,4.5rem)}h1[id],h2[id],h3[id],h4[id]{scroll-margin-top:var(--header-offset,4.5rem)}
body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.65 Georgia,"Iowan Old Style","Palatino Linotype",serif}
a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}
header.top{position:sticky;top:0;z-index:20;display:flex;gap:.8rem;align-items:center;padding:.55rem 1rem;background:var(--card);border-bottom:1px solid var(--line)}
header.top .brand{font-family:'Cinzel',Georgia,serif;font-weight:700;font-size:1.35rem;letter-spacing:.035em;line-height:1.15;color:var(--accent);white-space:nowrap}
header.top .brand small{display:block;margin-top:.12rem;font-family:'Alegreya',Georgia,serif;font-weight:500;font-size:.82rem;letter-spacing:.01em;line-height:1.3;color:var(--muted)}
#menu{display:none;font:inherit;background:none;border:1px solid var(--line);border-radius:6px;padding:.25rem .55rem;color:var(--fg);cursor:pointer}
#theme-toggle{flex:0 0 auto;display:inline-flex;align-items:center;justify-content:center;width:2.35rem;height:2.35rem;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--fg);font:1.15rem/1 sans-serif;cursor:pointer}
#theme-toggle:hover{background:var(--side)}
#theme-toggle svg{display:block;width:1.15rem;height:1.15rem;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round;pointer-events:none}
#theme-toggle:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.search{position:relative;flex:1;max-width:30rem;margin-left:auto}
.search input{width:100%;padding:.45rem .7rem;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--fg);font:inherit;font-size:.95rem}
#results{display:none;position:absolute;right:0;left:0;top:100%;margin-top:.3rem;max-height:70vh;overflow:auto;background:var(--card);border:1px solid var(--line);border-radius:8px;box-shadow:0 8px 24px rgba(0,0,0,.18)}
#results a{display:block;padding:.55rem .8rem;border-bottom:1px solid var(--line);color:var(--fg)}
#results a:hover{background:var(--side);text-decoration:none}
#results b{color:var(--accent)}#results small{display:block;color:var(--muted);font-size:.78rem}#results mark{background:var(--hl);color:inherit}
.layout{display:grid;grid-template-columns:17rem minmax(0,1fr);max-width:84rem;margin:0 auto}
nav#side{--nav-fg:var(--fg);--nav-muted:var(--muted);--nav-line:var(--line);--nav-hover:var(--side);--nav-accent:var(--accent);position:fixed;top:3.4rem;bottom:0;left:max(0px,calc((100vw - 84rem)/2));width:17rem;overflow-y:auto;overscroll-behavior:contain;padding:1rem .8rem 2rem;color:var(--nav-fg);font-size:.92rem;line-height:1.4;font-family:'Alegreya',Georgia,serif;background:var(--side);border-right:1px solid var(--line)}
nav#side ul{list-style:none;margin:0;padding:0}
nav#side ul ul{margin:.1rem 0 .25rem .6rem;padding-left:.7rem;border-left:1px solid var(--nav-line)}
nav#side>ul>li+li{margin-top:.45rem;padding-top:.4rem;border-top:1px solid var(--nav-line)}
nav#side li{margin:.1rem 0}
nav#side li>a{display:block;position:relative;padding:.14rem .4rem .14rem 1.1rem;border-radius:5px;color:var(--nav-fg);line-height:1.4;transition:background-color .15s ease,color .15s ease}
nav#side li>a::before{content:"✧";position:absolute;left:.38rem;top:50%;transform:translateY(-50%);color:var(--nav-muted);font-size:.78em}
nav#side li>a:hover,nav#side summary:hover{background:color-mix(in srgb,var(--nav-accent) 13%,transparent);text-decoration:none}
nav#side>ul>li>details>summary,nav#side>ul>li>a{font-family:'Cinzel',Georgia,serif;letter-spacing:.025em}
nav#side details>summary{list-style:none;cursor:pointer;position:relative;padding:.16rem .4rem .16rem 1.1rem;border-radius:5px;font-weight:600;color:var(--nav-fg);line-height:1.4;transition:background-color .15s ease,color .15s ease}
nav#side details>summary::-webkit-details-marker{display:none}
nav#side details>summary::before{content:"▸";position:absolute;left:.28rem;top:.08rem;color:var(--nav-muted);font-size:1.05em;font-weight:700}
nav#side details[open]>summary::before{content:"▾"}
nav#side summary a{color:var(--nav-fg)}nav#side summary a:hover{text-decoration:none}
nav#side details details>summary{font-weight:500}
nav#side a.cur{color:var(--nav-accent);font-weight:700}nav#side li>a.cur{background:color-mix(in srgb,var(--nav-accent) 18%,transparent);box-shadow:none}
nav#side>ul>li>a{padding-left:.4rem;font-weight:600}nav#side>ul>li>a::before{display:none}
main{grid-column:2;padding:1.4rem 2rem 3rem;min-width:0}
article{max-width:50rem}
.crumbs{font-size:.82rem;color:var(--muted);margin-bottom:.4rem}
h1{font-size:2rem;line-height:1.2;margin:.2rem 0 1rem;color:var(--accent)}
h2{font-size:1.45rem;margin:2rem 0 .6rem;padding-bottom:.25rem;border-bottom:1px solid var(--line)}
h3{font-size:1.15rem;margin:1.6rem 0 .5rem;color:var(--accent2)}h4{margin:1.2rem 0 .4rem}
.anchor{opacity:0;margin-left:.4rem;font-size:.8em}h1:hover .anchor,h2:hover .anchor,h3:hover .anchor,h4:hover .anchor{opacity:.5}
p{margin:.65rem 0}ul,ol{padding-left:1.4rem}li{margin:.2rem 0}li>ul,li>ol{margin:.2rem 0}
code{background:var(--code);padding:.08rem .3rem;border-radius:4px;font-size:.9em}
pre{background:var(--code);padding:.8rem;border-radius:8px;overflow:auto}
.tablewrap{overflow-x:auto;margin:1rem 0}table{border-collapse:collapse;width:100%;font-size:.92rem}
th,td{border:1px solid var(--line);padding:.4rem .6rem;text-align:left;vertical-align:top}th{background:var(--side)}
tbody tr:nth-child(even){background:color-mix(in srgb,var(--side) 55%,transparent)}
.fields{margin:.8rem 0;border:1px solid var(--line);border-radius:10px;background:var(--card);overflow:hidden}
.field{display:grid;grid-template-columns:8rem minmax(0,1fr);gap:.2rem 1rem;padding:.5rem .9rem;border-top:1px solid var(--line)}.field:first-child{border-top:0}
.fl{font-weight:700;color:var(--muted);font-size:.9rem}.fv>ul,.fv>ol{margin:.2rem 0;padding-left:1.2rem}
.src{font-size:.8rem;color:var(--muted);margin:.4rem 0 1.2rem;padding-left:.7rem;border-left:3px solid var(--line)}.src a{color:var(--muted);text-decoration:underline dotted}
.dateline{font-weight:700;color:var(--accent);margin:1.6rem 0 .3rem;padding-top:.6rem;border-top:1px dashed var(--line);font-size:1.02rem}
.nolink{color:var(--muted);border-bottom:1px dotted var(--muted);cursor:help}
.meta{color:var(--muted);font-size:.9rem;margin:-.6rem 0 1rem}
.toc{border:1px solid var(--line);border-radius:10px;background:var(--card);padding:.5rem .9rem;margin:1rem 0;font-size:.92rem}.toc summary{cursor:pointer;font-weight:600}.toc ul{margin:.4rem 0}
.pager{display:flex;justify-content:space-between;gap:1rem;margin-top:2.5rem;padding-top:1rem;border-top:1px solid var(--line);font-size:.92rem}
.pager-top{margin:0 0 1.5rem;padding:0 0 1rem;border-top:0;border-bottom:1px solid var(--line);}
footer{max-width:84rem;margin:0 auto;padding:1.2rem 2rem 2rem calc(17rem + 2rem);color:var(--muted);font-size:.82rem;border-top:1px solid var(--line)}
.soundcloud{margin:1rem 0}.soundcloud iframe{display:block;width:100%;max-width:100%;border:0;border-radius:8px}
.soundcloud-controls{display:flex;align-items:center;gap:.7rem;max-width:24rem;margin:.45rem 0 0;color:var(--muted);font:.9rem/1.4 'Alegreya',Georgia,serif}.soundcloud-controls label{white-space:nowrap}.soundcloud-controls input{flex:1;min-width:5rem;accent-color:var(--accent);cursor:pointer}.soundcloud-controls output{min-width:3.2rem;text-align:right;font-variant-numeric:tabular-nums}
.song-lyrics{margin:.65rem 0 1.5rem;border:1px solid var(--line);border-radius:8px;background:var(--card);padding:.55rem .8rem}.song-lyrics summary{cursor:pointer;color:var(--accent);font-weight:600}.song-lyrics summary:focus-visible{outline:2px solid var(--accent);outline-offset:3px}.song-lyrics-content{margin-top:.7rem}.song-lyrics-content p{white-space:pre-line}
.fig{margin:1rem 0}.fig img{display:block;max-width:100%;height:auto;border-radius:8px;border:1px solid var(--line);background:var(--card)}
.fig figcaption{font-size:.82rem;color:var(--muted);margin-top:.3rem;text-align:center}
.fig-small{max-width:14rem}.fig-medium{max-width:26rem}.fig-large{max-width:40rem}.fig-full{max-width:100%}
.fig-center{margin-left:auto;margin-right:auto}.fig-right{margin-left:auto}
.fig-gallery{display:grid;grid-template-columns:repeat(var(--image-count,2),minmax(0,1fr));gap:1.5rem;align-items:start;margin:1.5rem auto}
.fig-gallery .fig{width:100%;max-width:100%;margin:0 auto}
.fig-gallery .fig-small{max-width:14rem}
.fig-gallery .fig-medium{max-width:26rem}
.fig-gallery .fig-large{max-width:40rem}
.fig-gallery .fig img{width:100%;height:auto}
@media (max-width:60rem){.fig-gallery[data-image-count="3"],.fig-gallery[data-image-count="4"]{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:40rem){.fig-gallery{grid-template-columns:1fr}}
.fig-portrait{float:right;width:min(16rem,42%);max-width:none;margin:.2rem 0 1rem 1.3rem}
.fig-side-layout{display:flex;align-items:flex-start;gap:1rem;margin:1rem 0}
.fig-side-image{flex:0 0 14rem;max-width:40%;margin:0}
.fig-side-image img{width:100%;height:auto}
.fig-side-small{flex-basis:10rem}.fig-side-medium{flex-basis:14rem}.fig-side-large{flex-basis:18rem}.fig-side-full{flex-basis:22rem}
.fig-side-content{flex:1;min-width:0}.fig-side-content .fields{margin:0}
h2,h3{clear:both}
@media (max-width:40rem){.fig-portrait{float:none;width:100%;max-width:18rem;margin:1rem 0}.fig-side-layout{flex-direction:column}.fig-side-image{flex-basis:auto;width:min(100%,18rem);max-width:100%}}
@media (max-width:60rem){
 .layout{display:block}
 header.top{position:sticky;top:0;z-index:20;display:flex;align-items:center;gap:.45rem;padding:.5rem 3.25rem .5rem .65rem;min-width:0;flex-wrap:wrap}
 #menu{order:0;display:inline-block;flex:0 0 auto;white-space:nowrap;padding:.3rem .5rem;font-size:.9rem}
 header.top .brand{order:1;flex:1 1 8rem;min-width:0;max-width:none;overflow:hidden;text-overflow:ellipsis;font-size:clamp(.95rem,4.4vw,1.15rem);letter-spacing:.015em}
 header.top .brand small{display:none}
 #theme-toggle{position:absolute;right:.65rem;top:.5rem;flex:0 0 2.35rem;width:2.35rem;height:2.35rem}
 .search{order:2;flex:1 1 12rem;min-width:12rem;max-width:none;width:auto;margin-left:0}
 .search.is-wrapped{margin-right:-2.6rem}
 .search input{box-sizing:border-box;min-width:0;width:100%;height:2.35rem;padding:0 .65rem;font-size:.9rem}
 nav#side{display:none;position:fixed;top:3.4rem;left:0;right:0;bottom:0;z-index:19;width:auto;height:auto;overflow-y:auto;overscroll-behavior:contain;padding:1rem .8rem 2rem;background:var(--card);border-top:1px solid var(--line);border-right:0;box-shadow:0 10px 24px rgba(0,0,0,.2)}
 body.menu nav#side{display:block}
 body.menu{overflow:hidden}
 main{padding:1rem 1rem 2.5rem}footer{max-width:84rem;margin:0 auto;padding:1.2rem 1rem 2rem}.field{grid-template-columns:1fr}.fl{margin-bottom:-.1rem}
}
@media (max-width:44rem){
 header.top .brand{font-size:clamp(.85rem,4.1vw,1.05rem)}
}
@media print{header.top,nav#side,.pager,.anchor{display:none}.layout{display:block}main{padding:0}}
"""

JS = r"""
(function(){
var root=document.body.getAttribute('data-root')||'';
var cur=document.body.getAttribute('data-page');
function el(t,a,c){var e=document.createElement(t);if(a)for(var k in a)e.setAttribute(k,a[k]);if(c)e.textContent=c;return e}
function build(items,ul){items.forEach(function(it){var li=el('li');
 if(it.c){var d=el('details'),s=el('summary');
  if(it.u){var a=el('a',{href:encodeURI(root+it.u)},it.t);if(it.u===cur)a.className='cur';s.appendChild(a)}else s.textContent=it.t;
  d.appendChild(s);var u=el('ul');build(it.c,u);d.appendChild(u);li.appendChild(d)}
 else{var a=el('a',{href:encodeURI(root+it.u)},it.t);if(it.u===cur)a.className='cur';li.appendChild(a)}
 ul.appendChild(li)})}
function expand(){var a=document.querySelector('nav#side a.cur');if(a){var p=a.parentNode;while(p&&p.id!=='side'){if(p.tagName==='DETAILS')p.open=true;p=p.parentNode}var side=document.getElementById('side');if(side){var r=a.getBoundingClientRect(),s=side.getBoundingClientRect();side.scrollTop+=r.top-s.top-(side.clientHeight-r.height)/2}}}
var side=document.getElementById('side');
function updateSideTop(){var header=document.querySelector('header.top');if(header){var offset=Math.ceil(header.getBoundingClientRect().height)+8;document.documentElement.style.setProperty('--header-offset',offset+'px');if(side)side.style.top=header.getBoundingClientRect().height+'px'}}
var header=document.querySelector('header.top'),search=document.querySelector('header.top .search'),brand=document.querySelector('header.top .brand');
function updateSearchRow(){if(!header||!search||!brand)return;search.classList.toggle('is-wrapped',search.offsetTop>brand.offsetTop+2)}
updateSideTop();updateSearchRow();
window.addEventListener('resize',function(){updateSideTop();updateSearchRow()});
if(window.ResizeObserver&&header){new ResizeObserver(updateSearchRow).observe(header)}
if(side&&window.NAV){var ul=el('ul');build(window.NAV,ul);side.appendChild(ul);expand()}
var mb=document.getElementById('menu');if(mb)mb.onclick=function(){document.body.classList.toggle('menu')};
var themeButton=document.getElementById('theme-toggle');
if(themeButton){
 var theme=document.documentElement.getAttribute('data-theme')||'light';
 function applyTheme(next,save){
  theme=next;
  document.documentElement.setAttribute('data-theme',theme);
  if(save){try{localStorage.setItem('entropia-theme',theme)}catch(e){}}
  var dark=theme==='dark';
  themeButton.innerHTML=dark
   ?'<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><circle cx="12" cy="12" r="4"></circle><path d="M12 2v2M12 20v2M4.93 4.93l1.42 1.42M17.65 17.65l1.42 1.42M2 12h2M20 12h2M4.93 19.07l1.42-1.42M17.65 6.35l1.42-1.42"></path></svg>'
   :'<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M20.2 15.4A8.5 8.5 0 0 1 8.6 3.8 8.5 8.5 0 1 0 20.2 15.4Z"></path></svg>';
  themeButton.setAttribute('aria-label',dark?'Prepnúť na svetlý režim':'Prepnúť na tmavý režim');
  themeButton.setAttribute('title',dark?'Prepnúť na svetlý režim':'Prepnúť na tmavý režim');
  themeButton.setAttribute('aria-pressed',dark?'true':'false');
 }
 applyTheme(theme,false);
 themeButton.addEventListener('click',function(){applyTheme(theme==='dark'?'light':'dark',true)});
}
var inp=document.getElementById('q'),box=document.getElementById('results'),idx=null,loading=false;
function fold(s){return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'')}
function load(cb){if(idx){cb();return}if(loading)return;loading=true;var s=el('script',{src:root+'search-index.js'});s.onload=function(){idx=window.SEARCH||[];idx.forEach(function(r){r.f=fold(r.x);r.g=fold(r.t);r.h=(r.h||[]).map(function(h){return{t:h.t,i:h.i,f:fold(h.t)}})});cb()};document.head.appendChild(s)}
function esc(s){return s.replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function tokenScore(text,word){var pos=text.indexOf(word),best=-1;while(pos>=0){var boundary=pos===0||!/[a-z0-9]/i.test(text.charAt(pos-1));var score=boundary?10:1;if(pos===0)score+=2;best=Math.max(best,score);pos=text.indexOf(word,pos+1)}return best}
function matchScore(title,body,words){var total=0;for(var k=0;k<words.length;k++){var t=tokenScore(title,words[k]),b=tokenScore(body,words[k]);if(t<0&&b<0)return -1;total+=Math.max(t<0?-1:t*100,b)}return total}
function run(){var q=fold(inp.value.trim());if(q.length<2){box.style.display='none';return}
 var w=q.split(/\\s+/);var res=[];
 for(var i=0;i<idx.length;i++){var r=idx[i],tier=-1,sc=0;
  if(r.p.indexOf('03-characters/')===0||r.p.indexOf('04-world/')===0){
   for(var j=0;j<r.h.length;j++){var hd=r.h[j],hs=matchScore(hd.f,'',w);if(hs>=0){if(hd.f===q)hs+=100;res.push([0,hs,r,hd]);}}
   continue;
  }
  if(r.p.indexOf('05-timeline/')===0||r.p.indexOf('06-campaign/')===0||r.p.indexOf('08-combat-chronology/')===0)tier=1;
  else if(r.p.indexOf('02-corrected-sessions/')===0)tier=2;
  if(tier<0)continue;
  sc=matchScore(r.g,r.f,w);
  if(sc>=0)res.push([tier,sc,r,null]);
 }
 res.sort(function(a,b){return a[0]-b[0]||b[1]-a[1]});
 var h='';res.slice(0,30).forEach(function(p){var r=p[2],hd=p[3],pos=r.f.indexOf(w[0]),sn='',label=hd?hd.t:r.t,href=root+r.u+(hd?'#'+hd.i:'');
  if(hd)sn='<small>'+esc(r.t)+'</small>';
  else if(pos>=0){var a=Math.max(0,pos-60);sn='<small>'+(a>0?'…':'')+esc(r.x.substring(a,a+170))+'…</small>'}
  h+='<a href="'+esc(encodeURI(href))+'"><b>'+esc(label)+'</b><small>'+esc(r.s)+'</small>'+sn+'</a>'});
 box.innerHTML=h||'<a>Nič sa nenašlo.</a>';box.style.display='block'}
if(inp){inp.addEventListener('focus',function(){load(function(){if(inp.value)run()})});
 inp.addEventListener('input',function(){load(run)});
 document.addEventListener('click',function(e){if(!box.contains(e.target)&&e.target!==inp)box.style.display='none'});
 document.addEventListener('keydown',function(e){if(e.key==='/'&&document.activeElement.tagName!=='INPUT'){e.preventDefault();inp.focus()}if(e.key==='Escape'){box.style.display='none';inp.blur()}})}
// Some mobile browsers occasionally finish loading without applying the URL fragment.
function restoreFragmentPosition(){
 var hash=window.location.hash;
 if(!hash||hash==='#')return;
 var id;
 try{id=decodeURIComponent(hash.slice(1))}catch(e){id=hash.slice(1)}
 var target=document.getElementById(id);
 if(!target)return;
 var rect=target.getBoundingClientRect();
 var margin=parseFloat(window.getComputedStyle(target).scrollMarginTop)||0;
 if(Math.abs(rect.top-margin)<=24)return;
 window.scrollTo(0,window.pageYOffset+rect.top-margin);
}
function scheduleFragmentRestore(){
 window.requestAnimationFrame(function(){
  window.requestAnimationFrame(restoreFragmentPosition);
 });
}
window.addEventListener('load',scheduleFragmentRestore);
window.addEventListener('pageshow',function(event){
 // Preserve the browser-restored scroll position when returning from the back-forward cache.
 if(event.persisted&&window.pageYOffset>0)return;
 scheduleFragmentRestore();
});
if(document.readyState==='complete')scheduleFragmentRestore();
function initSoundCloud(){
 var frames=document.querySelectorAll('.soundcloud iframe');
 if(!frames.length)return;
 function attach(){
  if(!window.SC||!window.SC.Widget)return;
  Array.prototype.forEach.call(frames,function(frame){
   var wrap=frame.parentNode,slider=wrap.querySelector('.soundcloud-volume'),output=wrap.querySelector('output');
   if(!slider)return;
   var widget=window.SC.Widget(frame);
   function applyVolume(){var value=parseInt(slider.value,10);output.textContent=value+'%';widget.setVolume(value)}
   slider.addEventListener('input',applyVolume);
   widget.bind(window.SC.Widget.Events.READY,applyVolume);
  });
 }
 if(window.SC&&window.SC.Widget){attach();return}
 var api=el('script',{src:'https://w.soundcloud.com/player/api.js'});
 api.onload=attach;
 document.head.appendChild(api);
}
initSoundCloud();
})();
"""


def page_html(site: Site, pg: Page, nav, prev_next):
    depth = pg.out.count("/")
    rootp = "../" * depth
    cfg = site.cfg
    crumbs = ""
    if pg.kind != "home":
        crumbs = '<div class="crumbs"><a href="%sindex.html">Domov</a> › %s</div>' % (rootp, html.escape(pg.section))
    meta = ""
    if pg.kind == "session" and pg.meta.get("date"):
        meta = '<p class="meta">Odohralo sa %s</p>' % html.escape(pg.meta["date"])
    body = pg.html
    if meta:
        body = re.sub(r"(</h1>)", r"\1" + meta, body, count=1)
    toc = ""
    hs = [h for h in pg.headings if h[0] in (2, 3)]
    if len(hs) >= 6 and len(pg.text) > 8000 and pg.kind in ("world", "other"):
        toc = '<details class="toc"><summary>Na tejto stránke</summary><ul>%s</ul></details>' % "".join(
            '<li style="margin-left:%dem"><a href="#%s">%s</a></li>' % ((h[0] - 2) * 1, html.escape(h[2]), html.escape(h[1])) for h in hs)
        body = re.sub(r"(</h1>(?:<p class=\"meta\">.*?</p>)?)", r"\1" + toc.replace("\\", "\\\\"), body, count=1)
    pager = ""
    pager_top = ""
    if prev_next:
        p, n = prev_next
        a = '<a href="%s">← %s</a>' % (quote(posixpath.relpath(p.out, posixpath.dirname(pg.out) or "."), safe="/.-_~()"), html.escape(p.title)) if p else "<span></span>"
        b = '<a href="%s">%s →</a>' % (quote(posixpath.relpath(n.out, posixpath.dirname(pg.out) or "."), safe="/.-_~()"), html.escape(n.title)) if n else "<span></span>"
        pager = '<div class="pager">%s%s</div>' % (a, b)

    pager_top = pager.replace('class="pager"', 'class="pager pager-top"')
    analytics_token = str(cfg.get("cloudflare_web_analytics_token", "")).strip()
    analytics = ""
    if analytics_token:
        beacon_config = json.dumps({"token": analytics_token}, separators=(",", ":"))
        analytics = '<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon="%s"></script>' % html.escape(beacon_config, quote=True)
    title = cfg["title"] if pg.kind == "home" else "%s · %s" % (pg.title, cfg["title"])
    built = datetime.datetime.now(datetime.timezone.utc).strftime("%-d. %-m. %Y") if os.name != "nt" else datetime.datetime.now().strftime("%d. %m. %Y")
    return """<!doctype html>
<html lang="%(lang)s"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>%(title)s</title>%(robots)s<link rel="icon" type="image/svg+xml" href="%(root)sfavicon.svg"><script>(function(){var t=null;try{t=localStorage.getItem('entropia-theme')}catch(e){}if(t!=='light'&&t!=='dark'){t=window.matchMedia&&window.matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light'}document.documentElement.setAttribute('data-theme',t)})();</script><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Alegreya:wght@400;500;600;700&amp;family=Cinzel:wght@500;600;700&amp;display=swap" rel="stylesheet"><link rel="stylesheet" href="%(root)sassets/style.css"></head>
<body data-root="%(root)s" data-page="%(out)s">
<header class="top"><button id="menu" aria-label="Menu">☰ Menu</button><a class="brand" href="%(root)sindex.html">%(site)s<small>%(sub)s</small></a>
<div class="search"><input id="q" type="search" placeholder="Hľadať v kronike (stlač /)" autocomplete="off"><div id="results"></div></div><button id="theme-toggle" type="button" aria-label="Prepnúť na tmavý režim" title="Prepnúť na tmavý režim" aria-pressed="false"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M20.2 15.4A8.5 8.5 0 0 1 8.6 3.8 8.5 8.5 0 1 0 20.2 15.4Z"></path></svg></button></header>
<div class="layout"><nav id="side" aria-label="Navigácia"></nav>
<main><article>%(crumbs)s%(pager_top)s%(body)s%(pager)s</article></main></div>
<footer>%(footer)s · Aktualizované %(built)s</footer>
<script src="%(root)sassets/nav.js"></script><script src="%(root)sassets/site.js"></script>%(analytics)s
</body></html>
""" % {"lang": cfg["language"], "title": html.escape(title), "root": rootp, "out": pg.out, "site": html.escape(cfg["title"]),
       "sub": html.escape(cfg["subtitle"]), "robots": '<meta name="robots" content="noindex,nofollow">' if cfg.get("noindex") else "", "crumbs": crumbs, "pager_top": pager_top, "body": body, "pager": pager, "footer": html.escape(cfg["footer"]), "built": built, "analytics": analytics}


def _norm_text(h: str) -> str:
    t = re.sub(r"<[^>]+>", " ", h)
    t = html.unescape(t).replace("\u00a0", " ")
    return re.sub(r"\s+", " ", fold(t)).strip()


def find_blocks(page_html: str, snippet: str):
    """Rendered paragraphs and list items (leaf items) whose text contains `snippet` (case and diacritics ignored).
    Returns [(start, end)] of the block in the page HTML, in document order."""
    want = _norm_text(snippet)
    out = []
    if not want:
        return out
    for m in re.finditer(r'<p(?:\s[^>]*)?>.*?</p>|<li>(?:(?!<li>|</li>).)*</li>', page_html, re.S):
        if want in _norm_text(m.group(0)):
            out.append((m.start(), m.end(), m.group(0).startswith("<li")))
    return out


def list_end(page_html: str, pos: int, end: int) -> int:
    """End position of the outermost list that contains the item ending at `end` (a figure must not sit inside a <ul>)."""
    before = page_html[:pos]
    depth = len(re.findall(r"<(?:ul|ol)[\s>]", before)) - len(re.findall(r"</(?:ul|ol)>", before))
    i = end
    while depth > 0:
        m = re.compile(r"<(?:ul|ol)[\s>]|</(?:ul|ol)>").search(page_html, i)
        if not m:
            return len(page_html)
        depth += -1 if m.group(0).startswith("</") else 1
        i = m.end()
    return i


def find_fields_blocks(page_html: str, snippet: str):
    """Return complete rendered .fields containers containing the normalized snippet."""
    want = _norm_text(snippet)
    out = []
    if not want:
        return out
    for start in re.finditer(r'<div class="fields">', page_html):
        depth = 0
        end = None
        for tag in re.finditer(r'</?div\b[^>]*>', page_html[start.start():], re.I):
            token = tag.group(0)
            depth += -1 if token.startswith("</") else 1
            if depth == 0:
                end = start.start() + tag.end()
                break
        if end is not None and want in _norm_text(page_html[start.start():end]):
            out.append((start.start(), end))
    return out


def webp_dimensions(path: Path):
    """Read intrinsic dimensions from a WebP header without external dependencies."""
    try:
        with path.open("rb") as image:
            header = image.read(30)
    except OSError:
        return None
    if len(header) < 30 or header[:4] != b"RIFF" or header[8:12] != b"WEBP":
        return None

    chunk = header[12:16]
    if chunk == b"VP8X":
        width = 1 + int.from_bytes(header[24:27], "little")
        height = 1 + int.from_bytes(header[27:30], "little")
    elif chunk == b"VP8L" and header[20] == 0x2F:
        b1, b2, b3, b4 = header[21:25]
        width = 1 + b1 + ((b2 & 0x3F) << 8)
        height = 1 + (b2 >> 6) + (b3 << 2) + ((b4 & 0x0F) << 10)
    elif chunk == b"VP8 " and header[23:26] == bytes((0x9D, 0x01, 0x2A)):
        width = int.from_bytes(header[26:28], "little") & 0x3FFF
        height = int.from_bytes(header[28:30], "little") & 0x3FFF
    else:
        return None

    return (width, height) if width > 0 and height > 0 else None


def apply_images(site: Site, out_dir: Path):
    """Insert images configured in site/images.json (kept outside the chronicle files, so they are never a source for AI)."""
    p = ROOT / "site" / "images.json"
    if not p.exists():
        return
    try:
        cfg = json.loads(read(p))
    except ValueError as e:
        site.warnings.append("site/images.json is not valid JSON: %s" % e)
        return
    images = {k: v for k, v in (cfg.get("images") or {}).items() if not k.startswith("_") and isinstance(v, dict)}
    folder = ROOT / "site" / cfg.get("folder", "images")
    used = set()
    places = cfg.get("places") or []
    processed_groups = set()

    for pl in places:
        if not isinstance(pl, dict):
            continue

        group = pl.get("group")

        # Spracovanie všetkých obrázkov jednej skupiny naraz.
        if group:
            if group in processed_groups:
                continue
            processed_groups.add(group)

            members = [
                item for item in places
                if isinstance(item, dict) and item.get("group") == group
            ]
            if not 2 <= len(members) <= 4:
                site.warnings.append("site/images.json: group '%s' must contain between two and four images (found %d)" % (group, len(members)))
                continue

            first = members[0]
            where = (first.get("where") or "top").strip()
            occurrence = first.get("occurrence", 1)
            if not (where.startswith("after-text:") or where.startswith("after:")):
                site.warnings.append("site/images.json: group '%s' supports after:<heading> or after-text:<text> placement" % group)
                continue
            if any(
                item.get("page") != first.get("page")
                or (item.get("where") or "top").strip() != where
                or item.get("occurrence", 1) != occurrence
                for item in members[1:]
            ):
                site.warnings.append("site/images.json: all images in group '%s' must use the same page, where and occurrence" % group)
                continue

            pats = first.get("page")
            pats = [pats] if isinstance(pats, str) else list(pats or [])
            matched = [pg for pg in site.pages.values() if any(fnmatch.fnmatch(pg.src, pat) for pat in pats)]
            if not matched:
                site.warnings.append("site/images.json: no page matches %s (group '%s')" % (pats, group))
                continue

            group_images = []
            valid_group = True
            for member in members:
                iid = member.get("image")
                info = images.get(iid)
                if not info or not info.get("file"):
                    site.warnings.append("site/images.json: unknown image id '%s' in group '%s'" % (iid, group))
                    valid_group = False
                    break
                image_path = folder / info["file"]
                if not image_path.exists():
                    site.warnings.append("site/images.json: file %s/%s does not exist (image '%s')" % (folder.name, info["file"], iid))
                    valid_group = False
                    break
                dimensions = webp_dimensions(image_path)
                if not dimensions:
                    site.warnings.append("site/images.json: cannot read WebP dimensions for image '%s' (%s)" % (iid, info["file"]))
                    valid_group = False
                    break

                size = member.get("size") or "medium"
                if size not in ("small", "medium", "large", "full"):
                    site.warnings.append("site/images.json: invalid size '%s' for image '%s' in group '%s'" % (size, iid, group))
                    valid_group = False
                    break
                align = member.get("align", "")
                alt = html.escape(member.get("alt") or info.get("alt") or "", quote=True)
                cap = member.get("caption", info.get("caption", ""))
                caption_align = member.get("caption_align", "center")
                if caption_align not in ("left", "center", "right"):
                    site.warnings.append("site/images.json: invalid caption_align '%s' (use left, center or right)" % caption_align)
                    caption_align = "center"
                group_images.append({
                    "file": info["file"],
                    "width": dimensions[0],
                    "height": dimensions[1],
                    "alt": alt,
                    "caption": cap,
                    "caption_align": caption_align,
                    "size": size,
                    "align": align,
                })

            if not valid_group:
                continue

            placements = []
            snippet = where.partition(":")[2].strip()
            for pg in matched:
                if where.startswith("after:"):
                    hit = next((h for h in pg.headings if h[1].casefold() == snippet.casefold()), None)
                    if not hit:
                        site.warnings.append("site/images.json: heading '%s' not found on %s (group '%s')" % (snippet, pg.src, group))
                        valid_group = False
                        break
                    heading_re = r'(<h(\d) id="%s">.*?</h\2>)' % re.escape(html.escape(hit[2]))
                    heading_match = re.search(heading_re, pg.html)
                    if not heading_match:
                        site.warnings.append("site/images.json: could not place group '%s' after heading '%s' on %s" % (group, snippet, pg.src))
                        valid_group = False
                        break
                    placements.append((pg, heading_match.end()))
                    continue

                found = find_blocks(pg.html, snippet)
                if not found:
                    site.warnings.append("site/images.json: no paragraph containing '%s' on %s (group '%s')" % (snippet[:50], pg.src, group))
                    valid_group = False
                    break
                occ = int(occurrence)
                if len(found) > 1 and "occurrence" not in first:
                    site.warnings.append("site/images.json: '%s' occurs in %d paragraphs of %s; using the first for group '%s'" % (snippet[:40], len(found), pg.src, group))
                if not 1 <= occ <= len(found):
                    site.warnings.append("site/images.json: occurrence %d does not exist for '%s' on %s (%d found; group '%s')" % (occ, snippet[:40], pg.src, len(found), group))
                    valid_group = False
                    break
                st, en, in_list = found[occ - 1]
                cut = list_end(pg.html, st, en) if in_list else en
                placements.append((pg, cut))

            if not valid_group:
                continue

            for pg, cut in placements:
                figures = []
                for item in group_images:
                    rel = quote(posixpath.relpath("images/" + item["file"], posixpath.dirname(pg.out) or "."), safe="/.-_~()")
                    cls = ["fig", "fig-" + item["size"]]
                    if item["align"] in ("left", "center", "right"):
                        cls.append("fig-" + item["align"])
                    caption = item["caption"]
                    fig = '<figure class="%s"><a href="%s" target="_blank" rel="noopener"><img src="%s" alt="%s" width="%d" height="%d" loading="lazy" decoding="async"></a>%s</figure>' % (
                        " ".join(cls), rel, rel, item["alt"], item["width"], item["height"],
                        '<figcaption style="text-align:%s">%s</figcaption>' % (item["caption_align"], html.escape(caption)) if caption else "")
                    figures.append(fig)
                gallery = '<div class="fig-gallery" data-image-group="%s" data-image-count="%d" style="--image-count:%d">%s</div>' % (
                    html.escape(str(group), quote=True), len(figures), len(figures), "".join(figures))
                pg.html = pg.html[:cut] + "\n" + gallery + "\n" + pg.html[cut:]

            if valid_group:
                used.update(item["file"] for item in group_images)
            continue

        iid = pl.get("image")
        info = images.get(iid)
        if not info or not info.get("file"):
            site.warnings.append("site/images.json: unknown image id '%s' in 'places'" % iid)
            continue
        image_path = folder / info["file"]
        if not image_path.exists():
            site.warnings.append("site/images.json: file %s/%s does not exist (image '%s')" % (folder.name, info["file"], iid))
            continue
        dimensions = webp_dimensions(image_path)
        if not dimensions:
            site.warnings.append("site/images.json: cannot read WebP dimensions for image '%s' (%s)" % (iid, info["file"]))
            continue
        pats = pl.get("page")
        pats = [pats] if isinstance(pats, str) else list(pats or [])
        matched = [pg for pg in site.pages.values() if any(fnmatch.fnmatch(pg.src, pat) for pat in pats)]
        if not matched:
            site.warnings.append("site/images.json: no page matches %s (image '%s')" % (pats, iid))
            continue
        where = (pl.get("where") or "top").strip()
        size = pl.get("size") or ("small" if where == "portrait" else "medium" if where.startswith("left-of-fields:") else "large")
        align = pl.get("align", "")
        alt = html.escape(pl.get("alt") or info.get("alt") or "", quote=True)
        cap = pl.get("caption", info.get("caption", ""))
        caption_align = pl.get("caption_align", "center")
        if caption_align not in ("left", "center", "right"):
            site.warnings.append(
                "site/images.json: invalid caption_align '%s' (use left, center or right)" % caption_align
            )
            caption_align = "center"
        for pg in matched:
            rel = quote(posixpath.relpath("images/" + info["file"], posixpath.dirname(pg.out) or "."), safe="/.-_~()")
            cls = ["fig", "fig-side-image", "fig-side-" + size] if where.startswith("left-of-fields:") else ["fig", "fig-" + size]
            if where == "portrait":
                cls.append("fig-portrait")
            if align in ("left", "center", "right") and not where.startswith("left-of-fields:"):
                cls.append("fig-" + align)
            fig = '<figure class="%s"><a href="%s" target="_blank" rel="noopener"><img src="%s" alt="%s" width="%d" height="%d" loading="lazy" decoding="async"></a>%s</figure>' % (
                " ".join(cls), rel, rel, alt, dimensions[0], dimensions[1],
                '<figcaption style="text-align:%s">%s</figcaption>' % (caption_align, html.escape(cap)) if cap else "")
            if where.startswith("left-of-fields:"):
                snippet = where[len("left-of-fields:"):].strip()
                found = find_fields_blocks(pg.html, snippet)
                if not found:
                    site.warnings.append("site/images.json: no fields block containing '%s' on %s (image '%s')" % (snippet[:50], pg.src, iid))
                    continue
                occ = int(pl.get("occurrence", 1))
                if len(found) > 1 and "occurrence" not in pl:
                    site.warnings.append("site/images.json: '%s' occurs in %d fields blocks of %s; using the first (add a longer text or set occurrence to N)"
                                         % (snippet[:40], len(found), pg.src))
                if not 1 <= occ <= len(found):
                    site.warnings.append("site/images.json: occurrence %d does not exist for '%s' on %s (%d found)" % (occ, snippet[:40], pg.src, len(found)))
                    continue
                st, en = found[occ - 1]
                block = pg.html[st:en]
                layout = '<div class="fig-side-layout">%s<div class="fig-side-content">%s</div></div>' % (fig, block)
                pg.html = pg.html[:st] + layout + pg.html[en:]
            elif where in ("top", "portrait"):
                new, n = re.subn(r'(</h1>(?:\s*<p class="meta">.*?</p>)?)', lambda m: m.group(1) + fig, pg.html, count=1)
                pg.html = new if n else fig + pg.html
            elif where == "bottom":
                pg.html += "\n" + fig
            elif where.startswith("after:"):
                want = where[6:].strip().casefold()
                hit = next((h for h in pg.headings if h[1].casefold() == want), None)
                if not hit:
                    site.warnings.append("site/images.json: heading '%s' not found on %s" % (where[6:].strip(), pg.src))
                    continue
                new, n = re.subn(r'(<h(\d) id="%s">.*?</h\2>)' % re.escape(html.escape(hit[2])), lambda m: m.group(1) + fig, pg.html, count=1)
                if not n:
                    site.warnings.append("site/images.json: could not place the image after '%s' on %s" % (hit[1], pg.src))
                    continue
                pg.html = new
            elif where.startswith(("after-text:", "before-text:")):
                mode, _, snippet = where.partition(":")
                snippet = snippet.strip()
                found = find_blocks(pg.html, snippet)
                if not found:
                    site.warnings.append("site/images.json: no paragraph containing '%s' on %s (image '%s')" % (snippet[:50], pg.src, iid))
                    continue
                occ = int(pl.get("occurrence", 1))
                if len(found) > 1 and "occurrence" not in pl:
                    site.warnings.append("site/images.json: '%s' occurs in %d paragraphs of %s; using the first (add a longer text or \"occurrence\": N)"
                                         % (snippet[:40], len(found), pg.src))
                if not 1 <= occ <= len(found):
                    site.warnings.append("site/images.json: occurrence %d does not exist for '%s' on %s (%d found)" % (occ, snippet[:40], pg.src, len(found)))
                    continue
                st, en, in_list = found[occ - 1]
                if mode == "after-text":
                    cut = list_end(pg.html, st, en) if in_list else en
                else:
                    cut = st
                    if in_list:
                        before = pg.html[:st]
                        # before the whole list that contains the item
                        k = max(before.rfind("<ul"), before.rfind("<ol"))
                        cut = k if k >= 0 else st
                pg.html = pg.html[:cut] + "\n" + fig + "\n" + pg.html[cut:]
            else:
                site.warnings.append("site/images.json: unknown 'where' value '%s' (use top, portrait, bottom, after:<heading>, after-text:<text>, before-text:<text> or left-of-fields:<text>)" % where)
                continue
        used.add(info["file"])
    for f in used:
        dest = out_dir / "images" / f
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(folder / f, dest)
    if folder.exists():
        unused = sorted(x.relative_to(folder).as_posix() for x in folder.rglob("*")
                        if x.is_file() and not x.name.startswith(".") and x.relative_to(folder).as_posix() not in used)
        site.notes = ["image not placed anywhere (ignored): %s" % u for u in unused]


def build(out_dir: Path, strict: bool):
    cfg = load_config()
    site = Site(cfg, out_dir)
    collect(site)
    prepare(site)
    build_pages(site)
    # verify anchors
    for cur, tgt, frag in site.anchor_checks:
        if frag not in tgt.ids:
            site.warnings.append("%s: link to a missing anchor #%s in %s" % (cur.src or cur.out, frag, tgt.src))
    nav = nav_tree(site)
    if out_dir.exists():
        shutil.rmtree(out_dir)
    (out_dir / "assets").mkdir(parents=True)
    (out_dir / "assets" / "style.css").write_text(CSS, encoding="utf-8")
    (out_dir / "assets" / "site.js").write_text(JS, encoding="utf-8")
    apply_images(site, out_dir)
    (out_dir / "assets" / "nav.js").write_text("window.NAV=%s;" % json.dumps(nav, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    favicon = ROOT / "site" / "favicon.svg"
    if favicon.exists():
        shutil.copy2(favicon, out_dir / "favicon.svg")
    (out_dir / ".nojekyll").write_text("", encoding="utf-8")
    if cfg.get("noindex"):
        (out_dir / "robots.txt").write_text("User-agent: *\nDisallow: /\n", encoding="utf-8")
    # previous / next inside sessions, date documents and NPC register order
    seq = {}
    for kind in ("session", "date"):
        lst = sorted([p for p in site.pages.values() if p.kind == kind], key=lambda x: x.src)
        if kind == "date":
            tl = site.pages.get("05-timeline/timeline.md")
            order = [m.group(1) for m in re.finditer(r"\(dates/([^)]*\.md)\)", tl.text)] if tl else []
            lst = [site.pages["05-timeline/dates/" + o] for o in order if "05-timeline/dates/" + o in site.pages] or lst
        for k, p in enumerate(lst):
            seq[p.src] = (lst[k - 1] if k else None, lst[k + 1] if k + 1 < len(lst) else None)
    index = []
    for pg in site.pages.values():
        target = out_dir / pg.out
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(page_html(site, pg, nav, seq.get(pg.src)), encoding="utf-8")
        index.append({"t": pg.title, "u": pg.out, "s": pg.section, "x": pg.plain_text, "p": pg.src, "h": [{"t": h[1], "i": h[2]} for h in pg.headings] if pg.src.startswith(("03-characters/", "04-world/")) else []})
    (out_dir / "search-index.js").write_text("window.SEARCH=%s;" % json.dumps(index, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    return site


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default="_site")
    ap.add_argument("--strict", action="store_true")
    a = ap.parse_args()
    out = Path(a.out)
    if not out.is_absolute():
        out = ROOT / out
    site = build(out, a.strict)
    seen = set()
    for w in site.warnings:
        if w not in seen:
            seen.add(w)
            print("WARNING  " + w)
    for nline in site.notes:
        print("note     " + nline)
    size = sum(f.stat().st_size for f in out.rglob("*") if f.is_file())
    print("\nbuilt %d pages into %s (%.1f MiB); %d warning(s)" % (len(site.pages), out, size / 1048576.0, len(seen)))
    return 1 if (a.strict and seen) else 0


if __name__ == "__main__":
    sys.exit(main())