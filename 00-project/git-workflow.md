# Git workflow

Read this only when branching, committing, opening a pull request or merging. General rules: `rules.md`.

## Preflight

Before any state-changing operation verify the repository root, the current branch and a clean worktree (`git status --short --branch`). On unexpected or ambiguous state stop and report; never reset, clean, overwrite or discard local changes. Verify real Git state before reporting success.

## Branches

- `main` is the stable approved chronicle. Never commit or push to it directly.
- Fetch the latest `main` and branch from that exact head. Never base a new session branch on an older session branch.
- One branch and one pull request per processed session: `session/NNN-short-title` (lowercase, hyphen-separated slug), e.g. `session/012-navrat-do-hlbiny`.
- `fix/session-NNN-short-description` for corrections to already-processed sessions; `docs/short-description` for project documentation or convention changes; `chore/short-description` for technical or repository maintenance.
- Keep the corrected copy and every related update (NPC profiles and register, world records, timeline, active threads, other affected records) together. Do not split one session across branches or pull requests, and do not merge a partial session.

## Commits and pull request

- Make reviewable commits on the working branch.
- Before opening the PR run `python scripts/validate.py` and inspect the final diff (do not rely only on exit codes). Confirm that all changes are in scope.
- Open the PR from the working branch to `main`. Description: concise summary plus this checklist:
  - [ ] Approved corrected session copy is included, when applicable (heading and in-world date lines identical to the source).
  - [ ] All related records are included: date documents and `timeline-short.md`, NPC profiles and register, `party.md`, `04-world/` files, campaign threads.
  - [ ] Every new or changed structured fact has a source-session reference.
  - [ ] Relative links and cross-references have been checked (`validate.py`).
  - [ ] `01-source-sessions/` and `source-manifest.sha256` are unchanged by this PR (`validate.py`; the user adds sessions in a separate PR).
  - [ ] Corrected-session files contain only permitted language corrections (`session_diff.py`).
  - [ ] No unrelated files or records were changed.
  - [ ] Indexes regenerated (`build_indexes.py`, includes `05-timeline/SESSIONS.md`).
  - [ ] Date document and `timeline-short.md` updated (the session is covered in both; `validate.py`).
- The PR is the review and approval boundary. Do not merge until the user explicitly approves the merge.

## Merge

- Use GitHub's **Create a merge commit**. Do not use **Squash and merge** or **Rebase and merge** for session pull requests: they do not preserve branch topology and commit sequence.
- The merge commit is the historical checkpoint for that session (the repository state after the session can be inspected by checking it out). The branch may be deleted after merge; the commits stay reachable from the merge commit.
- If `main` advances while the PR is under review, update the branch from the latest `main` and re-run the checks. Do not force-push shared history without an explicit reason and approval.

## Repository protection

Branch protection or a ruleset for `main` should block direct pushes and require PRs. These are GitHub settings, not documentation: report them as enabled only after checking the actual configuration.
