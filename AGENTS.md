# Repository guidance for AI agents

This repository maintains the player-facing D&D 5e campaign chronicle **Entropia**.

## Required project context

1. Before working, read `00-project/AI-INSTRUCTIONS.md` and `00-project/conventions.md` in full.
2. Treat those documents and the repository contents as the source of truth. Do not rely on remembered or conversational copies when repository versions are available.
3. For NPC work, also read `03-characters/README.md` and `03-characters/TEMPLATE.md`. For other work, read the relevant registers and existing records before proposing changes.
4. Never edit the contents of `01-source-sessions/`. Corrected copies belong in `02-corrected-sessions/`.

## Skill routing

- When the user asks to process, continue, correct, structure, or incorporate a new or existing Entropia session, use the `process-entropia-session` skill if it is available.
- This includes preparing a corrected session, extracting facts, updating structured records, and preparing the session branch and pull request.
- If the skill is unavailable, follow `00-project/AI-INSTRUCTIONS.md` and `00-project/conventions.md` directly; do not claim that the skill was loaded.
- For unrelated repository tasks, do not invoke the session-processing skill unnecessarily. For timeline work, read the timeline index and every affected date document; preserve one file per in-world day. For timeline work, read the timeline index and every affected date document; preserve one file per in-world day.

## Approval and safety boundaries

- Show the complete proposed corrected session and correction log and wait for the user's explicit approval before writing session-related content to the repository.
- If a corrected session already exists, compare it with the source first and propose only specific remaining language errors or unintended deviations; do not automatically produce a competing full rewrite.
- In test, dry-run, or preview mode, make no file, Git, or remote-state changes. First identify the rules and materials reviewed, then present evidence-based proposals and uncertainty classifications. Do not propose a branch or commit unless requested.
- Verify repository root, current branch, and a clean worktree before state-changing operations. Stop on unexpected or ambiguous Git state; never reset, clean, overwrite, or discard local changes.
- Compare dates directly in source and corrected files. Never infer a missing date from differing formats or convert/normalize dates; quote both excerpts when uncertain.
- Do not treat approval of wording as approval to merge. Never merge a pull request without explicit merge approval.
- Keep all changes for one processed session in one session branch and one pull request, following the project workflow.
- Preserve the user's editorial constraints: no invented campaign facts, no DM-only information, and no content or structural edits to corrected session copies beyond permitted language corrections.
- Verify actual Git state and file contents before reporting that an operation succeeded.
