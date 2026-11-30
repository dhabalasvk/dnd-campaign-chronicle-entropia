# Repository guidance for AI agents

Player-facing D&D 5e campaign chronicle **Entropia** (content in Slovak). Narrator: **Gorim** (dwarf wizard). Other player characters: **Kalten** (paladin) and **Tristan** (barbarian) - never NPCs.

## Hard rules (always apply)

1. `01-source-sessions/` is immutable: never edit, delete or replace file contents. Renames only with explicit user approval, content preserved, all links updated. Corrected copies go to `02-corrected-sessions/` under the same filename.
2. Corrected copies get language corrections only (spelling, typos, grammar, punctuation, capitalization, clearly faulty phrasing). No content or structural edits and no date changes: keep every date exactly as written, including parenthetical ones. If a fix needs guessing, leave the text unchanged and flag it.
3. Player perspective only. Never invent facts, reveal DM-only information or fill gaps from D&D rules, published settings or genre tropes. NPC claims, rumours and theories are not facts: attribute them. Unknown stays unknown.
4. Every fact in a structured file cites its source session. Files in `05-timeline/` link the corrected session (`02-corrected-sessions/`); other folders link `01-source-sessions/` (see `rules.md` R9).
5. Before writing session content, show the complete corrected text and the correction log and wait for explicit approval. Approval of wording is not approval to merge; never merge a PR without explicit merge approval. In test, dry-run or preview mode change nothing (no files, Git or remote state).
6. Never commit or push to `main`. Before any state change verify repository root, branch and clean worktree. On unexpected or ambiguous state stop; never reset, clean, overwrite or discard changes. Report success only after verifying the actual state.
7. Repository files are the source of truth: re-read each file before editing it, never rely on remembered copies.
8. Never infer, convert or normalize dates. When unsure, quote both excerpts.

These are summaries; details are in `00-project/rules.md`.

## Read selectively (token budget)

Do not read the whole repository or all of `00-project/`. Load only what the routing table below names.

- Open `01-source-sessions/` and `02-corrected-sessions/` only for the sessions the task is about.
- Do not read registers end to end. Use `grep` and the index files (`04-world/INDEX.md`, `06-campaign/INDEX.md`; regenerate with `python scripts/build_indexes.py`), then read only the needed block (world files) or the needed thread files (`06-campaign/threads/thread-NNN-*.md`). Never open all thread files.
- Do not check links, IDs, dates or source immutability by reading files. Run `python scripts/validate.py`.
- To find the in-world day of a session use `grep NNN 05-timeline/SESSIONS.md`, then open only that date document (and the matching day in `timeline-short.md`).
- Compare a source session with its corrected copy using `python scripts/session_diff.py NNN`, not by reading both files.
- Before writing a recurring name, check its spelling in `00-project/glossary.md` (`grep`); use the canonical form and never invent a new variant.
- If you cannot run the scripts in `scripts/`, do not simulate their output and do not edit `INDEX.md` files by hand. State this in the PR description; CI runs `validate.py`, `session_diff.py` and regenerates the indexes on every pull request.

## Task routing

| Task | Read |
|---|---|
| Process / correct / structure a session | skill `process-entropia-session` (`.agents/skills/process-entropia-session/SKILL.md`); it names the further files |
| Create or edit an NPC | `00-project/format-npc.md`, the matching profile in `03-characters/npc/` (find it with `grep` in the register `03-characters/README.md`) and `TEMPLATE.md` for a new one |
| Hlbina (city), locations, factions, items, lore, party | `00-project/format-world.md`, the matching `04-world/INDEX.md` entry and only the affected block; anything about the city goes to `hlbina.md` |
| Timeline, date documents, active threads | `00-project/format-timeline.md`, `05-timeline/timeline.md`, `SESSIONS.md` (grep), the affected date document and the same day in `timeline-short.md`, `06-campaign/INDEX.md` and only the affected thread files |
| Branch, commit, pull request, merge | `00-project/git-workflow.md` |
| Anything else or unclear scope | `00-project/rules.md` |

If the skill is unavailable, follow `rules.md` and the format files directly and do not claim the skill was loaded. Do not invoke it for unrelated tasks.
