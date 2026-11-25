# Format - NPC records

Read together with `03-characters/README.md` (register) and `03-characters/TEMPLATE.md`. General rules: `rules.md`.

## Files, IDs, categories

- One Markdown file per NPC, ID format `npc-001`, `npc-002`, ... Never reuse or change an ID.
- Folders: `03-characters/major/`, `important/`, `minor/`. Filename `npc-NNN-slug.md`.
- Keep the register in `03-characters/README.md` synchronized with the files (ID, name, category, path). `scripts/validate.py` checks this.
- Do not create a separate record for an uncertain duplicate; flag the possible identity instead.
- Gorim, Kalten and Tristan are never in the NPC register (see `party.md`).

## Importance (organizational classification only)

- **Major:** recurring or sustained importance across the campaign, substantial influence on major events or central storylines, or enduring relationships that materially affect the campaign.
- **Important:** meaningful role in a significant event, relevant storyline or important relationship, without the sustained centrality of a major NPC.
- **Minor:** limited, incidental, historical or currently peripheral role.

Reassess categories as more sessions are processed, by cumulative narrative significance, repeated appearances, influence and relationships - not power, title or one dramatic scene. When moving a file keep its ID and update all links and the register. Importance says nothing about power, morality or hidden role.

## Structure

Use the sections and order of `03-characters/TEMPLATE.md`. Omit empty or unsupported sections; never fill unknowns with guesses.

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

- `Vzťahy a väzby`: only explicitly documented relationships; uncertain ones are attributed to whoever states or assumes them.
- `Časová os`: concise; only events directly involving the NPC or materially changing their known status, in in-world date order. Each entry is a short bullet: date (or `Dátum neznámy`), short description, link to the source session. Do not copy the campaign timeline. Do not infer where the NPC was or what they did between appearances; if absent from later notes keep the last known status and mark later status unknown. A one-off NPC gets the section only if it adds useful context.

## Postoj k družine

Every NPC profile has this section where applicable. It is the NPC's apparent attitude toward the party - not the party's view of the NPC and not the NPC's alignment. State the reason briefly, cite the source session(s), and say if the assessment is an interpretation rather than an explicit statement or clear action. It is the last supported state: update it when events change it and keep meaningful changes in the NPC's `Časová os`. Do not infer attitude from faction membership, reputation, alignment or hearsay.

| Value | Meaning |
|---|---|
| **Spojenecký** | actively cooperates with or supports the party toward a shared goal |
| **Naklonený** | goodwill, trust or willingness to help, not necessarily a formal ally |
| **Neutrálny** | no clear stance, or pragmatic and limited interaction |
| **Nedôverčivý** | suspicion, caution or reservations toward the party |
| **Nepriateľský** | acts against or clearly opposes the party |
| **Neznámy** | notes establish no reliable attitude (including NPC who has not met the party) |

## Combat

In NPC profiles (and the campaign timeline) do not describe detailed combat sequences, tactics or individual attacks. Record only the outcome of the fight and consequential information. This applies retroactively to all processed sessions and to all future ones. Corrected session copies stay complete and are not shortened.
