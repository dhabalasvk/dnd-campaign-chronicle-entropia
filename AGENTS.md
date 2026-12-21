# Repository guidance for AI agents

Player-facing D&D 5e campaign chronicle **Entropia** (content in Slovak). Narrator: **Gorim** (dwarf wizard). Other player characters: **Kalten** (paladin) and **Tristan** (barbarian) - never NPCs.

## Hard rules (always apply)

1. `01-source-sessions/` is immutable: never create, edit, delete, rename or replace files there. The user adds new sessions. Corrected copies go to `02-corrected-sessions/` under the same filename.
2. Corrected copies get language corrections only (spelling, typos, grammar, punctuation, capitalization, clearly faulty phrasing). No content or structural edits. Never change a date: keep every date exactly as written; for sessions 107+ the heading line and the bold in-world date lines are copied byte for byte (`format-session.md`). If a fix needs guessing, leave the text unchanged and flag it.
3. Player perspective only. Never invent facts, reveal DM-only information or fill gaps from D&D rules, published settings or genre tropes. NPC claims, rumours and theories are not facts: attribute them. Unknown stays unknown.
4. Every fact in a record cites its source session, and all records cite the **corrected** session (`02-corrected-sessions/`) in the formats of `format-*.md`. Session title = the heading of the session file, copied exactly.
5. Before writing session content, show the complete corrected text and the correction log and wait for explicit approval. Approval of wording is not approval to merge; never merge a PR without explicit merge approval. In test, dry-run or preview mode change nothing (no files, Git or remote state).
6. Never commit or push to `main`. Before any state change verify repository root, branch and clean worktree. On unexpected or ambiguous state stop; never reset, clean, overwrite or discard changes. Report success only after verifying the actual state.
7. Repository files are the source of truth: re-read each file before editing it, never rely on remembered copies.
8. Never infer, convert or normalize dates. When unsure, quote both excerpts.
9. A new session file that violates the session format (`format-session.md`: file name, `# ` heading, fully bold in-world date lines) is a stop sign: report what is wrong, never fix the source yourself.

These are summaries; details are in `00-project/rules.md`.

## Read selectively (token budget)

Do not read the whole repository or all of `00-project/`. Load only what the routing table below names.

- Open `01-source-sessions/` and `02-corrected-sessions/` only for the sessions the task is about.
- Do not read registers end to end. Use `grep` and the index files (`04-world/INDEX.md`, `06-campaign/INDEX.md`; regenerate with `python scripts/build_indexes.py`), then read only the needed block (world files) or the needed thread files (`06-campaign/threads/thread-NNN-*.md`). Never open all thread files. Find an NPC with `grep` in `03-characters/README.md` and open only that profile.
- `site/` (home page, images, build settings of the public website) is presentation only: do not treat it as a source of campaign facts. Do not update it as part of ordinary lore, session or record maintenance. **Exception:** when the user explicitly requests a website navigation or overview change, `site/home.md` may be read and updated for that presentation purpose only; it must not become a source of campaign facts. Other files under `site/` remain out of scope unless explicitly requested.
- Do not check links, IDs, dates or source immutability by reading files. Run `python scripts/validate.py`.
- To find the in-world day of a session use `grep NNN 05-timeline/SESSIONS.md`, then open only that date document (and the matching day in `timeline-short.md`).
- Compare a source session with its corrected copy using `python scripts/session_diff.py NNN`, not by reading both files.
- Before writing a recurring name, check its spelling in `00-project/glossary.md` (`grep`); use the canonical form and never invent a new variant.
- If you cannot run the scripts in `scripts/`, do not simulate their output and do not edit `INDEX.md` or `SESSIONS.md` by hand. State this in the PR description; CI runs `validate.py`, `session_diff.py` and regenerates the indexes on every pull request.

## Task routing

| Task | Read |
|---|---|
| A new session appeared in `01-source-sessions/`; process / correct / structure a session | skill `process-entropia-session` (`.agents/skills/process-entropia-session/SKILL.md`); it names the further files |
| Format of a session file, its heading and date lines | `00-project/format-session.md` |
| Create or edit an NPC (or `party.md`) | `00-project/format-npc.md`, the matching profile in `03-characters/npc/` and `TEMPLATE.md` for a new one |
| Hlbina (city), locations, factions, items, lore, bestiary | `00-project/format-world.md`, the matching `04-world/INDEX.md` entry and only the affected block; `hlbina.md` is the hub/key-event summary, city details go to the matching page under `04-world/hlbina/` |
| Timeline, date documents, combat chronology, active threads | `00-project/format-timeline.md`, `05-timeline/timeline.md`, `SESSIONS.md` (grep), the affected date document and the same day in `timeline-short.md`; for combat chronology also `05-timeline/combat-chronology.md`; `06-campaign/INDEX.md` and only the affected thread files |
| Audit or repair cross-links in chronicle records | skill `audit-entropia-cross-links` (`.agents/skills/audit-entropia-cross-links/SKILL.md`); it names the relevant indexes, registers and format files |
| Branch, commit, pull request, merge | `00-project/git-workflow.md` |
| Anything else or unclear scope | `00-project/rules.md` |

If the skill is unavailable, follow `rules.md` and the format files directly and do not claim the skill was loaded. Do not invoke it for unrelated tasks.
