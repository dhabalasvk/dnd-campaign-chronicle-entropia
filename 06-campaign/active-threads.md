# Aktívne a otvorené dejové línie

Tento dokument je stručným prehľadom aktuálne známych cieľov družiny, rozpracovaných vyšetrovaní, stôp a nevyriešených otázok. Nie je druhou časovou osou ani náhradou za úplné zápisy sedení či tematické záznamy postáv a sveta. Pri každej línii zachovaj rozdiel medzi potvrdenými udalosťami, tvrdeniami a domnienkami, ale podrobný chronologický opis nechaj v príslušnom dokumente `05-timeline/dates/` a odkazuj naň.

Stav sa uvádza podľa posledného dostupného zápisu, nie ako tvrdenie, že družina sa naďalej aktívne venuje každej veci. Po ďalších sedeniach sa má aktualizovať.

## Navigácia

- [Index línií](INDEX.md) – jeden riadok na líniu (ID, stav, posledný zdroj, začiatok aktuálneho stavu). Generovaný súbor.
- Jednotlivé línie sú samostatné súbory v [threads/](threads/) (`thread-NNN-nazov.md`). Čítaj len tie, ktorých sa úloha týka.

## Pravidlá priebežnej údržby

- Po každom novom spracovanom sedení skontroluj všetky existujúce línie a aktualizuj posledný známy stav, nové dôkazy, tvrdenia, domnienky, stopy a odpovede na otvorené otázky.
- Udržuj každý súbor línie ako stručný stavový prehľad. Neopakuj celé sledy udalostí, ktoré sú už zachytené v časovej osi; ponechaj len kontext potrebný na pochopenie línie, jej aktuálny stav a ďalšie kroky. Odkazuj na konkrétne dátumové dokumenty časovej osi.
- Označ líniu ako **Aktívna** iba vtedy, keď zápis potvrdzuje, že sa jej družina venuje; ako **Otvorená**, ak zostáva nevyriešená, ale aktuálne konanie družiny nie je potvrdené; a ako **Uzavretá**, ak neskoršie dôkazy vyriešili jej jadro.
- Vyriešenú líniu nemaž ani nepresúvaj: v jej súbore nastav `- **Stav:** Uzavretá`, doplň `- **Výsledok:**` (stručne) a zdroje. Súbor ostáva v `threads/`, ID sa nikdy nemení ani nepoužije znova.
- Pri nových zisteniach zachovaj rozdiel medzi potvrdenou udalosťou, tvrdením NPC a domnienkou družiny. Nevymazávaj skoršie omyly ani rozpory; vysvetli zmenu poznania.
- Aktualizuj súvisiace profily NPC, predmety, miesta a časovú os. Súbory línií majú byť stručný aktuálny prehľad, nie druhá kópia zápisov.
- Každá zmena musí mať odkaz na pôvodné zdrojové sedenie.
- Po každej zmene v `threads/` spusti `python scripts/build_indexes.py`, aby sa pregeneroval `06-campaign/INDEX.md` (generovaný súbor, neupravuj ručne).
- Novej línii pridel nasledujúce voľné ID `thread-NNN` (pozri `INDEX.md`), súbor pomenuj `thread-NNN-kratky-nazov.md`, štruktúra podľa existujúcich súborov (ID, Stav, Posledný známy stav, Potvrdené udalosti a poznatky, Tvrdenia a domnienky, Možné stopy, Otvorené otázky, Súvisiace záznamy, Zdroje).
