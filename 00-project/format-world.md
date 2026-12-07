# Format - world records

General rules: `rules.md`. World files are under `04-world/`; find entries through the generated `04-world/INDEX.md` (grep the title, then read only the indicated block).

## What belongs where

| File | Content |
|---|---|
| `hlbina.md` | **Hlbina hub:** short introduction, links to thematic pages, and the high-level `## Vývoj udalostí` table with only key events directly concerning the city. Link each date consistently to its date document; detailed chronology stays in `05-timeline/`. |
| `hlbina/sprava.md` | City government and power relations, inhabitants and society, defence and security, rules for using magic, the city's past, and all seven profiles of the Kráčajúce sochy. |
| `hlbina/skupiny.md` | Groups and organizations active in Hlbina. Groups outside the city remain in `factions.md`. |
| `hlbina/miesta.md` | Districts, buildings, temples, shrines, inns, taverns, shops, villas, port and other places in the city. |
| `hlbina/pod-mestom.md` | Sewers, Hlbinská hora, underwater tunnels, Chrám Lolth and access to Podhorie. |
| `locations.md` | Places **outside** Hlbina: before the arrival (Halagar, Myth Eithné), Hád (tower, citadela, inn), Podhorie and Halaster's complex. |
| `factions.md` | Groups **outside** Hlbina (origin and unknown groups, groups from Hád). |
| `items.md` | Significant objects, grouped (main-line artefacts, Cassalanter items, party items, items from Hád and the underground); minor items are merged into group entries. |
| `lore.md` | Cosmology, deities, Entropia, Tasha, magic, Halaster's complex, creatures and threats; not the city's government, defence or local rules. |

## Entry structure

```markdown
### Title

- **Stav:** Potvrdené | Tvrdenie | Domnienka | Neznáme | Rozpor
- **Popis:** only what the sessions support; claims and conclusions attributed to who made them
- **Ďalšie polia:** as needed (Vedenie, Vzťah k družine, Tvrdenia, História, Súvisiace)

  <sub>Zdroj: [Sedenie NNN – Názov](../02-corrected-sessions/NNN-DD.MM.YYYY-nazov.md); [Sedenie NNN – Názov](...)</sub>
```

- Groups are `##` headings, entries `###` (the generated index reads both). The first line is `# Title`.
- **Exactly one source line per entry**, in the format above (two leading spaces, `<sub>`, en dash `–`, link to `02-corrected-sessions/`). For entries with more than 8 sessions use `  <sub>Zdroj: sedenia 001, 002, ... (názvy a odkazy: [SESSIONS.md](../05-timeline/SESSIONS.md))</sub>`. `validate.py` checks the format and that the sessions exist.
- Source-link depth depends on the file: root-level records in `04-world/` use `../02-corrected-sessions/`; pages under `04-world/hlbina/` use `../../02-corrected-sessions/`. Links to other world records from a Hlbina subpage use `../` (for example `../lore.md`); links to the hub use `../hlbina.md`.
- In the text refer to sessions by number in parentheses, e.g. `(046)`; do not link source files inside the text.
- An entry that is a pure cross-reference needs no `Stav`; every other entry has one (`items.md`: the Stav is the physical state of the object, free text). The seven statue profiles are intentionally retained as named source stubs and do not have a `Stav` field.
- Do not add generic D&D setting information that is not in the campaign notes. Attribute rumours, claims and opinions to whoever expressed them. Keep one subject per entry; merge duplicates.
- **Hlbina first:** city information belongs in the appropriate `hlbina/` thematic page. Update `hlbina.md` only when a key city event advances; do not turn it into a full party chronology. Keep details in the thematic records and the date documents.

## Items

Only significant objects. Fields where available: **Stav** (physical state), **Popis** (known properties), **História** (origin, handovers, significant changes), **Zdroje**. Last known holder or location is part of Stav/Popis; if the sessions do not say, write "neznáme".

## Party (`03-characters/party.md`)

Concise overview of Gorim, Kalten and Tristan. Update it only when a session establishes new information about a player character; keep abilities, equipment, relationships, history and goals distinct from assumptions.
