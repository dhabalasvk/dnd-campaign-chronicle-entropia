#!/usr/bin/env python3
"""CI report for a pull request: runs validate.py and session_diff.py and writes a Markdown comment.

Used by .github/workflows/validate.yml. Can also be run locally:

    python scripts/ci_check.py --base <merge-base-sha> --changed changed.txt --index-state ok --out report.md

    --base         commit to compare 01-source-sessions with (passed on to validate.py --git-base); optional
    --changed      text file with changed file paths, one per line (git diff --name-only BASE HEAD); optional
    --index-state  ok | fixed | stale  (result of the index regeneration step)
    --out          where to write the Markdown report (default: ci-report.md)

Exit code 1 when validate.py reports errors or the indexes are stale. Stdlib only, Python 3.9+.
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARKER = "<!-- entropia-ci-report -->"
LIMIT = 60000


def run(*args):
    r = subprocess.run([sys.executable, *args], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
    return r.returncode, (r.stdout + r.stderr).strip()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--base")
    ap.add_argument("--changed")
    ap.add_argument("--index-state", default="ok", choices=["ok", "fixed", "stale"])
    ap.add_argument("--out", default="ci-report.md")
    a = ap.parse_args()

    cmd = ["scripts/validate.py"] + (["--git-base", a.base] if a.base else [])
    rc, out = run(*cmd)
    errors = [l[9:].strip() for l in out.splitlines() if l.startswith("ERROR ")]
    warns = [l[9:].strip() for l in out.splitlines() if l.startswith("WARNING ")]
    if rc not in (0, 1) and not errors:
        errors = ["validate.py failed unexpectedly: " + out[-500:]]

    sessions = []
    if a.changed and Path(a.changed).exists():
        for line in Path(a.changed).read_text(encoding="utf-8").splitlines():
            m = re.match(r"^0[12]-(?:source|corrected)-sessions/(\d{3})-", line.strip())
            if m and m.group(1) not in sessions:
                sessions.append(m.group(1))

    failed = bool(errors) or a.index_state == "stale"
    L = [MARKER, "## Kontrola repozitára (CI)", ""]
    L.append("**Výsledok: %s**" % ("❌ treba opraviť" if failed else "✅ bez chýb"))
    L.append("")
    L.append("| Kontrola | Stav |\n|---|---|")
    L.append("| `validate.py` | %d chýb, %d varovaní |" % (len(errors), len(warns)))
    idx = {"ok": "aktuálne", "fixed": "boli zastarané, CI ich pregenerovala a pridala do PR ako commit",
           "stale": "❌ zastarané, spusti `python scripts/build_indexes.py` a commitni"}[a.index_state]
    L.append("| Indexy (`04-world/INDEX.md`, `06-campaign/INDEX.md`) | %s |" % idx)
    if a.base:
        L.append("| Zdrojové sedenia oproti `main` | skontrolované (`--git-base`) |")
    sess_rows = []
    for n in sessions:
        rc2, o2 = run("scripts/session_diff.py", n)
        res = next((l[8:] for l in o2.splitlines() if l.startswith("Result:")), "")
        if "(none)" in o2 and "corrected:" in o2:
            res = "opravená kópia zatiaľ neexistuje"
        sess_rows.append((n, res or "bez výsledku", "REVIEW NEEDED" in res))
    for n, res, flag in sess_rows:
        L.append("| Sedenie %s (`session_diff.py`) | %s%s |" % (n, "⚠️ " if flag else "", res))
    if errors:
        L += ["", "### Chyby", ""] + ["- " + e for e in errors]
    if warns:
        L += ["", "<details><summary>Varovania (%d)</summary>" % len(warns), ""] + ["- " + w for w in warns] + ["", "</details>"]
    if sessions:
        L += ["", "### Sedenia zmenené v tomto PR", "",
              "Porovnanie pôvodného a opraveného zápisu (`session_diff.py`). Kontroluje dátumy, čísla, riadky a nadpisy; "
              "či je zmena správnou jazykovou opravou, posúď ty."]
        for n in sessions:
            rc2, o2 = run("scripts/session_diff.py", n)
            head = o2.split("--- changes", 1)[0].strip()
            res = [l for l in o2.splitlines() if l.startswith("Result:")]
            L += ["", "<details><summary>Sedenie %s: %s</summary>" % (n, res[0][8:] if res else "bez výsledku"), "",
                  "```text", o2, "```", "", "</details>"]
    L += ["", "_Vygenerované automaticky. Skripty v repozitári: `scripts/validate.py`, `scripts/session_diff.py`, "
              "`scripts/build_indexes.py`._"]
    text = "\n".join(L) + "\n"
    if len(text) > LIMIT:
        text = text[:LIMIT] + "\n\n… (report skrátený; úplný výstup spusti lokálne)\n```\n</details>\n"
    Path(a.out).write_text(text, encoding="utf-8", newline="\n")
    print(text[:3000])
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
