# Format - world records

General rules: `rules.md`. Files: `04-world/hlbina.md`, `locations.md`, `factions.md`, `items.md`, `lore.md` and `03-characters/party.md`. Find an entry through `04-world/INDEX.md` (generated; grep, then read only the block).

## What belongs where

| File | Content |
|---|---|
| `hlbina.md` | **everything about the city of Hlbina** in one place: `## Vývoj udalostí` (high-level development table, linked to the date documents), `## Správa, spoločnosť a obrana`, `## Skupiny v meste`, `## Miesta v meste`, `## Pod mestom` (sewers, mountain tunnels, Chrám Lolth, Podhorie access) |
| `locations.md` | places **outside** Hlbina: before the arrival (Halagar, Myth Eithné), Hád (tower, citadela, inn), Podhorie and Halaster's complex |
| `factions.md` | groups **outside** Hlbina (origin and unknown groups, groups from Hád); groups in the city are in `hlbina.md` |
| `items.md` | significant objects, grouped (main-line artefacts, Cassalanter items, party items, items from Hád and the underground); minor items are merged into group entries |
| `lore.md` | cosmology, deities, Entropia, Tasha, magic, Halaster's complex, creatures and threats; nothing about the city's government, defence or rules (those are in `hlbina.md`) |

## Entry structure

```markdown
### Title

- **Stav:** Potvrdené | Tvrdenie | Domnienka | Neznáme | Rozpor | Potvrdené používateľom (optionally `; short note`)
- **Popis:** only what the sessions support; claims and conclusions attributed to who made them
- **Ďalšie polia:** as needed (Vedenie, Vzťah k družine, Tvrdenia, História, Súvisiace)

  <sub>Zdroj: [Sedenie NNN – Názov](../02-corrected-sessions/NNN-DD.MM.YYYY-nazov.md); [Sedenie NNN – Názov](...)</sub>
```

- Groups are `##` headings, entries `###` (the generated index reads both). The first line is `# Title`.
- **Exactly one source line per entry**, in the format above (two leading spaces, `<sub>`, en dash `–`, link to `02-corrected-sessions/`). For entries with more than 8 sessions use `  <sub>Zdroj: sedenia 001, 002, ... (názvy a odkazy: [SESSIONS.md](../05-timeline/SESSIONS.md))</sub>`. `validate.py` checks the format and that the sessions exist.
- In the text refer to sessions by number in parentheses, e.g. `(046)`; do not link source files inside the text.
- An entry that is a pure cross-reference needs no `Stav`; every other entry has one (`items.md`: the Stav is the physical state of the object, free text).
- Do not add generic D&D setting information that is not in the campaign notes. Attribute rumours, claims and opinions to whoever expressed them. Keep one subject per entry; merge duplicates.
- **Hlbina first:** information about the city (government, defence, rules, districts, buildings, sewers and tunnels under it, groups acting in it) goes into `hlbina.md`. When the story advances, add a row to the `Vývoj udalostí` table or extend the relevant entry. Keep that table high-level; detail belongs to `05-timeline/`.

## Items

Only significant objects. Fields where available: **Stav** (physical state), **Popis** (known properties), **História** (origin, handovers, significant changes), **Zdroje**. Last known holder or location is part of Stav/Popis; if the sessions do not say, write "neznáme".

## Party (`03-characters/party.md`)

Concise overview of Gorim, Kalten and Tristan. Update it only when a session establishes new information about a player character; keep abilities, equipment, relationships, history and goals distinct from assumptions.
