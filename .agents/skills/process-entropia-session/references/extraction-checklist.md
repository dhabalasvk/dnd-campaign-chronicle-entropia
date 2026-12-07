# Session extraction checklist

Supplements `00-project/rules.md`; never overrides it. Rules are not repeated here - this is only a list of questions to tick off.

## Session file

- [ ] File name, `# ` heading on line 1 and fully bold in-world date lines are valid (`format-session.md`); otherwise stop and report
- [ ] Title = heading, copied exactly; corrected copy has an identical heading and identical date lines
- [ ] The in-world day(s) come from the bold date lines; nothing calculated or guessed

## Evidence quality (for every candidate detail)

- [ ] Directly narrated as an event, or merely reported by someone?
- [ ] Who made the claim; is the speaker identifiable?
- [ ] A belief, suspicion, memory or interpretation (whose)?
- [ ] Does the source independently establish it as true?
- [ ] Unknown, or contradicted elsewhere in the project?
- [ ] Is it knowable to the player characters (not DM-only)?
- [ ] Is the correct party member attributed?

If uncertain, keep the uncertainty or ask the user.

## Records touched by the session

- [ ] Searched existing records and the glossary before creating any NPC, place, group, item or lore entry; no duplicates; uncertain identities kept separate
- [ ] NPC: new ID = highest + 1; category by the criteria; one `Skupina`; `Stav` and `Rola` updated in the profile **and** the register row (group table and alphabetical list); attitude from the scale with reason; open questions re-checked; no fact repeated in two sections
- [ ] Party members only in `party.md`
- [ ] Hlbina facts go to the matching thematic page: administration, society, defence, magic rules, city history and Kráčajúce sochy in `hlbina/sprava.md`; groups active in the city in `hlbina/skupiny.md`; urban locations in `hlbina/miesta.md`; sewers, Hlbinská hora, underwater tunnels, Chrám Lolth and Podhorie access in `hlbina/pod-mestom.md`. Update `hlbina.md` only for key events directly concerning the city, not as a full party chronology. Places and groups outside the city remain in `locations.md` / `factions.md`; significant items in `items.md`; one source line per entry; claims attributed
- [ ] Date document(s) for each in-world day in the required format, one source line per session; new day = new file + entry in `timeline.md`; undated events in `unknown.md`
- [ ] `timeline-short.md`: the session is covered on the same day by story-relevant bullets ending with `(NNN)`; combat as outcome only
- [ ] Every thread reviewed through `INDEX.md`; touched threads updated in the thread format (Priebeh, Tvrdenia a domnienky, Otvorené otázky, Zdroje as numbers); unaffected threads listed with a reason; resolved ones set to `Uzavretá` with `Výsledok`, not deleted; a new line of the story with its own goal gets a new thread (next ID, theme)
- [ ] Every new or changed fact cites the corrected session in the format of its folder

## Closing

- [ ] `build_indexes.py`, `validate.py`, `session_diff.py` run (or CI report used) and results reported
- [ ] The manifest and `01-source-sessions/` untouched; the user told if the manifest needs `--write-manifest`
- [ ] Ambiguities, contradictions, suspected typos and excluded candidates listed for the user
