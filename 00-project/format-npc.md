# Format - NPC records

Read together with `03-characters/README.md` (register) and `03-characters/TEMPLATE.md`. General rules: `rules.md`.

## Files, IDs, category, group

- One file per NPC: `03-characters/npc/npc-NNN-slug.md`, ID `npc-NNN` (never changed, never reused, gaps are fine). **All profiles are in `npc/`**; the category is a field, not a folder, so changing it never breaks links.
- The register `03-characters/README.md` lists every NPC grouped by `Skupina` (one row: ID, name linked to the profile, category, status, role) and in an alphabetical list. Register and profile must agree in ID, category, status, role and group (`scripts/validate.py` checks it).
- Before creating a profile search the register (names and aliases). Do not create a separate record for an uncertain duplicate; flag the possible identity instead. Gorim, Kalten and Tristan are never in the register (see `party.md`).

## New NPC, step by step

1. Search the register (names, aliases, `Iné mená`) and the glossary; no duplicates.
2. New ID = highest existing + 1; file `03-characters/npc/npc-NNN-slug.md` from `TEMPLATE.md`.
3. Fill the header (category by the criteria below, one group, status, role, aliases only if real) and the sections; cite sessions as described under Sources.
4. Add the register row to its group table **and** to the alphabetical list in `03-characters/README.md` (ID, linked name, category, status, role must equal the profile).
5. Gorim, Kalten and Tristan are updated only in `party.md`.

## Category (importance)

Cumulative importance for the campaign, not power, title or one dramatic scene. Reassess when a session is processed.

| Value | Criterion |
|---|---|
| **major** | present through most of the campaign or drives a main story line; without them the story would change (roughly 10+ sessions or decisive impact) |
| **important** | a role in a separate story line or lasting impact on the party; repeated encounters (roughly 3+ sessions) |
| **minor** | one-off or peripheral character, an episodic helper, a mention without lasting impact |

Importance says nothing about power, morality or hidden role. When the category changes only the field and the register row change.

## Group (`Skupina`)

Exactly one thematic group per NPC, taken from the list in the register (e.g. "Vedenie a obrana Hlbiny", "Thann, spiklenci a rody", "Tasha a veža v Háde"). It is a navigation aid, not a faction or loyalty. A new group is added to the register only when at least three NPCs belong to it.

## Structure of a profile

```markdown
# Meno

- **ID:** npc-NNN
- **Kategória:** major | important | minor
- **Skupina:** one of the register groups
- **Stav:** živý | mŕtvy | zajatý | nezvestný | neznámy | ... (max. 40 characters; also in the register)
- **Rola:** a few words about who this is (also in the register)
- **Iné mená:** only real aliases (omit the field otherwise)
- **Prvý výskyt:** Sedenie NNN

## Súhrn            2-4 sentences: last known state and meaning. (NNN)
## Opis             appearance and nature, only what the notes state. (NNN)
## Čo vieme         facts not already in Súhrn/Priebeh; claims attributed. (NNN)
## Priebeh          chronological bullets: - **Eleint 23rd, 1499 DR:** short event. (NNN)
## Vzťahy           documented relationships (optional)
## Postoj k družine **Neznámy** - reason. (NNN)
## Otvorené otázky  only questions still open after the last processed session

  <sub>Zdroj: [Sedenie NNN – Názov](../../02-corrected-sessions/...)</sub>
```

Omit empty sections. A fact belongs to exactly **one** place: Súhrn = the current state in 2-4 sentences; Priebeh = every event in time, one bullet per day and session; Čo vieme = only timeless knowledge (nature, abilities, relationships, claims attributed to the speaker) that is NOT already told in Priebeh or Súhrn. Never retell an event from Priebeh in Čo vieme, and never create a separate section for meetings with the party. Keep a profile under about 8 KiB; longer means events that belong to the timeline or a thread are being copied.

## Sources

In the text cite sessions by number in parentheses, `(046)` or `(046, 047)`, at the end of the sentence or bullet. **One source line at the very end of the profile** (two leading spaces, `<sub>`, en dash `–`, link to `02-corrected-sessions/`; for more than 8 sessions `  <sub>Zdroj: sedenia 001, 002, ... (názvy a odkazy: [SESSIONS.md](../../05-timeline/SESSIONS.md))</sub>`). It lists every session cited in the text. No links to `01-source-sessions/`.

## Postoj k družine

The NPC's apparent attitude toward the party, not the party's view of the NPC and not alignment. Starts with exactly one bold value, then a dash and a short reason with sources. It is the last supported state; interpretation is marked as such. Do not infer attitude from faction, reputation or hearsay.

| Value | Meaning |
|---|---|
| **Spojenecký** | actively cooperates with or supports the party toward a shared goal |
| **Naklonený** | goodwill, trust or willingness to help, not necessarily a formal ally |
| **Neutrálny** | no clear stance, or pragmatic and limited interaction |
| **Nedôverčivý** | suspicion, caution or reservations toward the party |
| **Nepriateľský** | acts against or clearly opposes the party |
| **Neznámy** | the notes establish no reliable attitude; a qualifier goes in parentheses: `**Neznámy** (rozdielny podľa podôb) - ...` |

## Open questions

Maintained after every processed session: remove answered questions, add new ones, refer to a thread (`pozri [thread-NNN](...)`) when the question belongs to a story line. A question that a later session answered, or that a thread already carries without any NPC-specific part, is deleted.

## Combat

In NPC profiles do not describe detailed combat sequences, tactics or individual attacks; record the outcome and consequences. Applies retroactively.
