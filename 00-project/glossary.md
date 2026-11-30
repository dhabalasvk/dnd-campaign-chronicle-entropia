# Slovník názvov

Kanonické tvary mien, názvov a predmetov, ktoré sa opakujú v kronike. Záznamy (`03-` až `06-`) používajú **kanonický tvar**; zdrojové sedenia (`01-`, `02-`) si ponechávajú vlastný pravopis. Pred zápisom opakujúceho sa mena si tvar skontroluj cez `grep` v tomto súbore.

`python scripts/validate.py` hľadá v záznamoch **zakázané varianty** zo stĺpca 2 (mimo cieľov odkazov a názvov súborov) a hlási ich ako varovanie. Nový variant pridaj do stĺpca 2 až vtedy, keď ide o preklep alebo zavrhnutú podobu; aliasy, ktoré môžu označovať niečo iné, patria do poznámky (stĺpec 3), nie do zakázaných.

| Kanonický tvar | Zakázané varianty (kontroluje validate.py) | Poznámka |
|---|---|---|
| Iggwilv | Iggwylv, Iggwilw | Súbor `npc-025-tasha-iggwylv.md` sa nepremenúva (stabilný odkaz). V sedeniach sa vyskytujú obe podoby. |
| Aštarot | Astarot | „Astarot“ je len v názvoch súborov sedení (bez diakritiky). |
| Dráp Revenancera | Pazúr, Pazúra, Pazúru, Pazúrom | V sedení 027 sa predmet nazýva „Pazúr Revenancera“. Že ide o ten istý predmet ako Dráp, potvrdil používateľ 30. 11. 2026; v záznamoch sa používa len „Dráp“ (sedenia v `02-corrected-sessions/` si názov ponechávajú). |
| Brechajúci démon | | Sedenie 027 hovorí „U Chechtajúceho démona“ ako o tvrdení Simulacra; totožnosť s hostincom z 031 zápis výslovne neuvádza. Neslučovať bez potvrdenia. |
| Stocove krídla | | Názov kúzla presne ako v sedeniach 027 a 039 (aj v tvare „Stocových krídel“). Neopravovať. |
| Svetlonoši | | |
| Šedé ruky | Šedé Ruky | „Šedé plášte“ je synonymné označenie tej istej frakcie; kanonický názov v štruktúrovaných záznamoch je Šedé ruky. |
| Čiernoprútova veža | | |
| Kubická brána | | |
| Ssazaram | Ssazarám, Sazaram | |
| Haruman | | |
| Zariel | | |
| Simulacrum Tashy | | Označenia „falošná Tasha“ a „klon“ používa Gorim, resp. Marilith; identifikáciu ako Simulacrum uviedol Ssazaram (sedenie 026). |
| Dunivá čepeľ (Booming Blade) | | Výrazy „Dunivé žezlo“, „Dunivá čepeľ“ a „Dunivka“ v Gorimových rozprávaniach označujú jeho útok zbraňou zosilnený cantripom Dunivá čepeľ (Booming Blade), nie samostatné kúzla ani rôzne predmety. |
