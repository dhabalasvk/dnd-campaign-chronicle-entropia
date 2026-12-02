# Register postáv – Entropia

Centrálny register NPC. Hráčske postavy Gorim, Kalten a Tristan sú v [prehľade družiny](party.md) a v registri nie sú. Profily sú v priečinku `npc/` (`npc-NNN-meno.md`); ID je stabilné a nikdy sa nemení ani nepoužije znova. Informácie vychádzajú výhradne zo zápisov; neznáme údaje sa nedopĺňajú odhadom.

## Kategórie

Kategória vyjadruje význam postavy pre kampaň a ukladá sa v poli `Kategória` profilu (priečinok sa nemení). Posudzuje sa podľa kumulatívneho významu, nie podľa moci či titulu.

| Kategória | Kritérium |
|---|---|
| **major** | Postava, ktorá sa objavuje cez väčšinu kampane alebo rozhoduje o hlavných dejových líniách; bez nej by sa príbeh zmenil (zhruba 10+ sedení alebo zásadný vplyv na hlavnú líniu). |
| **important** | Významná úloha v samostatnej dejovej línii alebo udalosti, opakované stretnutia (zhruba 3+ sedenia) alebo trvalý dopad na družinu. |
| **minor** | Jednorazová alebo okrajová postava, zmienka alebo epizódny pomocník bez trvalého vplyvu. |

Kategóriu prehodnocuj podľa vývoja kampane (pozri `00-project/format-npc.md`). **Skupina** je tematická príslušnosť, jedna na postavu; nie je to frakcia ani vernosť.

## Register podľa skupín

### Spoločníci a spojenci družiny

| ID | Meno | Kat. | Stav | Rola |
|---|---|---|---|---|
| npc-001 | [Vran](npc/npc-001-vran.md) | major | živý | Spoločník družiny; po pobyte v ríši Entropie pod vplyvom Shar |
| npc-022 | [Zaryx](npc/npc-022-zaryx.md) | important | živý | Quasit, Gorimov familiár |
| npc-023 | [Asperius](npc/npc-023-asperius.md) | important | v držbe Kaltena | Prebudená esencia v Kaltenovom meči |
| npc-038 | [Svend Halfdanson](npc/npc-038-svend-halfdanson.md) | important | živý | Chlapec zachránený v osade, sprievodca družiny |
| npc-040 | [Aslaug](npc/npc-040-aslaug.md) | important | živá | Búrková obryňa, spojenkyňa družiny |
| npc-046 | [Mualio, Osamelý lovec](npc/npc-046-mualio.md) | minor | živý | Goliáš, lovec cestujúci s družinou |
| npc-068 | [Portia Dzuth](npc/npc-068-portia-dzuth.md) | important | živá | Dobrodružka z Rashemen vyslobodená z Chrámu noci |

### Vedenie a obrana Hlbiny

| ID | Meno | Kat. | Stav | Rola |
|---|---|---|---|---|
| npc-010 | [Vajra Safahr](npc/npc-010-vajra-safahr.md) | major | živá | Majsterka Čiernoprútovej veže, nositeľka Čierneho prúta |
| npc-014 | [Elminster](npc/npc-014-elminster.md) | major | živý | Ochranca Hlbiny, spojenec družiny |
| npc-015 | [Laeral Striebroruká](npc/npc-015-laeral-striebroruka.md) | major | živá | Vládkyňa Hlbiny |
| npc-016 | [Ulkoria Kameňodreň](npc/npc-016-ulkoria-kamenodren.md) | important | živá | Šéfka Bedlivého rádu, Gorimova príbuzná |
| npc-018 | [Durnan](npc/npc-018-durnan.md) | important | živý | Majiteľ Zívajúceho portálu, zástupca Červených šatiek |
| npc-020 | [Methrammar Aerasumeus](npc/npc-020-methrammar-aerasumeus.md) | minor | mŕtvy | Laeralin synovec, psionik |
| npc-032 | [Kansaldi Ohnivé oko](npc/npc-032-billeas.md) | minor | živý | Člen Šedých rúk, bojoval po boku družiny |
| npc-060 | [Dragomir Silmar](npc/npc-060-dragomir-silmar.md) | important | živý | Veliteľ vojakov Hlbiny, spojenec družiny |

### Obyvatelia a spojenci v meste

| ID | Meno | Kat. | Stav | Rola |
|---|---|---|---|---|
| npc-002 | [Bronwyn](npc/npc-002-bronwyn.md) | important | nezvestná | Trpaslíčia kontakt družiny, zmluva s Asmodeom |
| npc-003 | [Uriam](npc/npc-003-uriam.md) | important | živý | Uriasov syn, sprievodca družiny v Hlbine |
| npc-008 | [Liam](npc/npc-008-liam.md) | minor | mŕtvy | Učeň Čiernoprútovej veže zabitý pri útoku |
| npc-009 | [Dell Draslen](npc/npc-009-dell-draslen.md) | minor | neznámy | Syn sklárskeho majstra a Illiny Draslen |
| npc-012 | [Alathene Mesačný svit](npc/npc-012-alathene-mesacny-svit.md) | major | živá | Pani Vily mesačný svit, spojenkyňa družiny |
| npc-019 | [Stefen](npc/npc-019-stefen.md) | minor | neznámy | Návštevník Zívajúceho portálu s informáciami |
| npc-026 | [Draven](npc/npc-026-draven.md) | minor | živý | Alchymista, Bronwynin priateľ |
| npc-027 | [Dellov otec (meno neznáme)](npc/npc-027-dellov-otec.md) | minor | mŕtvy | Hlava cechu sklárov zabitá Kaltenom |
| npc-056 | [Diana](npc/npc-056-diana.md) | minor | mŕtva | Služobnica Selune, skúšky v mesačnom labyrinte |
| npc-057 | [Naneatha Suaril](npc/npc-057-naneatha-suaril.md) | important | živá | Predstavená Domu mesiaca |

### Thann, spiklenci a rody

| ID | Meno | Kat. | Stav | Rola |
|---|---|---|---|---|
| npc-004 | [Beatry](npc/npc-004-beatry.md) | important | mŕtva | Bojovníčka z veže, premenená; zomrela v hrade |
| npc-024 | [Astris Všetečná](npc/npc-024-astris-vsetecna.md) | important | neznáma | Novinárka; priznala spoluprácu s Thannom |
| npc-052 | [Victoro Cassalanter](npc/npc-052-victoro-cassalanter.md) | important | mŕtvy | Hlava rodu Cassalanter, uzavrel pakt s diablom |
| npc-053 | [Amalia Cassalanter](npc/npc-053-amalia-cassalanter.md) | minor | neznáma | Victoroova manželka, matka detí Cassalanterovcov |
| npc-054 | [Oswaldo Cassalanter](npc/npc-054-oswaldo-cassalanter.md) | minor | neznámy | Cassalanterovo dieťa, podľa Victora reťazový diabol |
| npc-055 | [Caladorn Cassalanter](npc/npc-055-caladorn-cassalanter.md) | minor | duch | Duch bývalého Otvoreného lorda |
| npc-058 | [Xanathar](npc/npc-058-xanathar.md) | important | nezvestný | Šéf Zlodejského cechu |
| npc-059 | [Arasta Davidovich](npc/npc-059-arasta-davidovich.md) | important | uväznená | Veľkňažka Lolth v podobe pavúčice |
| npc-062 | [Solomon Bleskavec](npc/npc-062-solomon-bleskavec.md) | minor | zadržaný | Vrah vojačky, Xanatharov agent |

### Služobníci Entropie

| ID | Meno | Kat. | Stav | Rola |
|---|---|---|---|---|
| npc-029 | [Illina Draslen](npc/npc-029-illina-draslen.md) | minor | väznená (sprostredkovane) | Nekromantka, manželka sklárskeho cechmajstra |
| npc-031 | [Agralak](npc/npc-031-agralak.md) | major | porazený | Illithid, hlavný nepriateľ v hrade |
| npc-045 | [Chronepsis](npc/npc-045-chronepsis.md) | major | neznámy | Greatwyrm, ničiteľ v službách Entropie |
| npc-050 | [Patrina Velikovna](npc/npc-050-patrina-velikovna.md) | important | neznáma | Veliteľka Šedých rúk; prevzala titul Čierneho prúta |
| npc-051 | [Corylus Thann](npc/npc-051-corylus-thann.md) | major | zajatý | Hlavný protivník v Hlbine; zajatý Šedými rukami |

### Tasha a veža v Háde

| ID | Meno | Kat. | Stav | Rola |
|---|---|---|---|---|
| npc-011 | [Urias](npc/npc-011-urias.md) | major | neznámy | Hlavný protivník; odsúdený Iggwilv, osud neznámy |
| npc-025 | [Tasha](npc/npc-025-tasha-iggwylv.md) | major | živá | Autorka Demonomiconu, pani Hádu |
| npc-033 | [Sorikin](npc/npc-033-sorikin.md) | important | mŕtvy | Inkubus, vydával sa za elfa |
| npc-034 | [Adimus](npc/npc-034-adimus.md) | minor | mŕtvy | Emisár Kelemvora uväznený v Háde |
| npc-035 | [Ssazaram](npc/npc-035-ssazaram.md) | important | zničený | Lich z veže, vydieral družinu |
| npc-036 | [Aštarot](npc/npc-036-astarot.md) | important | neznáma | Marilith z Veže v Háde |
| npc-037 | [Simulacrum Tashy](npc/npc-037-simulacrum-tashy.md) | important | neznáme | Staré Simulacrum Tashy |
| npc-047 | [Čiernonoc](npc/npc-047-ciernonoc.md) | minor | živý | Quasit, herold Iggwilv |
| npc-048 | [Ľadopád](npc/npc-048-ladopad.md) | minor | neznámy | Démonický drak pod citadelou |
| npc-049 | [Neznáma elfská kňažka](npc/npc-049-nezname-elfske-knazstvo.md) | minor | mŕtva | Zmrzačená elfská kňažka v mučiarni |

### Hostinec Brechajúci démon

| ID | Meno | Kat. | Stav | Rola |
|---|---|---|---|---|
| npc-039 | [Krásavec Tok](npc/npc-039-krasavec-tok.md) | important | živý | Hostinský Brechajúceho démona |
| npc-041 | [Hendrik](npc/npc-041-hendrik.md) | minor | mŕtvy | Vodca dobrodruhov z Baldurovej brány |
| npc-042 | [Haruman](npc/npc-042-haruman.md) | important | neznámy | Vodca výpravy z Avernu |
| npc-043 | [Ruago Alendar](npc/npc-043-ruago-alendar.md) | important | mŕtvy | Drow, vodca skupiny z Podtemna |

### Božstvá a vyššie mocnosti

| ID | Meno | Kat. | Stav | Rola |
|---|---|---|---|---|
| npc-007 | [Corellon Larethian](npc/npc-007-corellon-larethian.md) | minor | neznámy | Elfský boh; podľa družiny pán Myth Eithné |
| npc-044 | [Zariel](npc/npc-044-zariel.md) | important | neznáma | Pani Avernu, ponúka légiu diablov |
| npc-064 | [Keptolo](npc/npc-064-keptolo.md) | important | zničený (nepotvrdené) | Drowský boh hedonizmu, nárok na Kaltena |
| npc-065 | [Kiaransalee](npc/npc-065-kiaransalee.md) | important | neznáma | Bohyňa nemŕtvych, zjavila sa v krvavej a nehmotnej podobe |

### Shar, Selune a Podhorie

| ID | Meno | Kat. | Stav | Rola |
|---|---|---|---|---|
| npc-013 | [Vanrak](npc/npc-013-vanrak.md) | important | neznámy | Predok Alathene, odpadlík k Shar; osud neznámy |
| npc-030 | [Lorinth](npc/npc-030-lorinth.md) | important | neznámy | Shadar-kai, uctievač Shar |
| npc-066 | [Keresta Delvingstone](npc/npc-066-keresta-delvingstone.md) | important | živá | Veľkňažka Chrámu noci, upírka |
| npc-067 | [Umbraxakar](npc/npc-067-umbraxakar.md) | minor | mŕtvy | Tieňový drak z Chrámu noci |

### Halaster a jeho sústava

| ID | Meno | Kat. | Stav | Rola |
|---|---|---|---|---|
| npc-069 | [Halaster](npc/npc-069-halaster.md) | major | neznámy | Čarodej, majiteľ umelej sústavy |
| npc-070 | [Servilius](npc/npc-070-servilius.md) | important | živý | Správca Halasterovej sústavy |

### Staré záhady a jednorazové postavy

| ID | Meno | Kat. | Stav | Rola |
|---|---|---|---|---|
| npc-005 | [Korith Isken](npc/npc-005-korith-isken.md) | minor | neznámy | Baelnorn, strážca Myth Eithné |
| npc-006 | [Kragan](npc/npc-006-kragan.md) | minor | neznámy | Opitý človek z Myth Eithné |
| npc-017 | [Samark](npc/npc-017-samark.md) | minor | mŕtvy | Predchádzajúci Čierny prút, Vajrin učeň |
| npc-021 | [Kasvin Čiernoruký](npc/npc-021-kasvin-ciernoruky.md) | minor | mŕtvy | Majiteľ Tajuplných tajomstiev, zavraždený gnóm |
| npc-028 | [Kraken](npc/npc-028-kraken.md) | minor | neznámy | Príšera zo stôk |
| npc-061 | [Kara](npc/npc-061-kara.md) | minor | mŕtva | Kapitánka Šedých rúk |
| npc-063 | [Kelan](npc/npc-063-kelan.md) | minor | živý | Seržant hlbinských vojakov, svedok o žene s kvetom |

## Abecedný zoznam

| Meno | ID | Skupina |
|---|---|---|
| [Adimus](npc/npc-034-adimus.md) | npc-034 | Tasha a veža v Háde |
| [Agralak](npc/npc-031-agralak.md) | npc-031 | Entropia a Illithidi |
| [Alathene Mesačný svit](npc/npc-012-alathene-mesacny-svit.md) | npc-012 | Obyvatelia a spojenci v meste |
| [Amalia Cassalanter](npc/npc-053-amalia-cassalanter.md) | npc-053 | Thann, spiklenci a rody |
| [Arasta Davidovich](npc/npc-059-arasta-davidovich.md) | npc-059 | Thann, spiklenci a rody |
| [Aslaug](npc/npc-040-aslaug.md) | npc-040 | Spoločníci a spojenci družiny |
| [Asperius](npc/npc-023-asperius.md) | npc-023 | Spoločníci a spojenci družiny |
| [Astris Všetečná](npc/npc-024-astris-vsetecna.md) | npc-024 | Thann, spiklenci a rody |
| [Aštarot](npc/npc-036-astarot.md) | npc-036 | Tasha a veža v Háde |
| [Beatry](npc/npc-004-beatry.md) | npc-004 | Thann, spiklenci a rody |
| [Bronwyn](npc/npc-002-bronwyn.md) | npc-002 | Obyvatelia a spojenci v meste |
| [Caladorn Cassalanter](npc/npc-055-caladorn-cassalanter.md) | npc-055 | Thann, spiklenci a rody |
| [Chronepsis](npc/npc-045-chronepsis.md) | npc-045 | Služobníci Entropie |
| [Corellon Larethian](npc/npc-007-corellon-larethian.md) | npc-007 | Božstvá a vyššie mocnosti |
| [Corylus Thann](npc/npc-051-corylus-thann.md) | npc-051 | Entropia a Illithidi |
| [Čiernonoc](npc/npc-047-ciernonoc.md) | npc-047 | Tasha a veža v Háde |
| [Dell Draslen](npc/npc-009-dell-draslen.md) | npc-009 | Obyvatelia a spojenci v meste |
| [Dellov otec (meno neznáme)](npc/npc-027-dellov-otec.md) | npc-027 | Obyvatelia a spojenci v meste |
| [Diana](npc/npc-056-diana.md) | npc-056 | Obyvatelia a spojenci v meste |
| [Dragomir Silmar](npc/npc-060-dragomir-silmar.md) | npc-060 | Vedenie a obrana Hlbiny |
| [Draven](npc/npc-026-draven.md) | npc-026 | Obyvatelia a spojenci v meste |
| [Durnan](npc/npc-018-durnan.md) | npc-018 | Vedenie a obrana Hlbiny |
| [Elminster](npc/npc-014-elminster.md) | npc-014 | Vedenie a obrana Hlbiny |
| [Halaster](npc/npc-069-halaster.md) | npc-069 | Halaster a jeho sústava |
| [Haruman](npc/npc-042-haruman.md) | npc-042 | Hostinec Brechajúci démon a Averno |
| [Hendrik](npc/npc-041-hendrik.md) | npc-041 | Hostinec Brechajúci démon a Averno |
| [Illina Draslen](npc/npc-029-illina-draslen.md) | npc-029 | Entropia a Illithidi |
| [Kansaldi Ohnivé oko](npc/npc-032-billeas.md) | npc-032 | Vedenie a obrana Hlbiny |
| [Kara](npc/npc-061-kara.md) | npc-061 | Staré záhady a jednorazové postavy |
| [Kasvin Čiernoruký](npc/npc-021-kasvin-ciernoruky.md) | npc-021 | Staré záhady a jednorazové postavy |
| [Kelan](npc/npc-063-kelan.md) | npc-063 | Staré záhady a jednorazové postavy |
| [Keptolo](npc/npc-064-keptolo.md) | npc-064 | Božstvá a vyššie mocnosti |
| [Keresta Delvingstone](npc/npc-066-keresta-delvingstone.md) | npc-066 | Shar, Selune a Podhorie |
| [Kiaransalee](npc/npc-065-kiaransalee.md) | npc-065 | Božstvá a vyššie mocnosti |
| [Korith Isken](npc/npc-005-korith-isken.md) | npc-005 | Staré záhady a jednorazové postavy |
| [Kragan](npc/npc-006-kragan.md) | npc-006 | Staré záhady a jednorazové postavy |
| [Kraken](npc/npc-028-kraken.md) | npc-028 | Staré záhady a jednorazové postavy |
| [Krásavec Tok](npc/npc-039-krasavec-tok.md) | npc-039 | Hostinec Brechajúci démon a Averno |
| [Ľadopád](npc/npc-048-ladopad.md) | npc-048 | Tasha a veža v Háde |
| [Laeral Striebroruká](npc/npc-015-laeral-striebroruka.md) | npc-015 | Vedenie a obrana Hlbiny |
| [Liam](npc/npc-008-liam.md) | npc-008 | Obyvatelia a spojenci v meste |
| [Lorinth](npc/npc-030-lorinth.md) | npc-030 | Shar, Selune a Podhorie |
| [Methrammar Aerasumeus](npc/npc-020-methrammar-aerasumeus.md) | npc-020 | Vedenie a obrana Hlbiny |
| [Mualio, Osamelý lovec](npc/npc-046-mualio.md) | npc-046 | Spoločníci a spojenci družiny |
| [Naneatha Suaril](npc/npc-057-naneatha-suaril.md) | npc-057 | Obyvatelia a spojenci v meste |
| [Neznáma elfská kňažka](npc/npc-049-nezname-elfske-knazstvo.md) | npc-049 | Tasha a veža v Háde |
| [Oswaldo Cassalanter](npc/npc-054-oswaldo-cassalanter.md) | npc-054 | Thann, spiklenci a rody |
| [Patrina Velikovna](npc/npc-050-patrina-velikovna.md) | npc-050 | Entropia a Illithidi |
| [Portia Dzuth](npc/npc-068-portia-dzuth.md) | npc-068 | Spoločníci a spojenci družiny |
| [Ruago Alendar](npc/npc-043-ruago-alendar.md) | npc-043 | Hostinec Brechajúci démon a Averno |
| [Samark](npc/npc-017-samark.md) | npc-017 | Staré záhady a jednorazové postavy |
| [Servilius](npc/npc-070-servilius.md) | npc-070 | Halaster a jeho sústava |
| [Simulacrum Tashy](npc/npc-037-simulacrum-tashy.md) | npc-037 | Tasha a veža v Háde |
| [Solomon Bleskavec](npc/npc-062-solomon-bleskavec.md) | npc-062 | Thann, spiklenci a rody |
| [Sorikin](npc/npc-033-sorikin.md) | npc-033 | Tasha a veža v Háde |
| [Ssazaram](npc/npc-035-ssazaram.md) | npc-035 | Tasha a veža v Háde |
| [Stefen](npc/npc-019-stefen.md) | npc-019 | Obyvatelia a spojenci v meste |
| [Svend Halfdanson](npc/npc-038-svend-halfdanson.md) | npc-038 | Spoločníci a spojenci družiny |
| [Tasha](npc/npc-025-tasha-iggwylv.md) | npc-025 | Tasha a veža v Háde |
| [Ulkoria Kameňodreň](npc/npc-016-ulkoria-kamenodren.md) | npc-016 | Vedenie a obrana Hlbiny |
| [Umbraxakar](npc/npc-067-umbraxakar.md) | npc-067 | Shar, Selune a Podhorie |
| [Uriam](npc/npc-003-uriam.md) | npc-003 | Obyvatelia a spojenci v meste |
| [Urias](npc/npc-011-urias.md) | npc-011 | Tasha a veža v Háde |
| [Vajra Safahr](npc/npc-010-vajra-safahr.md) | npc-010 | Vedenie a obrana Hlbiny |
| [Vanrak](npc/npc-013-vanrak.md) | npc-013 | Shar, Selune a Podhorie |
| [Victoro Cassalanter](npc/npc-052-victoro-cassalanter.md) | npc-052 | Thann, spiklenci a rody |
| [Vran](npc/npc-001-vran.md) | npc-001 | Spoločníci a spojenci družiny |
| [Xanathar](npc/npc-058-xanathar.md) | npc-058 | Thann, spiklenci a rody |
| [Zariel](npc/npc-044-zariel.md) | npc-044 | Božstvá a vyššie mocnosti |
| [Zaryx](npc/npc-022-zaryx.md) | npc-022 | Spoločníci a spojenci družiny |

## Pravidlá registra

- Každá NPC má jeden súbor `npc/npc-NNN-meno.md`; register, súbor a polia `ID`, `Kategória`, `Skupina` musia súhlasiť (`validate.py`).
- Nová postava: najprv hľadaj v registri (aj podľa alias), potom pridaj profil z `TEMPLATE.md`, riadok do skupiny a do abecedného zoznamu.
- Podobnosť mien nie je dôkazom totožnosti; pri neistote ostávajú záznamy oddelené.
- Pole `Stav` je posledný známy stav (živý, mŕtvy, zajatý, nezvestný, neznámy, …); `Rola` je krátky popis na pár slov.
- Postoj k družine určuj podľa škály v [pravidlách pre NPC záznamy](../00-project/format-npc.md#postoj-k-družine).
