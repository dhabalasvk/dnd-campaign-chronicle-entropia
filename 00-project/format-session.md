# Format - session files

How a session file looks and how a new one enters the repository. General rules: `rules.md`. Applies to the files in `01-source-sessions/` and their corrected copies in `02-corrected-sessions/`.

## Files and names

- Originals: `01-source-sessions/NNN-DD.MM.YYYY-Title_in_ASCII.md`; corrected copy: **the same file name** in `02-corrected-sessions/`.
- `NNN`: three-digit session number, consecutive (the next number is the highest existing + 1). `DD.MM.YYYY`: the real-world date of the play session. The title part is the ASCII transliteration of the heading (no diacritics, spaces as underscores; allowed: letters, digits, `_`, `(`, `)`, `&`, `-`). Example: `107-12.12.2026-Tvorca_a_jeho_dielo.md`.
- A new session file is added to `01-source-sessions/` by **the user** (in a separate small PR, with the updated `source-manifest.sha256`). An agent never creates, edits, renames or deletes a file in `01-source-sessions/`.

## Content format (sessions 107 and later)

```markdown
# Názov sedenia

**Eleint 25th, 1499 DR (25.9.1499)**

Text of the day in the narrator's first person ...

**Eleint 26th, 1499 DR (26.9.1499)**

Text of the next in-world day ...
```

- **Line 1 is the heading** `# Názov sedenia`, line 2 is empty. The title may start with `Sedenie NNN - `; the project title is the text after that optional prefix. There is no other heading in the file.
- **Every in-world date is its own line, completely bold**: `**Month Nth, YEAR DR (D.M.YYYY)**` (the parenthetical numeric form is optional but, when present, is part of the line). One date line = one in-world day; the text up to the next date line belongs to that day. A session may have several date lines, in the order the days occurred in the story.
- Text before the first date line has no known day; if there is any substantial text, report it to the user and file its events under `dates/unknown.md`.
- Sessions 001-106 are legacy files: no heading and plain (not necessarily bold) date lines. Do not change them and do not apply this format to them.

## The title

The heading text is **the** title of the session everywhere: in `05-timeline/SESSIONS.md`, in the source lines `Sedenie NNN – Title`, in every record. Copy it exactly (diacritics, punctuation, ellipsis). If you think the heading has a typo, report it to the user; do not change it in any file and do not use a different spelling in a record. `validate.py` checks that the title is the same everywhere.

## The corrected copy

Language corrections only (R5 in `rules.md`), with these exact exceptions: the **heading line and every in-world date line are copied byte for byte** from the source (`validate.py` and `session_diff.py NNN` compare them). Do not add, remove, reorder or reformat them. The corrected copy is the complete session.

## Intake of a new session (agent)

1. `git status` clean, on the expected branch (see `git-workflow.md`).
2. Find the new session: highest number in `01-source-sessions/` that has no corrected copy and no hit in `grep NNN 05-timeline/SESSIONS.md`, or the number the user names.
3. Run `python scripts/validate.py` (or rely on the CI report). Findings about the session file are **stop signs**: wrong file name, missing `# ` heading, a date line that is not entirely bold, a duplicate or non-consecutive number. Report exactly what is wrong; the user fixes the source. Do not work around it and never edit the source.
4. A warning that the file is "not in manifest" means the user has not yet run `python scripts/validate.py --write-manifest`; tell the user, do not update the manifest yourself.
5. Read the whole session. Note the title (heading) and the in-world date lines: they decide the title everywhere and the day file(s) in `05-timeline/dates/` (`format-timeline.md`).
