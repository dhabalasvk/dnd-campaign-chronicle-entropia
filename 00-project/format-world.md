# Format - world records

General rules: `rules.md`. World files are under `04-world/`; find entries through the generated `04-world/INDEX.md` (grep the title, then read only the indicated block).

## Classification before editing

Before creating or updating a world record:

1. Identify the primary subject: a place, group, significant object, general piece of lore, or Hlbina-specific information.
2. Search `04-world/INDEX.md` for existing entries and check the relevant record. Do not create a duplicate or move information merely because another file seems more convenient.
3. Choose one canonical location using the rules below.
4. Keep each fact in one canonical record. Other records may link to it, but should not repeat its description.
5. If the correct category or geographical affiliation is unclear, do not decide arbitrarily. Present the proposed location and reasoning to the user.

## What belongs where

| File | Content |
|---|---|
| `hlbina.md` | **Hlbina hub:** short introduction, links to thematic pages, and the high-level `## Vývoj udalostí` table with only key events directly concerning the city. Link each date consistently to its date document; detailed chronology stays in `05-timeline/`. |
| `hlbina/sprava.md` | City government and power relations, inhabitants and society, defence and security, rules for using magic, the city's past, and all seven profiles of the Kráčajúce sochy. |
| `hlbina/skupiny.md` | Groups and organizations active in Hlbina. Groups outside the city remain in `factions.md`. |
| `hlbina/miesta.md` | Districts, buildings, temples, shrines, inns, taverns, shops, villas, port and other places in the city. |
| `hlbina/pod-mestom.md` | Underground spaces and locations belonging to Hlbina's underground: sewers, Hlbinská hora, underwater tunnels, Chrám Lolth and Podhorie, including places and areas within Podhorie such as Chrám noci and Halaster's complex. |
| `locations.md` | Places outside Hlbina and its underground system: places visited before arriving in Hlbina (Halagar, Myth Eithné), locations in Hád (tower, citadel, inn) and other independent locations. |
| `factions.md` | Groups and organizations outside Hlbina, including origin/unknown groups and groups from Hád. |
| `items.md` | Significant campaign objects: major artefacts, objects relevant to the main plot, and meaningful collections such as Cassalanter items. This is not a complete inventory of the party's equipment. |
| `lore.md` | General knowledge about the world: cosmology, deities, powers, Entropia, Tasha, magic, and general knowledge about creatures that the party did not fight or broader creature-related context. Do not use it as a substitute for a concrete location, group or item record. |
| `bestiary/README.md` and `bestiary/*.md` | Bestiary hub with seven category documents: aberrations and void creatures, demons and devils, undead, humanoids, constructs and animated creatures, underground monsters, and other monsters. Each creature has one record based only on campaign notes. Exceptionally, include a creature whose indirect influence on the campaign was significant even if the party did not meet it directly; state this clearly in the entry. Named NPCs with their own profiles are not duplicated here. Link each entry to its corrected source sessions and list the relevant session numbers. |

## Geographical classification

- Hlbina has its own thematic structure. Information about the city belongs in the appropriate `hlbina/` page.
- `hlbina/pod-mestom.md` covers the underground areas and places belonging to Hlbina's underground system. Podhorie belongs here, including its horizons, Chrám noci and Halaster's complex.
- Do not classify a place solely by whether it is physically inside or outside the city walls. Consider its actual geographical and campaign context.
- Conversely, a thematic or narrative connection to Hlbina alone does not make an independent location part of Hlbina. Do not place an unrelated location in the Hlbina pages merely because the party travelled there from Hlbina or because it is connected to a Hlbina-related plot.
- `locations.md` is for places outside Hlbina and its underground system. A location's inclusion must be based on its actual setting and context, not on a loose association.
- If the notes do not establish where a place belongs geographically, preserve the uncertainty and ask the user before assigning it.

## Party equipment vs. significant objects

- Personal equipment, weapons, armour, consumables, blessings and other possessions of Gorim, Kalten or Tristan belong in `03-characters/party.md`.
- Shared party inventory and collections of equipment acquired during the campaign also belong in `party.md`.
- `items.md` is reserved for significant objects that have importance beyond ordinary party inventory: major artefacts, objects central to the campaign or plot, and meaningful collections such as the Cassalanter items.
- An item does not belong in `items.md` merely because it is magical, powerful, rare or currently held by a party member.
- If an ordinary party item becomes a major plot object, its canonical record may be moved to `items.md`; `party.md` should then link to that record rather than duplicate its description.
- Do not maintain the same detailed item description in both files.

## General lore vs. concrete records

- `lore.md` contains general knowledge, concepts and phenomena that are not primarily one specific place, organization or object.
- A concrete place, building, room, underground area or geographical system belongs in the relevant location file, even when it is associated with a larger topic such as Halaster, Entropia or a deity.
- General information about a system or its nature may remain in `lore.md`; descriptions of its actual rooms, areas, structures and explored locations belong in the geographical record.
- For example, the explored rooms and structure of Halaster's complex belong in `hlbina/pod-mestom.md`; general knowledge about Halaster, his nature or broader plans may belong in `lore.md` if supported by the sessions.
- Information about a deity or cosmic power belongs in `lore.md`; a specific temple, shrine or other physical place dedicated to it belongs in the appropriate location file.
- Information about a group belongs in `hlbina/skupiny.md` or `factions.md` according to where it operates. General beliefs, powers or phenomena associated with that group may be linked from `lore.md`.
- Do not use `lore.md` as a catch-all for information that does not seem to fit elsewhere.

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
- Source-link depth depends on the file: root-level records in `04-world/` use `../02-corrected-sessions/`; pages under `04-world/hlbina/` and `04-world/bestiary/` use `../../02-corrected-sessions/`. Links from a bestiary category page to another category use the sibling filename; links to other world records use `../` (for example `../lore.md` or `../hlbina/miesta.md`).
- In the text refer to sessions by number in parentheses, e.g. `(046)`; do not link source files inside the text.
- An entry that is a pure cross-reference needs no `Stav`; every other entry has one (`items.md`: the Stav is the physical state of the object, free text). The seven statue profiles are intentionally retained as named source stubs and do not have a `Stav` field.
- Do not add generic D&D setting information that is not in the campaign notes. Attribute rumours, claims and opinions to whoever expressed them. Keep one subject per entry; merge duplicates.
- **Hlbina first:** city information belongs in the appropriate `hlbina/` thematic page. Update `hlbina.md` only when a key city event advances; do not turn it into a full party chronology. Keep details in the thematic records and the date documents.
- **One canonical home:** store each fact in one appropriate record. Use links from related records instead of copying the same description into multiple places.

## Items

Only significant objects. Fields where available: **Stav** (physical state), **Popis** (known properties), **História** (origin, handovers, significant changes), **Zdroje**. Last known holder or location is part of Stav/Popis; if the sessions do not say, write "neznáme".

## Party (`03-characters/party.md`)

Concise overview of Gorim, Kalten and Tristan. Update it only when a session establishes new information about a player character; keep abilities, equipment, relationships, history and goals distinct from assumptions. Personal and shared party equipment belongs here, except for significant campaign objects whose canonical record belongs in `items.md`.
