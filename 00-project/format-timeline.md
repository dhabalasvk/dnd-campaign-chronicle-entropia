# Format - timeline and active threads

General rules: `rules.md`. Files: `05-timeline/timeline.md` (index only), `05-timeline/dates/*.md`, `06-campaign/active-threads.md`.

## Timeline

- `timeline.md` is a navigation index. The events live in `05-timeline/dates/`, **exactly one file per known in-world day**, with a stable name such as `1499-eleint-25.md`. Undated events go to `dates/unknown.md`.
- If several sessions cover the same in-world day, append to the existing file under its existing date heading. Create a new date file only for a genuinely new in-world day and add it to the index in the same change. Never create session-specific date files or subheadings, or duplicate date files.
- A date document is a readable chronological narrative, not a session index, database or metadata table. Write consecutive, concise bullets that read naturally, without repeated labels such as "Udalosť", "Stav", "Zúčastnené postavy", "Miesto", "Zdroj".
- Mention characters and places naturally and link to their records where useful (from `dates/`: `../../03-characters/...`, `../../04-world/...`).
- Put source links discreetly at the end of a bullet or group of bullets; every event must trace to `01-source-sessions/`.
- Preserve uncertainty in the wording: attribute claims, interpretations and suspicions to who expressed them.
- Use in-world dates exactly as given; never calculate or invent a missing one. Keep real-world session dates separate from in-world dates.
- Keep the known order of events; do not imply precise order the source does not establish.
- No detailed combat sequences, tactics or individual attacks: record the outcome and consequences only (applies retroactively).

## Active threads (`06-campaign/active-threads.md`)

A concise snapshot of significant ongoing objectives, investigations, leads and unresolved questions - not an event-by-event narrative. Use `06-campaign/INDEX.md` (one line per thread: title, status, last session) to find threads and read only the affected blocks.

- For each thread distinguish confirmed events, NPC claims, party theories and unknowns. Include the last known state and links to relevant character, location, faction, item, lore and source-session records.
- Statuses: **Aktívna** only when the notes confirm the party is pursuing it; **Otvorená** for unresolved matters with no confirmed current activity; **Uzavretá** when later evidence resolves the core question.
- After every processed session review every thread, even when no change seems likely (use the index to see which threads the session touches, then check the rest by status and last-session value). Update the last known state, new evidence, claims, theories, leads and answers.
- Move resolved threads to the **Uzavreté línie** section with a concise resolution and source references; never delete them.
- Do not assume an unresolved thread is still pursued unless the notes say so. Do not duplicate the timeline; link to the relevant date documents.
- Layout: each thread has its own heading and states its status (`Aktívna` / `Otvorená` / `Uzavretá`) in the first lines of its block; resolved threads sit under the `Uzavreté línie` section. `scripts/build_indexes.py` reads headings, status words and the highest session number linked in each block to build `06-campaign/INDEX.md`.
