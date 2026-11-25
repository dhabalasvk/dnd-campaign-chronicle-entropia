---
name: process-entropia-session
description: Process an Entropia D&D campaign session from source notes through language correction, evidence-based extraction, continuity review, structured chronicle updates, and a reviewable GitHub pull request. Use whenever the user asks to process, continue, correct, structure, or incorporate a session, or to update campaign records based on session notes.
---

# Process an Entropia session

Workflow only. Rules live in `00-project/rules.md`; do not restate them here. Hard rules are in `AGENTS.md`.

## Load (selectively)

Always: `00-project/rules.md` and `references/extraction-checklist.md` (next to this file).
Load when needed: `format-npc.md` (NPC work), `format-world.md` (world/party records), `format-timeline.md` (timeline, threads), `git-workflow.md` (only in Phase B/C).
Do not read the whole repository; use the INDEX files and `grep`.

## Startup

1. Confirm repository root, current branch and `git status --short --branch`. Before any state-changing step the worktree must be clean and the branch expected; otherwise stop and report.
2. Locate the session in `01-source-sessions/` and read it fully. If it is missing, empty, unreadable or ambiguous, stop and report.
3. Check whether `02-corrected-sessions/` already has the copy. If so, follow "Already-processed sessions" in `rules.md` (R5) and use `python scripts/session_diff.py NNN`.
4. Test / dry-run / preview request: follow the test-mode rule in `rules.md` (R7); no writes of any kind.
5. Do not fetch or switch branches until you know it is safe and appropriate.

## Phase A - analyze and propose (no repository writes)

1. **Correct the text.** New session: prepare the complete corrected copy under R5. Prepare a correction log: group recurring mechanical fixes, show before/after for meaningful phrasing changes, state explicitly when a category had no changes.
2. **Extract evidence** using `extraction-checklist.md`. Classify each candidate fact with the labels from `rules.md` R3.
3. **Review continuity.** Search existing records first (INDEX files, `grep`): NPC identities and IDs, categories and attitudes, locations, factions, items, lore, party, the date file(s) for the in-world day(s), thread statuses, NPC personal timelines, contradictions, duplicates, stale links. Combat: outcomes only.
4. **Present and wait.** Present these seven parts, in this order, and say explicitly when a category has no supported changes (no filler content):
   1. corrected session: the complete text (or targeted amendments for an existing copy);
   2. complete correction log;
   3. characters: new or updated records and register changes;
   4. timeline: new or updated day-based events and NPC personal timelines;
   5. world information: locations, factions, items, lore (and party, if affected);
   6. ambiguities and conflicts: unclear passages, contradictions, uncertain attributions or identities, deliberately excluded candidates, facts needing user confirmation;
   7. change summary: files to be created or modified, plus a proposed branch name (non-test only).
   Give enough detail per file to review it. Then stop until the user approves explicitly.
   8. process report: files read; threads opened; each unaffected thread with a one-line reason; files for which "no change" is claimed (must have been read or covered by an INDEX entry); whether the scripts could be run.

## Phase B - apply approved changes only

1. Re-check `git status`; stop on unexpected state. Read `git-workflow.md`.
2. New session: fetch latest `main`, branch `session/NNN-short-title` from its head. Existing session fix: `fix/session-NNN-short-description`; documentation: `docs/...`.
3. Re-check the branch head and re-read each file before editing it.
4. Write the approved corrected copy (or only the approved targeted corrections). Apply the approved, evidence-supported changes to affected records, keeping everything for the session in this branch. Source references point to `01-source-sessions/`.
5. Do not touch source-session contents or unrelated files. Commit in reviewable steps. If only part was approved, apply only that part and report what remains.

## Phase C - verify and open the PR

1. Run `python scripts/build_indexes.py` and `python scripts/validate.py`. Fix findings that belong to this change; report the rest.
2. Run `python scripts/session_diff.py NNN` and confirm the corrected copy differs from the source only by approved language corrections and has identical dates.
3. Still check by judgement what scripts cannot: every new or changed fact has a source, thread statuses follow the rules, only relevant files changed. Inspect the final diff.
4. Open the PR to `main` with a summary and the checklist from `git-workflow.md`. Do not merge; wait for the user's explicit merge approval.
5. If scripts cannot be run, rely on the CI report and say so.

## Report

Only verified outcomes: corrected session and log status; records created/updated; ambiguities and continuity issues; branch and commits; PR URL and state; checks performed and checks that could not be completed. Never claim a write, commit, branch or PR exists unless the operation succeeded and was verified.
