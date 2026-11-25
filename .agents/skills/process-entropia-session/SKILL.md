---
name: process-entropia-session
description: Process an Entropia D&D campaign session from source notes through language correction, evidence-based extraction, continuity review, structured chronicle updates, and a reviewable GitHub pull request. Use whenever the user asks to process, continue, correct, structure, or incorporate a session, or to update campaign records based on session notes.
---

# Process an Entropia session

## Purpose

Run the repeatable, evidence-based workflow for processing one D&D campaign session in the Entropia repository. The repository is the source of truth. Preserve the author's voice and the player's limited perspective. Do not invent facts or reveal DM-only information.

## Mandatory startup

1. Confirm the repository root and current Git branch.
2. Read the complete current versions of:
   - `00-project/AI-INSTRUCTIONS.md`
   - `00-project/conventions.md`
3. Read the relevant existing records before proposing changes. For NPC work, also read `03-characters/README.md` and `03-characters/TEMPLATE.md`. Inspect related party, location, faction, item, lore, timeline, and campaign-thread records as applicable.
4. Inspect the latest `main` state before starting a new change branch. Do not assume a previous conversation's repository snapshot is current.
5. Identify the requested session and locate its original file in `01-source-sessions/`. Read the entire source file. If it is missing, empty, unreadable, or ambiguous, stop and report the issue rather than reconstructing it.

## Phase A — Analyze and prepare; no repository writes

Do not write or modify repository files in this phase.

### 1. Correct the session text

Prepare a complete corrected copy according to the project rules:

- Correct only spelling, typos, grammar, punctuation, capitalization, and clearly linguistic phrasing errors.
- Preserve all events, chronology, facts, names, relationships, quantities, dialogue, descriptions, and cause-and-effect.
- Preserve the author's first-person voice, humor, irony, expressive wording, colloquialisms, and intentional stylistic choices.
- Do not summarize, restructure, add context, remove repetition, normalize dates, or rewrite for literary effect.
- Preserve every date exactly as it appears in the source.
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
- one-heading-per-in-world-day timeline structure;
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
5. the proposed branch name and concise change summary.

Then stop and wait for explicit user approval. Approval to correct text is not automatically approval to merge. If the user requests changes, revise the proposal and seek approval again where needed.

## Phase B — Apply only approved changes

After explicit approval of the proposed repository changes:

1. Fetch the latest `main` and create a new branch from that exact head:
   `session/NNN-short-title`.
2. If the task is a correction to an existing session record rather than processing a new session, use `fix/session-NNN-short-description`. For documentation or maintenance, follow the branch naming rules in the project instructions.
3. Re-check the branch head and relevant files before writing.
4. Write the approved complete corrected copy to `02-corrected-sessions/` using the corresponding session filename.
5. Apply only the approved, evidence-supported changes to affected structured records. Keep all updates for this session in this same branch and PR.
6. Keep each fact traceable to its original source session. Source references in structured records must point to `01-source-sessions/`, not corrected copies.
7. Do not edit source-session file contents. Do not reformat or rewrite unrelated files.
8. Make reviewable commits on the working branch. Never commit directly to `main`.

If the user approves only part of the proposed changes, apply only that part and clearly report what remains unapplied.

## Phase C — Verify and prepare pull request

Before opening a PR:

- Compare the working branch with the latest `main`.
- Confirm the source file in `01-source-sessions/` is unchanged (including its Git blob/content).
- Confirm the corrected copy contains only approved language-level corrections and preserves structure, content, and dates.
- Check every new or changed structured fact has an original source-session reference.
- Check relative Markdown links and cross-references resolve.
- Check NPC IDs, category folders, and the NPC register remain synchronized.
- Check timeline date headings are not duplicated.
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
