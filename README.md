# Entropia – kronika kampane

Zápisky a ďalšie podklady k D&D 5e kampani Entropia. Kronika zachytáva udalosti z pohľadu hráčskej družiny a Gorimovho rozprávania. Obsahuje pôvodné zápisy, jazykovo opravené verzie a štruktúrované poznámky o postavách, miestach, frakciách, predmetoch, lore a otvorených dejových líniách.

## Rýchla navigácia

- [Družina – Gorim, Kalten a Tristan](03-characters/party.md)
- [Register NPC](03-characters/README.md)
- [Aktívne a otvorené dejové línie](06-campaign/active-threads.md) ([index](06-campaign/INDEX.md))
- [Časová os – index dátumov](05-timeline/timeline.md)
- [Časová os – skrátená verzia](05-timeline/timeline-short.md)
- [Zápisy zo sedení](05-timeline/SESSIONS.md)
- [Udalosti podľa herného dátumu](05-timeline/dates/)

## Svet kampane

- [Hlbina – prehľad a kľúčové udalosti](04-world/hlbina.md)
  - [Správa a obrana](04-world/hlbina/sprava.md)
  - [Skupiny v meste](04-world/hlbina/skupiny.md)
  - [Miesta v meste](04-world/hlbina/miesta.md)
  - [Pod mestom](04-world/hlbina/pod-mestom.md)
- [Miesta mimo Hlbiny](04-world/locations.md)
- [Skupiny mimo Hlbiny](04-world/factions.md)
- [Predmety a významné objekty](04-world/items.md)
- [Lore a známe súvislosti](04-world/lore.md)
- [Index záznamov sveta](04-world/INDEX.md)

## Médiá a hudba

- [Hudba a zvuky](07-media/hudba.md) – SoundCloud skladby spojené s príbehom kampane; stránka obsahuje prehrávače a texty skladieb.
- [Návod na pridávanie skladieb](07-media/navod-pridavania-skladieb.md) – pridanie skladby, textu a nastavenie predvolenej hlasitosti.

## Zápisy zo sedení

- `01-source-sessions/` – pôvodné zápisy; ich obsah je nemenný a nové sedenia pridáva len používateľ. Nové zápisy (od sedenia 107) majú nadpis `# Názov` a herné dátumy ako samostatné tučné riadky `**Eleint 25th, 1499 DR (25.9.1499)**` ([formát](00-project/format-session.md)).
- `02-corrected-sessions/` – jazykovo opravené kópie pôvodných zápisov (nadpis a dátumové riadky sú identické so zdrojom). Všetky záznamy citujú tieto kópie.

## Pravidlá projektu a nástroje

Vstupný bod pre AI agentov je [AGENTS.md](AGENTS.md) (tvrdé pravidlá a smerovacia tabuľka). Podrobnosti: [pravidlá](00-project/rules.md), formáty ([sedenia](00-project/format-session.md), [NPC](00-project/format-npc.md), [svet](00-project/format-world.md), [časová os a línie](00-project/format-timeline.md)), [slovník názvov](00-project/glossary.md) a [Git workflow](00-project/git-workflow.md). Pre človeka: [runbook](00-project/runbook.md).

Kontrolné skripty (Python 3.9+, bez závislostí):

```bash
python scripts/validate.py          # odkazy, formát sedení a záznamov, register NPC, časová os, línie, zdroje, nemennosť 01-source-sessions
python scripts/validate.py --write-manifest   # po pridaní/úprave zdrojov (len používateľ)
python scripts/session_diff.py 026  # rozdiely medzi pôvodným a opraveným zápisom
python scripts/build_indexes.py     # pregeneruje 04-world/INDEX.md, 06-campaign/INDEX.md a 05-timeline/SESSIONS.md
```

Všetky štruktúrované informácie musia byť dohľadateľné k zdrojovému sedeniu. Tvrdenia NPC, dohady postáv a nepotvrdené informácie sa nesmú zapisovať ako objektívne potvrdené fakty.
