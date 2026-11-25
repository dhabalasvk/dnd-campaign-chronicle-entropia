# Session extraction and continuity checklist

Use this checklist when processing a session. It supplements, and never overrides, `00-project/AI-INSTRUCTIONS.md` and `00-project/conventions.md`.

## Source and narrative

- [ ] Read the complete original source session.
- [ ] Check whether a corrected copy already exists; if so, compare it with the source before proposing text changes and use it as the baseline.
- [ ] Keep the original source immutable.
- [ ] Preserve the author's structure, voice, dates, chronology, and all content in the corrected copy.
- [ ] Make language-level corrections only.
- [ ] For an existing corrected copy, propose only specific remaining errors or unintended deviations; do not produce a competing full rewrite by default.
- [ ] Flag ambiguous passages instead of guessing.
- [ ] Prepare a complete correction log.

## Dates

- [ ] Inspect date strings directly in both source and corrected files.
- [ ] Do not call a date missing just because the files use different forms.
- [ ] Do not convert, normalize, infer, add, or remove dates.
- [ ] If a date discrepancy or correspondence is uncertain, quote the exact excerpts from both files and flag it without guessing.

## Test / dry-run mode

- [ ] Make no file, Git, or remote-state changes, including fetch, branch creation, staging, commits, pushes, or PRs.
- [ ] First identify the project rules, skill references, source files, and existing records reviewed.
- [ ] Present proposals with reasons and evidence; do not create a competing corrected copy for an already-processed session.
- [ ] Distinguish confirmed events, attributed claims, character/party interpretations, and unknowns.
- [ ] Do not suggest a branch or commit unless the user requests that planning.
- [ ] State explicitly that no files were changed.

## Git preflight and branch choice

- [ ] Before state-changing Git or file operations, confirm repository root, current branch, and a clean working tree.
- [ ] Stop and report unexpected or ambiguous state; never reset, clean, overwrite, or discard user changes.
- [ ] New, unprocessed session: `session/NNN-short-title`.
- [ ] Follow-up correction to an existing processed session: `fix/session-NNN-description`.
- [ ] Documentation-only changes: `docs/description`.

## Evidence quality

For each candidate detail, ask:

- [ ] Is this directly narrated as an event, or merely reported by someone?
- [ ] Who made the claim, and is the speaker identifiable?
- [ ] Is this a character's belief, suspicion, memory, or interpretation?
- [ ] Does the source establish this as true independently?
- [ ] Is the detail unknown or contradicted elsewhere?
- [ ] Does it describe what the player characters could know, rather than DM-only information?
- [ ] Is the correct party member attributed?

Do not record an inference as fact. If uncertain, preserve the uncertainty or ask the user.

## Entity and world extraction

- [ ] Search existing records before creating a new NPC, location, faction, item, or lore entry.
- [ ] Keep uncertain identities separate.
- [ ] Preserve stable NPC IDs.
- [ ] Keep Gorim, Kalten, and Tristan in the party record, never in the NPC register.
- [ ] Assess NPC importance cumulatively, not from one dramatic appearance.
- [ ] Assess NPC attitude toward the party using the project's defined scale; state whether explicit or inferred and cite evidence.
- [ ] For significant items, capture last known status and holder/location only when supported.
- [ ] Keep city-specific Hlbina information in its dedicated record and link rather than duplicate.

## Timeline and campaign state

- [ ] Add events to the existing `05-timeline/dates/` file for the in-world day; reuse its date heading.
- [ ] If the date is new, create one date file and update the `05-timeline/timeline.md` index.
- [ ] Use `dates/unknown.md` when the in-world date is not established.
- [ ] Do not invent or calculate missing in-world dates.
- [ ] Preserve known event order without inventing precision.
- [ ] Keep NPC personal timelines concise and limited to events involving that NPC.
- [ ] Record combat outcomes and consequences, not blow-by-blow sequences, in structured records.
- [ ] Review every relevant campaign thread.
- [ ] Use `Aktívna` only for a thread the party is confirmed to pursue.
- [ ] Keep unresolved but not currently pursued threads `Otvorená`.
- [ ] Move resolved threads to `Uzavreté línie` with concise resolution and source references.

## Repository quality

- [ ] Every new or changed structured fact has a source-session reference.
- [ ] Source links point to `01-source-sessions/`.
- [ ] Relative links resolve, including date-document links from the deeper `05-timeline/dates/` directory.
- [ ] Registers and individual records are synchronized.
- [ ] No unrelated records were rewritten.
- [ ] Original source file remains unchanged.
- [ ] Corrected copy contains no content or structural edits.
