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

`Zdroj: [031-12.10.2021-Konecne_v_taverne_(s_lichom_miesto_demona).md](../01-source-sessions/031-12.10.2021-Konecne_v_taverne_(s_lichom_miesto_demona).md)`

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

Používaj rovnaké sekcie a ich poradie ako v `03-characters/TEMPLATE.md`. Nasledujúca ukážka zachytáva úplnú odporúčanú štruktúru; prázdne alebo nepodložené sekcie možno vynechať.

```markdown
# Meno postavy

- **ID:** npc-XXX
- **Kategória:** major / important / minor
- **Iné mená:**
- **Prvý známy výskyt:**
- **Posledný známy stav:**

## Opis

## Známe informácie

## Interakcie s družinou

## Vzťahy a väzby

## Postoj k družine

## Časová os

## Otvorené otázky

## Zdroje

- [Názov zdrojového sedenia](../../01-source-sessions/nazov-suboru.md)
```

- `Vzťahy a väzby` obsahujú iba výslovne doložené vzťahy; neisté väzby musia byť pripísané tomu, kto ich tvrdí alebo predpokladá.
- `Postoj k družine` hodnotí postoj NPC voči družine podľa definovanej škály. Uveď stručný dôvod a zdroj; pri neistom alebo nedoloženom postoji použi `Neznámy`.
- `Časová os` obsahuje iba významné udalosti priamo spojené s NPC, nie kópiu kampanovej časovej osi.
- Prázdne sekcie vynechaj. Neznáme údaje nedopĺňaj odhadom.

### NPC importance and attitude toward the party

- **Major:** NPCs with recurring or sustained importance across the campaign, substantial influence on major events or central storylines, or enduring relationships that materially affect the campaign.
- **Important:** NPCs with a meaningful role in a significant event, a relevant storyline, or an important relationship, but without the sustained centrality expected of a major NPC.
- **Minor:** NPCs with a limited, incidental, historical, or currently peripheral role in the processed campaign material.
- Reassess categories as more sessions are processed. Judge cumulative narrative significance, not power level, title, apparent strength, or a single dramatic scene. A character may move between categories; never change its stable ID.

Every NPC profile should include `## Vzťahy a väzby` and `## Postoj k družine` where applicable. The attitude is the NPC's apparent attitude toward the adventuring party, not the party's view of the NPC and not the NPC's moral alignment. Use this scale:

- **Spojenecký:** actively cooperates with or supports the party toward a shared goal.
- **Naklonený:** shows goodwill, trust, or willingness to help, without necessarily being a formal ally.
- **Neutrálny:** no clear positive or negative stance is established, or the interaction is pragmatic and limited.
- **Nedôverčivý:** shows suspicion, caution, or reservations toward the party.
- **Nepriateľský:** acts against the party or clearly opposes it.
- **Neznámy:** the notes do not establish a reliable attitude, including cases where the NPC has not met the party.

State the reason briefly and cite the source session(s). If the assessment is an interpretation rather than an explicit statement or clear action, say so. The attitude represents the last supported state; update it when later events change the relationship, and preserve meaningful changes in the NPC's timeline. Do not infer attitudes from faction membership, reputation, alignment, or hearsay alone.

### Combat records

- In character profiles and the campaign timeline, do not describe detailed combat sequences, tactics, or individual attacks. Record only the outcome of a fight and any consequential information. This rule applies retroactively to all sessions already processed and to all future sessions. Corrected session narratives remain complete and are not shortened by this rule.

- Add a concise `Časová os` section when an NPC appears in multiple sessions or has a meaningful sequence of events worth tracking.
- List only events directly involving that NPC or materially changing their known status.
- Order entries by in-world date. Each entry contains a date (or `Dátum neznámy`), a short description, and a link to the source session.
- Do not duplicate the full campaign timeline in every NPC profile.
- Do not invent activity or whereabouts between appearances.
- For a one-off NPC, include the section only if it adds useful chronological context; otherwise omit it.

### Záznamy predmetov

Pri významných predmetoch používaj podľa dostupnosti tieto polia:

- **Stav:** posledný známy stav (v držbe družiny, u konkrétnej postavy/NPC, odovzdaný, zničený, stratený alebo neznámy).
- **Držiteľ / umiestnenie:** posledný známy držiteľ alebo miesto; ak údaj nie je v zdroji, uveď neznáme.
- **Známe účinky alebo vlastnosti:** iba vlastnosti priamo doložené zápisom alebo výslovne pripísané konkrétnemu zdroju.
- **Pôvod a história:** známy pôvod, nález, odovzdanie a významné zmeny.
- **Súvisiace záznamy:** odkazy na súvisiace NPC, miesta, frakcie alebo dejové línie.
- **Zdroje:** odkazy na pôvodné zdrojové sedenia.

Bežnú osobnú výbavu neeviduj automaticky; register predmetov nie je úplný inventár družiny.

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

- `05-timeline/timeline.md` is the navigation index for the campaign chronology. The actual events are stored in one Markdown file per in-world date under `05-timeline/dates/`.
- Keep exactly one date document for each known in-world day, regardless of how many session notes cover that day. Use a stable filename such as `1499-eleint-25.md`; keep undated events in `dates/unknown.md`.
- When processing a session, update the existing date document if that in-world day already exists. Create a new date document only for a genuinely new in-world day, then add it to the index.
- Do not create session-specific subheadings or duplicate date documents. Combine events from different session notes under the same date heading, in their supported chronological order.
- Each date document is a readable chronological narrative, not a session index, event database, or list of metadata fields.
- Use consecutive, concise bullet points. Write naturally, without repetitive labels such as `Udalosť`, `Stav`, `Zúčastnené postavy`, `Miesto`, or `Zdroj`.
- Mention characters and places naturally and link to their profiles or location records when useful. Because date documents are one directory deeper, use relative links from `dates/` (for example, `../../03-characters/...` and `../../01-source-sessions/...`).
- Put source links discreetly at the end of the relevant bullet or group of bullets. Every event must remain traceable to its original source in `01-source-sessions/`.
- Attribute claims, interpretations, and suspicions in the prose itself. Do not present them as confirmed facts.
- If an in-world date is unknown, use `dates/unknown.md`; do not guess or calculate a date.
- Preserve the known order of events, but do not imply a precise sequence when the source does not establish one.
- Keep real-world session/play dates separate from in-world dates. In corrected session copies, preserve the source's date wording and parenthetical Gregorian dates exactly; do not normalize them.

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
- Keep the corrected session and all related structured updates for that session in the same working branch and pull request; follow section 15 for the branch and merge workflow.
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

- Maintain `06-campaign/active-threads.md` as a concise snapshot of significant ongoing objectives, investigations, leads, and unresolved questions. Use the timeline and session notes as the chronological record; do not reproduce long event-by-event narratives in thread entries.
- For each thread, distinguish confirmed events, NPC claims, party theories, and unknowns.
- Include the last known state and links to relevant character, location, faction, item, lore, and source-session records.
- Review every thread after each processed session, even when no change appears likely. Update its last known state, new evidence, claims, theories, leads, and answers to open questions.
- Mark a thread as **Aktívna** only when the notes confirm that the party is pursuing it; use **Otvorená** for unresolved matters without confirmed current activity; use **Uzavretá** when later evidence resolves its core question.
- Move resolved threads to a **Uzavreté línie** section instead of deleting them. Retain a concise resolution and source references.
- Do not assume that an unresolved thread is still actively pursued if the notes do not say so.
- Do not duplicate the full timeline or session narrative. Summarize only the evidence needed to understand the current state, attribute claims and theories, and link to the relevant date documents in `05-timeline/dates/`. The thread document is a navigation and campaign-state aid.

## 14. World-document boundaries

- `04-world/locations.md` is a concise index of places. Use `04-world/hlbina.md` for the detailed city profile.
- Keep `hlbina.md` as a thematic, non-chronological city profile: government, social conditions, security, laws, institutions, districts, and notable places. Do not include dated events, visit histories, event summaries, or any other chronological narrative there. Put all campaign events in `05-timeline/timeline.md`. Put broader historical narratives and general cosmology, magic phenomena, religions, and threats in `lore.md`; link between records rather than duplicating descriptions.
- `factions.md` is for organizations and groups. Do not assign an individual NPC to a faction without evidence, and do not merge similarly named groups without confirmation.
- `items.md` is for significant objects, not every mundane item carried by a character. Record the last known holder or location, status, known properties, origin/history, related records, and sources where available.
- Use `03-characters/TEMPLATE.md` consistently for NPC profiles, including `Vzťahy a väzby` and `Časová os`. Omit sections that have no supported information.


## 15. Branching and pull-request strategy

### Branch roles

- `main` is the stable, approved chronicle. Do not commit or push directly to it.
- Create every working branch from the latest `main` head.
- Use one branch and one pull request per newly processed session: `session/NNN-short-title` (for example, `session/012-navrat-do-hlbiny`).
- Keep the corrected session copy and all structured updates caused by that session together in the same branch and pull request. This includes affected NPC records and register, world records, timeline, and active campaign threads. Do not split one session's changes across document-specific branches or multiple pull requests.
- Use `fix/session-NNN-short-description` for fixes to existing session-related records, `docs/short-description` for project documentation/conventions, and `chore/short-description` for technical or repository maintenance.

### Pull-request review

- Open a pull request from the working branch to `main` for every change set.
- The pull request description should summarize the session or task and include a review checklist covering:
  - [ ] Approved corrected session copy is included, when applicable.
  - [ ] All related character and world records, timeline entries, and campaign-thread updates are included.
  - [ ] Every new or changed structured fact has a source-session reference.
  - [ ] Relative links and cross-references have been checked.
  - [ ] Original source-session files in `01-source-sessions/` remain unchanged.
  - [ ] Corrected-session files contain only the permitted language corrections and retain their original structure and content.
  - [ ] No unrelated files or records were changed.
- The user explicitly approves the merge. Do not merge a pull request on the user's behalf without that approval.
- Prefer GitHub's **Create a merge commit** merge method when retaining the branch's commit sequence and topology matters. Avoid **Squash and merge** and **Rebase and merge** for session branches when the goal is to preserve a distinct merge checkpoint per session.
- Each merge commit on `main` is a historical checkpoint. It records the approved repository state after that session or maintenance task. The branch can be deleted after merge without losing the merged history.
- If `main` advances before merge, bring the working branch up to date and repeat applicable checks before merging.

### Repository protection

- Configure GitHub branch protection or a ruleset for `main` to disallow direct pushes and require pull requests where supported.
- These protections are repository settings, not merely documentation. Report them as enabled only after checking the actual GitHub configuration.
