# Session extraction checklist

Supplements `00-project/rules.md`; never overrides it. Rules are not repeated here - this is only a list of questions to tick off.

## Evidence quality (for every candidate detail)

- [ ] Directly narrated as an event, or merely reported by someone?
- [ ] Who made the claim; is the speaker identifiable?
- [ ] A belief, suspicion, memory or interpretation (whose)?
- [ ] Does the source independently establish it as true?
- [ ] Unknown, or contradicted elsewhere in the project?
- [ ] Is it knowable to the player characters (not DM-only)?
- [ ] Is the correct party member attributed?

If uncertain, keep the uncertainty or ask the user.

## Entities and world

- [ ] Searched existing records before creating any NPC, location, faction, item or lore entry
- [ ] Uncertain identities kept separate; stable IDs preserved
- [ ] Party members only in `party.md`
- [ ] NPC: category judged cumulatively, one `Skupina`, `Stav` and `Rola` updated (profile and register row), attitude from the scale with reason, open questions re-checked, no fact repeated in two sections
- [ ] Significant items: last known status and holder only when supported
- [ ] Information about the city of Hlbina goes into `hlbina.md` (also the `Vývoj udalostí` table); outside-city places and groups into `locations.md` / `factions.md`; one source line per entry

## Timeline and threads

- [ ] Events go to the existing file for the in-world day (or one new file + index entry); undated events to `unknown.md`
- [ ] No invented or calculated dates; no invented precision of order
- [ ] NPC personal timelines concise; combat outcome only
- [ ] Date document in the required format (bullets, one source line per session); the same day in `timeline-short.md` covers the session with story-relevant points only
- [ ] Every thread reviewed; statuses `Aktívna` / `Otvorená` / `Uzavretá` per rules; resolved threads marked Uzavretá in their file, not deleted

## Closing

- [ ] `build_indexes.py`, `validate.py`, `session_diff.py` run and results reported
- [ ] Ambiguities, contradictions and excluded candidates listed for the user
