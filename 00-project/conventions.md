# Project conventions

These conventions define how the Entropia campaign chronicle is written, organized, and maintained.

## 1. Language and editorial style

- Project documentation and structured records are written in Slovak, unless a proper name or source quotation requires another language.
- Keep the author's original narrative voice in corrected session notes.
- Correct grammar, spelling, typos, punctuation, capitalization, and clearly faulty phrasing.
- In `02-corrected-sessions/`, make only linguistic corrections: no content additions or deletions, no structural changes, no added context, and no date normalization.
- Preserve all dates exactly as they appear in the source, including Gregorian dates in parentheses (for example `(23.9.1499)`).
- Do not change meaning, facts, chronology, emphasis, characterization, or tone.
- Preserve humor, irony, expressive language, colloquialisms, and intentional informal wording.
- Do not summarize or embellish session notes.
- Keep dialogue distinguishable from narration.
- If a correction requires guessing what the author meant, do not guess. Record the ambiguity for review.

## 1.1. Adventuring party and narrator

The chronicle is narrated from the perspective of **Gorim**, the player's character, a dwarf wizard. The other player characters are **Kalten**, a paladin, and **Tristan**, a barbarian.

- First-person narration refers to Gorim and describes his actions, observations, thoughts, opinions, and experiences.
- Gorim, Kalten, and Tristan are player characters and members of the adventuring party; they are not NPCs.
- All other characters in the notes are treated as NPCs unless the user explicitly clarifies otherwise.
- Do not add the three player characters to the NPC register or assign `npc-XXX` identifiers.
- Attribute actions, statements, knowledge, and opinions to the correct party member whenever the source makes this clear.
- Gorim's assumptions or opinions are recorded as his perspective, not as objective confirmation.

## 2. File and folder conventions

- Use Markdown (`.md`) for project documents.
- Use UTF-8 encoding.
- Use LF line endings where possible.
- Use descriptive filenames. Session files use `NNN-DD.MM.YYYY-title.md`, for example `001-23.12.2020-Uvodne_slovo_od_Dungeon_Mastera.md`.
- Use lowercase folder names and hyphens for newly created technical identifiers and filenames, unless an established naming convention already exists.
- Do not change the contents of existing source-session files. Filename normalization may be performed when explicitly approved by the user; update all cross-references at the same time.
- Keep one main subject per structured record where practical.

### Main folders

| Path | Purpose |
|---|---|
| `00-project/` | Instructions and conventions |
| `01-source-sessions/` | Original, immutable session notes |
| `02-corrected-sessions/` | Corrected copies of session notes |
| `03-characters/` | NPC and character records |
| `04-world/` | Locations, factions, items, and lore |
| `05-timeline/` | In-world chronological events |
| `06-campaign/` | Current campaign state and active story threads |

## 3. Session files

- The contents of files in `01-source-sessions/` are the primary evidence and must remain unchanged. Their filenames may be normalized only with explicit user approval.
- Put corrected copies in `02-corrected-sessions/`.
- Use the same standardized filename for the corrected copy to make the relationship obvious.
- A corrected file contains the complete corrected session, not a summary or excerpt.
- Preserve the source's structure and all content; only language-level corrections are allowed.
- Preserve every date exactly as written in the source, including parenthetical Gregorian dates. Do not convert, standardize, add, or remove dates.
- Do not add unsupported headings, dates, scene descriptions, or context.
- If the source contains an unclear passage, preserve it as faithfully as possible and note the issue separately.

## 4. Source references

Use the original session filename as the source reference in structured records.

Recommended format:

`Zdroj: [031-12.10.2021-Konecne_v_taverne.md](../01-source-sessions/031-12.10.2021-Konecne_v_taverne.md)`

Adapt the relative path to the location of the file containing the reference.

- Every character, location, faction, item, lore, and timeline entry must include at least one source reference.
- When an entry is supported by multiple sessions, list all relevant sources.
- A source reference shows where the information appears; it does not automatically mean that every statement in the source is objectively true.
- Attribute rumors, claims, and opinions to the person or group that expressed them.

## 5. Information status

Use explicit wording to distinguish evidence levels. Recommended labels:

- **Potvrdené:** directly established by events or unambiguous narration in the notes.
- **Tvrdenie:** information reported by an NPC or another character.
- **Domnienka:** suspicion, theory, or interpretation held by a character or the party.
- **Neznáme:** not established by the available source material.
- **Rozpor:** conflicting accounts or notes that cannot currently be reconciled.

Do not use **Potvrdené** for rumors, NPC claims, or player-character theories unless other source material independently confirms them.

## 6. Character records

- Create one Markdown file per NPC.
- Assign a stable ID in the format `npc-001`, `npc-002`, and so on.
- Never reuse an ID, even if a character is removed from the active register.
- Keep the register in `03-characters/README.md`.
- Group character files into `major/`, `important/`, or `minor/`.
- Importance is an organizational classification, not a statement about a character's power, morality, or hidden role.
- Move a file between categories if necessary, but keep its ID unchanged.
- Do not create a separate record for an uncertain duplicate; flag the possible identity instead.

### Recommended character template

```markdown
# Meno postavy

- **ID:** npc-001
- **Kategória:** major / important / minor
- **Iné mená:**
- **Prvý známy výskyt:**
- **Posledný stav:** known status based on the notes; otherwise unknown

## Opis
Only details explicitly present in the source notes.

## Známe informácie
Information available to the player/character. Attribute claims to their source.

## Interakcie s družinou
Relevant interactions described in the sessions.

## Časová os
Important appearances or events involving this character, with in-world dates and session references.

## Otvorené otázky
Unresolved identity, contradictory descriptions, or other uncertainty.

## Zdroje
- [Session filename](../../01-source-sessions/session-filename.md)
```

Omit empty sections when they add no value. Do not fill them with guesses.

### Combat records

- In character profiles and the campaign timeline, do not describe detailed combat sequences, tactics, or individual attacks. Record only the outcome of a fight and any consequential information. This rule applies retroactively to all sessions already processed and to all future sessions. Corrected session narratives remain complete and are not shortened by this rule.

- Add a concise `Časová os` section when an NPC appears in multiple sessions or has a meaningful sequence of events worth tracking.
- List only events directly involving that NPC or materially changing their known status.
- Order entries by in-world date. Each entry contains a date (or `Dátum neznámy`), a short description, and a link to the source session.
- Do not duplicate the full campaign timeline in every NPC profile.
- Do not invent activity or whereabouts between appearances.
- For a one-off NPC, include the section only if it adds useful chronological context; otherwise omit it.

## 7. World records

Keep the following files as focused registers:

- `04-world/locations.md` – register of locations.
- `04-world/hlbina.md` – dedicated record for Hlbina, the campaign's central city.
- `04-world/factions.md` – organizations, groups, orders, and factions.
- `04-world/items.md` – significant objects, artifacts, equipment, and other notable items.
- `04-world/lore.md` – cosmology, magic phenomena, broader history, religions, threats, and other general setting information explicitly present in the notes.
- `03-characters/party.md` – overview of player characters, separate from the NPC register.
- `06-campaign/active-threads.md` – current campaign state, significant investigations, leads, and unresolved questions.

For each entry, use a consistent structure:

```markdown
## Názov

- **Stav:** Potvrdené / Tvrdenie / Domnienka / Neznáme / Rozpor
- **Popis:** Only what the source supports.
- **Súvisiace záznamy:** Links to relevant project records, if any.
- **Zdroje:** Links to the original session files.
```

Do not add generic D&D setting information unless it is explicitly present in the campaign notes.

## 8. Campaign timeline

- `05-timeline/timeline.md` is a readable chronological narrative of events in the campaign world, not a session index, event database, or list of metadata fields.
- Organize the timeline by **in-world day**: one heading per date, with that day's events listed underneath in their chronological order.
- There must be exactly one main date heading for each in-world day, regardless of how many session notes cover that day.
- Combine events from different session notes under the same in-world date, appending later events to the existing date section in chronological order. Never create duplicate main headings for the same date or session-specific subheadings just to separate sessions.
- If a date is unknown, use a clearly labelled `Dátum neznámy` heading and place it where chronology supports; do not guess a date.
- Use consecutive, concise bullet points. Write naturally, explaining what happened without repetitive labels such as `Udalosť`, `Stav`, `Zúčastnené postavy`, `Miesto`, or `Zdroj`.
- Mention characters and places naturally in the prose and link to their profiles or location records when useful.
- Put source links discreetly at the end of the relevant bullet or group of bullets. Every event still needs a traceable source.
- Attribute claims, interpretations, and suspicions in the prose itself. Do not add a status field to every bullet.
- Use only in-world dates from the notes. Never calculate or invent missing dates.
- Preserve the known order of events, but do not imply a precise sequence when the source does not establish one.
- Keep real-world session/play dates separate from in-world dates in the timeline and structured records. In corrected session copies, however, preserve the source's date wording and parenthetical Gregorian dates exactly; do not normalize them.

## 9. Linking and cross-references

- Use relative Markdown links for files within this repository.
- Link to existing character and world records instead of duplicating their full descriptions.
- Check that a target file exists before adding a link.
- Do not create links to files that have not yet been created.
- Keep source links pointed at `01-source-sessions/`, not at corrected copies, when documenting evidence.

## 10. Handling contradictions and uncertainty

- Never silently resolve contradictions between sessions.
- Record both accounts and cite both sources.
- Distinguish a change in circumstances from a genuine contradiction when the notes make that distinction clear.
- If the distinction is not clear, flag it for the user.
- Keep uncertain character identities separate until there is sufficient evidence to connect them.
- Do not turn missing information into a negative fact.

## 11. Change management

- Never modify the contents of files in `01-source-sessions/`. User-approved filename normalization is allowed only if original blob contents are preserved and all cross-references are updated.
- Before any repository write for a session, show the complete proposed corrected text and correction log to the user and wait for explicit approval.
- Make the smallest reasonable set of changes for each session.
- Commit the corrected session and all related structured updates for that session together in one Git commit.
- Do not rewrite unrelated records or reformat the entire repository without a reason.
- Keep the character register and individual character files synchronized.
- Summarize created and modified files after each batch.
- Report any operation that could not be completed; do not imply that it succeeded.


## 12. Player characters

- Keep Gorim, Kalten, and Tristan in `03-characters/party.md`; they are player characters, not NPCs.
- Do not assign them `npc-XXX` identifiers or list them in the NPC register.
- Record only established character details. Keep personal abilities, equipment, relationships, history, and goals distinct from assumptions or incomplete recollections.
- The party file is a concise overview, not a substitute for session narratives or item records.

## 13. Active campaign threads

- Maintain `06-campaign/active-threads.md` as a concise snapshot of significant ongoing objectives, investigations, leads, and unresolved questions.
- For each thread, distinguish confirmed events, NPC claims, party theories, and unknowns.
- Include the last known state and links to relevant character, location, faction, item, lore, and source-session records.
- Update or close a thread when later sessions establish a change. Do not assume that an unresolved thread is still actively pursued if the notes do not say so.
- Do not duplicate the full timeline or session narrative. The thread document is a navigation and campaign-state aid.

## 14. World-document boundaries

- `04-world/locations.md` is a concise index of places. Use `04-world/hlbina.md` for the detailed city profile.
- Keep city-specific government, security, laws, districts, institutions, and local history in `hlbina.md`. Keep general cosmology, magic phenomena, broader history, religions, and threats in `lore.md`; link between them rather than duplicating long descriptions.
- `factions.md` is for organizations and groups. Do not assign an individual NPC to a faction without evidence, and do not merge similarly named groups without confirmation.
- `items.md` is for significant objects, not every mundane item carried by a character. Record the last known holder or location, status, known properties, origin/history, related records, and sources where available.
- Use `03-characters/TEMPLATE.md` consistently for NPC profiles, including `Vzťahy a väzby` and `Časová os`. Omit sections that have no supported information.
