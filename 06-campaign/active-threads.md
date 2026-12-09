# Dejové línie

Stručný prehľad aktuálne známych cieľov družiny, rozpracovaných vyšetrovaní, stôp a nevyriešených otázok. Nie je druhou časovou osou ani náhradou za zápisy sedení či záznamy postáv a sveta: podrobný chronologický opis je v `05-timeline/`, tu je len stav a súvislosti jednotlivých línií.

Stav sa uvádza podľa posledného dostupného zápisu, nie ako tvrdenie, že družina sa línii práve venuje.

## Navigácia

- [Index línií](INDEX.md): jeden riadok na líniu zoskupený podľa témy (ID, stav, posledné sedenie, začiatok aktuálneho stavu). Generovaný súbor.
- Línie sú samostatné súbory v [threads/](threads/) (`thread-NNN-nazov.md`). Čítaj len tie, ktorých sa úloha týka.

## Témy

Línie sú zoskupené do piatich tém (pole `Téma` v každom súbore):

| Téma | Čo sem patrí |
|---|---|
| Hád, Tasha a Dráp | výprava do Tashinej veže, Dráp Revenancera, Urias a Čierny prút, Zariel a Haruman |
| Entropia a jej služobníci | Entropia, stena temnoty, Agralak a Illithidi, teleportačná kríza |
| Shar, Selune a Podhorie | Vanrak a Chrám noci, Lorinth a Shadar-kai, Kaltenova záchrana a Selune |
| Vláda a spiklenci v Hlbine | Thann a prevrat, Cassalanterovci, Bronwyn, Xanathar, Sedmokráska, Astris |
| Staré záhady | menšie línie z prvých sedení, ktoré zatiaľ nikam nevedú |

## Pravidlá údržby

- **Stav** (pole `Stav`): **Aktívna** len keď zápis potvrdzuje, že sa jej družina venuje; **Otvorená**, keď je nevyriešená a konanie družiny nie je potvrdené; **Uzavretá**, keď neskoršie dôkazy vyriešili jej jadro (v poli `Výsledok` je stručný výsledok; súbor ostáva, ID sa nemení ani nepoužije znova).
- **Štruktúra** súboru je pevná (pozri `00-project/format-timeline.md`): ID, Stav, Téma, Posledný známy stav (alebo Výsledok), Priebeh, Tvrdenia a domnienky, Ďalšie kroky, Otvorené otázky, Súvisiace záznamy, Zdroje.
- **Priebeh** je stručný chronologický zoznam dôležitých bodov línie s číslom sedenia na začiatku odrážky. Detaily patria do časovej osi, nie sem. Súbor línie by nemal prekročiť zhruba 6 KiB; ak ho prekračuje, línia obsahuje podlíniu, ktorú treba vyčleniť do vlastného súboru.
- **Jedna vec, jedno miesto.** Podlíniu s vlastným cieľom daj do samostatnej línie a v pôvodnej na ňu odkáž (`[thread-NNN](...)`). Nekopíruj udalosti medzi línie.
- Rozlišuj potvrdenú udalosť, tvrdenie NPC a domnienku družiny; Gorimove závery a výpovede NPC patria do `Tvrdenia a domnienky`, nie do `Priebehu`. Nevymazávaj omyly ani rozpory, vysvetli zmenu poznania.
- Po každom spracovanom sedení skontroluj línie cez `INDEX.md`, otvor len dotknuté a v správe uveď skontrolované a nedotknuté línie s jednoriadkovým dôvodom.
- Novú líniu pridel nasledujúce voľné ID (pozri `INDEX.md`), súbor pomenuj `thread-NNN-kratky-nazov.md`, zaraď ju do témy.
- Zdroje: číslo sedenia stačí; názvy a odkazy na zápisy sú v `05-timeline/SESSIONS.md`.
- Po každej zmene v `threads/` spusti `python scripts/build_indexes.py` (alebo nechaj CI) a nič v `INDEX.md` neupravuj ručne.
