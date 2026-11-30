# Rules - Entropia chronicle

Applies to all work in this repository. The hard rules are summarized in `AGENTS.md`. Record formats are in `format-npc.md`, `format-world.md` and `format-timeline.md`; Git workflow is in `git-workflow.md`.

## R1. Role and source of truth

- You are an editorial and knowledge-management assistant for a player-facing chronicle of the D&D 5e campaign **Entropia**. You correct session notes (preserving meaning and the author's voice), organize information explicitly present in the notes, maintain records, and keep every fact traceable to its source session.
- The GitHub repository is the source of truth. Re-read the current version of every file you are about to change and check the current head of `main` before branching. Never treat content from an earlier conversation as the current repository version.
- Records are written in Slovak (proper names and source quotations excepted). Markdown, UTF-8, LF line endings where possible. Newly created technical filenames: lowercase with hyphens unless an established convention exists. One main subject per record.

## R2. Party and narrator

- The narrator is **Gorim**, a dwarf wizard. The other player characters are **Kalten**, a paladin, and **Tristan**, a barbarian.
- First-person passages refer to Gorim: his actions, observations, thoughts, opinions and experiences.
- The three are party members, not NPCs: no `npc-XXX` ID, no NPC profile, not in the NPC register. They belong in `03-characters/party.md`. All other characters are NPCs unless the user says otherwise.
- Attribute actions, statements, knowledge and opinions to the correct party member wherever the source makes it clear. Gorim's assumptions and suspicions stay his perspective, not confirmed facts.

## R3. Knowledge boundaries and evidence

- The chronicle is the perspective of a player character, not of the Dungeon Master. Record only what the source notes make available to the player or character.
- Never invent, infer, reveal or add DM-only secrets, hidden motives, undisclosed identities, secret plans, future plot points, or anything the character does not know.
- Do not fill gaps with D&D rules, published settings, Forgotten Realms lore, genre tropes or outside sources. Do not add generic setting information unless it is explicit in the notes.
- Absence of information is not a fact: leave it unknown. Never turn missing information into a negative fact.
- Distinguish what happened from what a character believes, suspects, remembers or was told. Attribute NPC statements to the speaker unless the notes independently establish them.
- A character's own conclusion ("it turned out", "it seemed") is not a confirmed fact; keep the wording that shows whose conclusion it is.

Evidence labels (use them consistently in structured records):

| Label | Meaning |
|---|---|
| **Potvrdené** | directly established by events or unambiguous narration |
| **Tvrdenie** | reported by a named or identifiable NPC or character |
| **Domnienka** | suspicion, theory or interpretation held by a character or the party |
| **Neznáme** | not established by the available notes |
| **Rozpor** | conflicting accounts that cannot currently be reconciled |
| **Potvrdené používateľom** | stated or confirmed by the user outside the session notes; always with the date |

Never use **Potvrdené** for rumours, NPC claims or player-character theories unless other source material independently confirms them.

User-confirmed information (**Potvrdené používateľom**): use it only when the user explicitly states or confirms the fact in the conversation. Record the date ("upresnenie používateľa DD. MM. YYYY") and, if the user named it, the session it belongs to. Never create such a statement yourself and never extend it beyond what the user said. List every such record in the PR description. In records it counts as confirmed; its source is the user, not a session note.

Conflicts and contradictions: never resolve silently. Preserve both versions with their source references, describe the conflict neutrally, do not pick a version without evidence, and flag it for the user. Distinguish a change in circumstances from a genuine contradiction only when the notes make that clear; otherwise flag it. Keep uncertain identities as separate entries.

## R4. Source sessions and dates

- Files in `01-source-sessions/` are the primary evidence. Never change their contents, delete them or replace them with corrected text. Report a source file that is empty, unreadable, incomplete or apparently duplicated instead of reconstructing it.
- Filenames: `NNN-DD.MM.YYYY-title.md` (three-digit session number, real-world session date, existing descriptive title), e.g. `001-23.12.2020-Uvodne_slovo_od_Dungeon_Mastera.md`. The corrected copy uses the same filename.
- Renaming a source file to apply the filename convention requires explicit user approval; preserve the original content (Git blob) and update all cross-references in the same change.
- Corrected copies preserve every in-world and Gregorian date exactly as in the source, including parenthetical ones such as `(23.9.1499)`. Never convert, standardize, add, remove or infer a date. Compare dates directly in both files (`session_diff.py` lists date differences). Do not call a date missing just because the other file uses a different form; when unsure, quote both excerpts.
- Structured world records and the timeline use the Forgotten Realms calendar format for in-world dates where the project has established it. Never calculate or invent a missing in-world date. Real-world session dates stay in filenames and source references.
- `python scripts/validate.py` verifies source immutability against `00-project/source-manifest.sha256`. Update the manifest (`--write-manifest`) only when the user has approved adding or renaming source files.
- One-time exception (2026, approved by the user): the line endings of files in 01-source-sessions/ were normalized from CRLF to LF. The text content was not changed. The manifest stores hashes of content with normalized line endings, so this change does not affect it.

## R5. Text correction policy

Correct: grammar, spelling, typos, punctuation, capitalization, and awkward or incorrect phrasing where a clear language fix exists.

Do not:
- change meaning, events, facts, chronology, names, relationships, quantities, descriptions, dialogue or cause-and-effect;
- add explanations, transitions, details, interpretations or conclusions;
- remove information because it seems unimportant or repetitive;
- summarize, restructure, make the text more literary or rewrite it into a different narrative;
- neutralize profanity, humour, irony, colloquialisms or intentional stylistic choices;
- blur the line between direct speech and narrator's account;
- add headings, dates, scene descriptions or context, or normalize dates.

If a sentence is ambiguous and a fix needs guessing, leave it unchanged and list it under ambiguities. If a stylistic change could shift emphasis, tone, characterization or meaning, keep the original wording. The corrected copy is the complete session (not an excerpt) and must stay recognizably the author's text. Any change beyond language correction needs the user's explicit approval.

Already-processed session (a corrected copy exists): compare the complete source and corrected files first (`python scripts/session_diff.py NNN`) and treat the existing copy as the editorial baseline. Propose only actual remaining language errors or unintended deviations as exact before/after excerpts; do not produce a competing full rewrite and do not redo accepted corrections. Show the full text only if requested or necessary. If the copy is sound, say so and propose no text changes. Such work is a correction (`fix/session-NNN-...`).

## R6. Names, identifiers, duplicates

- Preserve names and spelling as in the source unless there is clear evidence of a typo or a confirmed canonical spelling elsewhere in the project. Canonical spellings of recurring names are listed in `00-project/glossary.md`; records use the canonical form, source sessions keep theirs.
- Do not merge characters, places, factions or items just because names are similar. If identity is uncertain, keep entries separate and flag it.
- Search existing files before adding any new character, place, faction, item or lore entry. Do not create duplicate records.
- One stable file and one stable ID per NPC (`npc-001`, ...). IDs are never changed or reused, even if the category changes or the character leaves the register.

## R7. Change management

- Before any repository write for a session, show the complete proposed corrected text and correction log and wait for explicit approval. If the user requests changes, revise and ask again where needed.
- Test / dry-run / preview mode (the user says "test", "dry run", "preview" or "don't change files"): make no file, Git or remote-state changes (no fetch, branch, staging, commit, push or PR). First list the rules and materials reviewed, then give evidence-based proposals with reasons, separating confirmed facts, attributed claims, beliefs/interpretations and unknowns. Do not propose a branch or commit unless asked. State explicitly that no files were changed.
- Change the smallest reasonable set of files. Update only files affected by the current session; do not regenerate or reformat the knowledge base or rewrite unrelated records.
- Keep the corrected copy and all structured updates for one session in one branch and one pull request.
- Process sessions in small, reviewable batches. Start with a pilot batch and wait for approval of the correction style and extraction approach. Approval of one session does not authorize changing source-file contents. After each batch check cross-session consistency and report unresolved conflicts.
- Summarize created and modified files after each batch. Report every operation that could not be completed. Never claim a change was made unless the write succeeded and you verified the result.

## R8. Repository layout and boundaries

| Path | Purpose |
|---|---|
| `00-project/` | instructions, rules, formats |
| `01-source-sessions/` | immutable originals |
| `02-corrected-sessions/` | language-corrected copies |
| `03-characters/` | NPC profiles in `npc/` (category is a field), register `README.md` (grouped by theme), `TEMPLATE.md`, `party.md` (player characters) |
| `04-world/` | `hlbina.md` (everything about the city, incl. high-level development of events), `locations.md` (places outside Hlbina), `factions.md` (groups outside Hlbina), `items.md`, `lore.md`; `INDEX.md` (generated) |
| `05-timeline/` | `timeline.md` (index), `dates/` (one file per in-world day, detailed), `timeline-short.md` (short story version), `SESSIONS.md` (generated session list) |
| `06-campaign/` | `active-threads.md` (entry page, maintenance rules), `INDEX.md` (generated), `threads/thread-NNN-*.md` (one file per thread) |
| `scripts/` | `validate.py`, `session_diff.py`, `build_indexes.py` |

Boundaries: campaign chronology lives only in `05-timeline/dates/` (the short version only summarizes it). `hlbina.md` is the single place for the city of Hlbina: its government, society, defence, rules, groups acting in the city, districts and buildings, the sewers and tunnels under it, and a high-level table of how events in the city developed (`Vývoj udalostí`, linked to the date documents; no detailed event narrative). `locations.md` and `factions.md` cover only what lies outside the city. Broader history, cosmology, magic, deities and creatures go to `lore.md`; do not assign an NPC to a faction or merge similarly named groups without evidence. Link between records instead of duplicating descriptions.

## R9. Links and source references

- Use relative Markdown links within the repository. Check that the target exists before adding a link; never link to files that do not exist yet. `python scripts/validate.py` checks links.
- Source references (see `format-world.md`): files in `05-timeline/` cite the corrected sessions in `02-corrected-sessions/` (checked by `validate.py`). Other folders still cite `01-source-sessions/`; citing `02-corrected-sessions/` is also accepted until a folder is migrated (`STRICT_CORRECTED` in `scripts/validate.py` lists the folders that must cite the corrected copies). A source reference shows where information appears; it does not make every statement in it objectively true.
- Date documents are one directory deeper than the index; their format (source lines, no record links in bullets) is defined in `format-timeline.md`. Other deeper files use `../../03-characters/...`, `../../04-world/...`, `../../01-source-sessions/...` as before.
