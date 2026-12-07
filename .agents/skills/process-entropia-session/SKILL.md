---
name: process-entropia-session
description: Process a new Entropia D&D campaign session (a new file in 01-source-sessions/) from source notes through language correction, evidence-based extraction, continuity review, updates of all chronicle records, and a reviewable GitHub pull request. Use whenever the user asks to process, continue, correct, structure, or incorporate a session, when a new session file appears, or to update campaign records based on session notes.
---

# Process an Entropia session

Workflow only. Rules live in `00-project/rules.md`; formats in the `format-*.md` files; do not restate them here. Hard rules are in `AGENTS.md`.

## Load (selectively)

Always: `00-project/rules.md`, `00-project/format-session.md` and `references/extraction-checklist.md` (next to this file).
Load when the step needs it: `format-timeline.md` (date documents, short timeline, threads), `format-npc.md` (NPCs, party), `format-world.md` (Hlbina, places, groups, items, lore), `glossary.md` (grep names), `git-workflow.md` (only in Phase B/C).
Do not read the whole repository; use the INDEX files and `grep`.

## Startup (intake of a new session)

1. Confirm repository root, current branch and `git status --short --branch`. Before any state-changing step the worktree must be clean and the branch expected; otherwise stop and report.
2. Locate the session in `01-source-sessions/` (the number the user names, or the highest number without a corrected copy and without a hit in `05-timeline/SESSIONS.md`) and read it fully. If it is missing, empty, unreadable or ambiguous, stop and report.
3. Check the session against `format-session.md`: file name, `# ` heading on line 1, every in-world date as a fully bold line, consecutive number. Run `python scripts/validate.py` (or use the CI report). **A format violation or a changed source is a stop sign**: report exactly what is wrong; the user fixes the source (never you). A "not in manifest" warning means the user still has to run `--write-manifest`; say so.
4. Write down: session number, **title = heading line** (copied exactly), the in-world date lines (they decide the day files), the real-world date from the file name.
5. Check whether `02-corrected-sessions/` already has the copy. If so, follow "Already-processed session" in `rules.md` (R5) and use `python scripts/session_diff.py NNN`.
6. Test / dry-run / preview request: follow the test-mode rule in `rules.md` (R7); no writes of any kind.
7. Do not fetch or switch branches until you know it is safe and appropriate.

## Phase A - analyze and propose (no repository writes)

1. **Correct the text.** Prepare the complete corrected copy under R5: language corrections only; the heading line and the bold date lines identical to the source. Prepare a correction log: group recurring mechanical fixes, show before/after for meaningful phrasing changes, state explicitly when a category had no changes.
2. **Extract evidence** using `extraction-checklist.md`. Classify each candidate fact with the labels from `rules.md` R3. Combat: outcomes only.
3. **Review continuity.** Search existing records first (INDEX files, `grep`): NPC identities and IDs, categories, attitudes, party, places, groups, items, lore, the Hlbina file, the day file(s) of the in-world date(s), `timeline-short.md`, thread statuses, glossary names, contradictions, duplicates.
4. **Present and wait.** Present these parts, in this order, and say explicitly when a category has no supported changes (no filler content):
   1. corrected session: the complete text (or targeted amendments for an existing copy);
   2. complete correction log;
   3. characters: new or updated NPC profiles (new ID, category, group, status, role, attitude) with the register rows, and `party.md` if a player character is affected;
   4. timeline: for each in-world day the bullets for the date document (a new day: file name, heading subtitle, entry in `timeline.md`) and the story-relevant bullets for `timeline-short.md` ending with `(NNN)`;
   5. world information: the appropriate Hlbina thematic page (`hlbina/sprava.md`, `skupiny.md`, `miesta.md`, `pod-mestom.md`); update the key-event table in `hlbina.md` only if a major city event advanced; also locations, factions, items and lore;
   6. campaign threads: which threads change (new state, steps, claims, open questions), new thread proposals (next ID, theme) and, for every unaffected thread, a one-line reason;
   7. ambiguities and conflicts: unclear passages, contradictions, uncertain attributions or identities, deliberately excluded candidates, facts needing user confirmation, suspected typos in the title or names;
   8. change summary: files to be created or modified, plus a proposed branch name (non-test only);
   9. process report: files read; threads opened; files for which "no change" is claimed (read or covered by an INDEX entry); whether the scripts could be run.
   Give enough detail per file to review it. Then stop until the user approves explicitly.

## Phase B - apply approved changes only

1. Re-check `git status`; stop on unexpected state. Read `git-workflow.md`.
2. New session: fetch latest `main`, branch `session/NNN-short-title` from its head. Existing session fix: `fix/session-NNN-short-description`; documentation: `docs/...`.
3. Re-check the branch head and re-read each file before editing it.
4. Write the approved changes, in this order, only what was approved and only what the session touches:
   1. `02-corrected-sessions/` - the corrected copy (same file name).
   2. `05-timeline/dates/` - the bullets for each in-world day in the required format (`format-timeline.md`): one source line `<sub>Zdroj: [Sedenie NNN – Title](../../02-corrected-sessions/...)</sub>` after the bullets of the session; a new day gets a new file and an entry in `05-timeline/timeline.md`.
   3. `05-timeline/timeline-short.md` - the story-relevant bullets of the same days, ending with `(NNN)`.
   4. `03-characters/` - NPC profiles in `npc/` (`format-npc.md`), register rows in `README.md` (group table and alphabetical list), `party.md`.
   5. `04-world/` - `hlbina.md`, `locations.md`, `factions.md`, `items.md`, `lore.md` in the entry format of `format-world.md`, one source line per entry.
   6. `06-campaign/threads/` - update the touched threads; add new ones; set `Uzavretá` with `Výsledok` when a thread is resolved (`format-timeline.md`).
   7. Do not touch `01-source-sessions/`, the indexes or `source-manifest.sha256`.
5. Cite the corrected session everywhere (R9). Session title = the heading of the session file. Use the canonical names from `glossary.md`.
6. Commit in reviewable steps. If only part was approved, apply only that part and report what remains.

## Phase C - verify and open the PR

1. Run `python scripts/build_indexes.py` and `python scripts/validate.py`. Fix findings that belong to this change; report the rest.
2. Run `python scripts/session_diff.py NNN` and confirm the corrected copy differs from the source only by approved language corrections and has identical heading and date lines.
3. Still check by judgement what scripts cannot: every new or changed fact has a source, claims and conclusions are attributed, thread statuses follow the rules, no fact is repeated in several sections of an NPC profile, only relevant files changed. Inspect the final diff.
4. Open the PR to `main` with a summary and the checklist from `git-workflow.md`. Do not merge; wait for the user's explicit merge approval.
5. If scripts cannot be run, rely on the CI report and say so; never simulate script output.

## Report

Only verified outcomes: corrected session and log status; records created/updated; ambiguities and continuity issues; branch and commits; PR URL and state; checks performed and checks that could not be completed. Never claim a write, commit, branch or PR exists unless the operation succeeded and was verified.
