---
name: process-entropia-session
description: Process an Entropia D&D campaign session from source notes through language correction, evidence-based extraction, continuity review, structured chronicle updates, and a reviewable GitHub pull request. Use whenever the user asks to process, continue, correct, structure, or incorporate a session, or to update campaign records based on session notes.
---

# Process an Entropia session

## Purpose

Run the repeatable, evidence-based workflow for processing one D&D campaign session in the Entropia repository. The repository is the source of truth. Preserve the author's voice and the player's limited perspective. Do not invent facts or reveal DM-only information.

## Mandatory startup

1. Confirm the repository root and current Git branch.
2. Inspect `git status --short --branch`. Before any state-changing operation, verify that the working tree is clean and the branch is expected for the task. If state is ambiguous, unexpected, or contains local changes, stop and report it. Never discard, overwrite, reset, or clean user changes.
3. Read the complete current versions of:
   - `00-project/AI-INSTRUCTIONS.md`
   - `00-project/conventions.md`
4. Read the relevant existing records before proposing changes. For NPC work, also read `03-characters/README.md` and `03-characters/TEMPLATE.md`. Inspect related party, location, faction, item, lore, timeline, and campaign-thread records as applicable.
5. Inspect the latest `main` state before starting a new change branch. Do not assume a previous conversation's repository snapshot is current. Do not fetch or switch branches until preflight confirms it is safe and appropriate.
6. Identify the requested session and locate its original file in `01-source-sessions/`. Read the entire source file. If it is missing, empty, unreadable, or ambiguous, stop and report the issue rather than reconstructing it.

### Already-processed sessions

Before preparing corrected text, check whether the corresponding file already exists in `02-corrected-sessions/`.

- If it exists, compare the complete source and corrected files first. Treat the existing corrected copy as the editorial baseline.
- Identify only actual remaining language errors and unintended deviations from the source. Preserve wording, information, dates, structure, and meaning that are already correct.
- Do not automatically generate a third, competing full-text version or redo accepted corrections. Present targeted amendments with exact before/after excerpts. Show the full text only if requested or necessary for safe review.
- If the corrected copy is sound, say so and propose no text changes. Continue only with requested continuity review or structured-record work.
- Classify follow-up work as a correction to an existing session; use `fix/session-NNN-description` if a branch is needed.

### Test mode

When the user requests a test, dry run, preview, or says not to change files:

- Do not write, stage, commit, fetch, push, create a branch, open a PR, or otherwise change repository or remote state.
- First report which project rules, skill references, source files, and existing records were loaded; then present the review and proposed changes with reasons and evidence.
- Separate confirmed events/facts, attributed claims, character or party beliefs/interpretations, and unknown or unresolved information.
- For an already-processed session, follow the targeted-comparison rules above; do not reproduce a competing corrected copy by default.
- Do not propose a branch name or commit unless explicitly requested. State that no files were changed.

## Phase A — Analyze and prepare; no repository writes

Do not write or modify repository files in this phase.

### 1. Correct the session text

For a new session with no corrected copy, prepare a complete corrected copy. For an already-processed session, follow **Already-processed sessions** and propose only targeted corrections.

- Correct only spelling, typos, grammar, punctuation, capitalization, and clearly linguistic phrasing errors.
- Preserve all events, chronology, facts, names, relationships, quantities, dialogue, descriptions, and cause-and-effect.
- Preserve the author's first-person voice, humor, irony, expressive wording, colloquialisms, and intentional stylistic choices.
- Do not summarize, restructure, add context, remove repetition, normalize dates, or rewrite for literary effect.
- Inspect dates directly in both source and corrected files. For a new copy, preserve each date exactly as it appears in the source. For an existing copy, do not call a date missing merely because it uses a different form. Never convert, normalize, infer, add, or remove dates. If correspondence is uncertain, quote the exact excerpts from both files and flag the discrepancy without silently resolving it.
- If a sentence is ambiguous and correction would require guessing, leave it unchanged and flag it.
- Keep the original source file immutable.

Prepare a correction log. Group recurring mechanical fixes where useful, but show before/after examples for meaningful phrasing changes. State explicitly when a correction category had no changes.

### 2. Extract evidence, not assumptions

Read `references/extraction-checklist.md` and use it while reviewing the session.

For every candidate fact, classify it as one of:

- confirmed event/fact;
- reported claim, attributed to its speaker/source;
- belief, suspicion, or interpretation, attributed to the character who holds it;
- unknown, unresolved, or contradictory.

Do not promote NPC claims, rumors, or Gorim's/party's theories into confirmed facts. Do not use outside D&D lore, rules, web sources, or genre conventions to fill gaps. Do not infer hidden motives, identities, future events, or DM-only information.

Remember:
- Gorim is the dwarf wizard and narrator. First-person narration refers to Gorim.
- Kalten is a paladin and Tristan is a barbarian.
- Gorim, Kalten, and Tristan are player characters, never NPCs.
- Preserve which party member observed, said, knew, or did something when the source distinguishes them.

### 3. Review continuity and identify affected records

Search the existing repository before proposing a new entity or record.

Check:
- existing NPC identities and stable IDs; do not merge uncertain identities;
- NPC categories and attitude toward the party, with evidence and explicit/inferred distinction;
- locations, factions, significant items, lore, and party information;
- one-file-per-in-world-day timeline structure, with the main timeline file acting only as an index;
- active-thread statuses: `Aktívna` only when the party is confirmed to pursue it, `Otvorená` when unresolved without confirmed current activity, and `Uzavretá` when resolved;
- relevant NPC personal timelines;
- contradictions, duplicate facts, missing evidence, and stale links.

Do not add blow-by-blow combat details to NPC profiles or the campaign timeline. Record only outcomes and consequential information there; preserve the full session narrative in the corrected copy.

### 4. Present the proposal and wait

Before any repository write, present:

1. the complete corrected session text;
2. the correction log;
3. proposed changes to each affected structured file, with enough detail to review them;
4. ambiguities, contradictions, uncertain identities, and unsupported candidates deliberately excluded;
5. a concise change summary. Give a proposed branch name only for a non-test change that will use a branch; do not propose branch creation or commits in test mode.

Then stop and wait for explicit user approval before any repository write. Approval to correct text is not automatically approval to merge. If the user requests changes, revise the proposal and seek approval again where needed.

## Phase B — Apply only approved changes

After explicit approval of the proposed repository changes:

1. Recheck `git status --short --branch`. If state is unexpected or ambiguous, stop and report it; never reset, clean, or overwrite local changes.
2. For a new, unprocessed session, fetch the latest `main` and create a branch from that exact head: `session/NNN-short-title`.
3. For a follow-up correction to an existing processed session, use `fix/session-NNN-short-description`. For documentation-only changes, use `docs/description`. Follow project naming rules for other maintenance work.
4. Re-check the branch head and relevant files before writing.
5. For a new session, write the approved complete corrected copy to `02-corrected-sessions/`. For an existing corrected copy, apply only approved targeted corrections; do not replace it wholesale unless explicitly required and approved.
6. Apply only the approved, evidence-supported changes to affected structured records. Keep all updates for this session in this same branch and PR.
7. Keep each fact traceable to its original source session. Source references in structured records must point to `01-source-sessions/`, not corrected copies.
8. Do not edit source-session file contents. Do not reformat or rewrite unrelated files.
9. Make reviewable commits on the working branch. Never commit directly to `main`.

If the user approves only part of the proposed changes, apply only that part and clearly report what remains unapplied.

## Phase C — Verify and prepare pull request

Before opening a PR:

- Compare the working branch with the latest `main`.
- Confirm the source file in `01-source-sessions/` is unchanged (including its Git blob/content).
- Confirm the corrected copy contains only approved language-level corrections and preserves structure, content, and dates.
- Check every new or changed structured fact has an original source-session reference.
- Check relative Markdown links and cross-references resolve.
- Check NPC IDs, category folders, and the NPC register remain synchronized.
- Check there is exactly one date document per in-world day, that the index links to every date document, and that date-document relative links resolve.
- Check active-thread statuses and closed-thread history follow the project rules.
- Confirm only files relevant to the approved session changes were modified.
- Inspect the final diff; do not rely solely on a successful command exit code.

Open a pull request from the working branch to `main`. Include a concise summary and the review checklist from the project instructions. Do not merge it. Wait for the user's explicit approval to merge.

## Reporting

Report only verified outcomes:
- corrected session and correction-log status;
- structured records created or updated;
- ambiguities and continuity issues;
- branch name and commit(s);
- PR URL and state, if a PR was successfully created;
- verification performed and any checks that could not be completed.

Never claim a write, commit, branch, or PR exists unless the relevant operation succeeded and was verified.
