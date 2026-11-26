# Format - world records, party, items

General rules: `rules.md`. Files: `04-world/locations.md`, `hlbina.md`, `factions.md`, `items.md`, `lore.md` and `03-characters/party.md`. Use `04-world/INDEX.md` to find an entry and read only that block.

## Entry structure (locations, factions, items, lore)

```markdown
## Názov

- **Stav:** Potvrdené / Tvrdenie / Domnienka / Neznáme / Rozpor / Potvrdené používateľom (voliteľne `; krátka poznámka`)
- **Popis:** Only what the source supports.
- **Súvisiace záznamy:** links to related project records, if any.
- **Zdroje:** links to the original session files.
```

Every entry has at least one source reference. When several sessions support an entry, list all. Do not add generic D&D setting information that is not in the campaign notes. Keep one heading level per entry (`##`) so that `build_indexes.py` can index it.

## Source reference format

`Zdroj: [031-12.10.2021-Konecne_v_taverne_(s_lichom_miesto_demona).md](../01-source-sessions/031-12.10.2021-Konecne_v_taverne_(s_lichom_miesto_demona).md)`

Adapt the relative path to the location of the referencing file. Source links point to `01-source-sessions/`, never to `02-corrected-sessions/`. Attribute rumours, claims and opinions to whoever expressed them.

## Items (`items.md`)

Only significant objects; the register is not a full inventory of the party's personal equipment. Use these fields where available:

- **Stav:** last known state (in the party's possession, with a named character/NPC, handed over, destroyed, lost, unknown). Free text: for items this field is the physical state, not an evidence label; evidence is shown by attribution in the other fields
- **Držiteľ / umiestnenie:** last known holder or place; if the source does not say, write neznáme
- **Známe účinky alebo vlastnosti:** only properties directly documented or explicitly attributed to a specific source
- **Pôvod a história:** known origin, discovery, handover and significant changes
- **Súvisiace záznamy:** related NPCs, locations, factions, threads
- **Zdroje:** original session files

## Hlbina, locations, factions, lore

- `locations.md`: concise index of places; the detailed city profile is `hlbina.md`.
- `hlbina.md`: thematic, strictly non-chronological (government, society, security, laws, institutions, districts, notable places). No dated events, visit histories or event summaries.
- `factions.md`: organizations and groups. No NPC-to-faction assignment without evidence; no merging of similarly named groups without confirmation.
- `lore.md`: cosmology, magic phenomena, broader history, religions, threats and other general setting information explicitly stated in the notes.

## Party (`03-characters/party.md`)

Concise overview of Gorim, Kalten and Tristan. Update it only when a session establishes new information about a player character. Record only established details; keep abilities, equipment, relationships, history and goals distinct from assumptions or incomplete recollections. It does not replace session narratives or item records.
