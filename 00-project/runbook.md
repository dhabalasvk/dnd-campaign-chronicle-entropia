# Runbook: rutinná práca na projekte

Určené pre človeka (nie pre AI agenta). Agent ho nemá čítať a v smerovacej tabuľke `AGENTS.md` nie je. Pravidlá pre agenta sú v [AGENTS.md](../AGENTS.md), [rules.md](rules.md) a [git-workflow.md](git-workflow.md).

## 1. Zásada

Jedno sedenie = jeden cyklus = jeden PR. Ďalšie sedenie začni až po merge predchádzajúceho. Línie, `items.md` a časová os sa menia v každom sedení, takže paralelné vetvy by robili konflikty.

## 2. Cyklus pre jedno sedenie

| Krok | Kto | Čo |
|---|---|---|
| 1. Príprava | ty | Zdrojové sedenie musí byť v `01-source-sessions/` na `main`. Nové sedenie (107 a ďalšie) pridaj sám v samostatnom malom PR a spusti `python scripts/validate.py --write-manifest`. Agent manifest nemení. |
| 2. Návrh (Phase A) | agent | Nový chat, krátke zadanie nižšie, nič sa nezapisuje. |
| 3. Kontrola návrhu | ty | Kontrolný zoznam v časti 4. Agentovi pošli len opravy. |
| 4. Zápis | agent | Po schválení: vetva `session/NNN-...`, jeden PR, bez merge. |
| 5. Kontrola PR | ty + CI | Časť 5. |
| 6. Merge | ty | **Create a merge commit** (nie squash, nie rebase). |

## 3. Zadania (kopíruj)

Zadania nechaj krátke. Pravidlá sú v repozitári, neopakuj ich.

**Návrh** (nový chat pre každé sedenie):

```text
Prečítaj AGENTS.md na vetve main a riaď sa jeho smerovacou tabuľkou.
Úloha: spracuj sedenie NNN podľa skillu process-entropia-session, len Phase A.
Nič nezapisuj, nevytváraj vetvu ani PR.
Na začiatku vypíš prečítané súbory. Línie rieš cez 06-campaign/INDEX.md; ku každej nedotknutej
línii daj jednoriadkový dôvod. Ak nevieš spustiť skripty, napíš to a nič z nich nevymýšľaj.
```

**Opravy návrhu** (pošli len zmeny, ktoré chceš):

```text
Phase A pre sedenie NNN schvaľujem s týmito zmenami. Stále nič nezapisuj; po úpravách mi pošli
iba zmenené časti, nie celý návrh znova.
1. ...
2. ...
```

**Zápis:**

```text
Schvaľujem Phase A pre sedenie NNN <s týmito zmenami: ...>.
Vytvor vetvu session/NNN-..., zapíš len schválené zmeny, otvor PR do main. Nemerguj.
Skripty nespúšťaj, kontroly spraví CI. Indexy neupravuj.
V popise PR uveď zoznam zmenených súborov a to, čo si nemohol overiť.
```

**Oprava v otvorenom PR:**

```text
V PR #N oprav: <body>. Zmeň len tieto miesta, na tej istej vetve.
```

**Oprava už spracovaného sedenia** (vetva `fix/session-NNN-...`):

```text
Skontroluj opravenú kópiu sedenia NNN voči zdroju. Navrhni len konkrétne chyby ako pôvodný a nový
text, bez prepisu celku. Nič nezapisuj.
```

## 4. Kontrola návrhu (Phase A)

- [ ] Agent vypísal prečítané súbory a nečítal celé priečinky (`01-`, `02-`, všetky línie).
- [ ] **Dátumy a nadpisy** v opravenom texte sú presne ako v origináli a nič sa nedopočítalo (napr. "26th" musí byť v zdroji).
- [ ] **Opravený text** má len jazykové opravy: žiadne delenie viet, preškolenie slovies ani reštrukturalizácia.
- [ ] **Tvrdenia NPC a Gorimove závery** nie sú Potvrdené. Čítaj slovesá: "podľa Gorima sa zdalo" nie je to isté ako "dokázal".
- [ ] Fakty sú pripísané správnej postave a každý má zdroj.
- [ ] Nové NPC: vyplnený **Postoj k družine** bez podmienok typu "ak prijmeme...". Neisté identity sú oddelené záznamy.
- [ ] **Súbory "bez zmeny"** agent buď prečítal, alebo ich kryje index. Neprečítané, ale "bez zmeny", je varovný signál.
- [ ] **Línie:** detail je v jednej línii, druhá má len odkaz. Žiadna línia nemá skopírovaný stav inej. Každá nedotknutá línia má jednoriadkový dôvod.
- [ ] Boj: len výsledok, bez priebehu.
- [ ] Návrh má všetkých sedem častí a priznáva, že skripty nespustil.

## 5. Kontrola PR

1. V zozname súborov **nie je zmena v `01-source-sessions/`** (okrem schváleného pridania nového sedenia).
2. Komentár CI nehlási chyby. Varovania si prečítaj, nie všetky sú problém.
3. Opravená kópia sa od zdroja líši len jazykovo. CI kontroluje dátumy, čísla a štruktúru, zvyšok posúdiš ty. V GitHub diffe pridaj `?w=1`.
4. Nezmenilo sa nič nesúvisiace.
5. Index (`INDEX.md`) je aktuálny: CI ho buď opravila commitom, alebo ho pregeneruj lokálne (`python scripts/build_indexes.py`).
6. Ak CI chýba alebo zlyhá: pošli agentovi text komentára (alebo výpis z karty Actions mne) a nechaj opraviť.

Po merge: ak je PR chybný, vráť ho príkazom `git revert -m 1 <merge-commit>`. Preto sa používa merge commit.

## 6. Údržba (každých 5 až 10 sedení)

- **Veľkosť súborov.** V `06-campaign/INDEX.md` sleduj veľkosť línií (007 a 009 mali 10 až 12 KiB, hoci majú byť stručným stavom). Skráť ich v samostatnom PR (`docs/...`). To isté sleduj pri `lore.md`, `locations.md`, `items.md`; po zhruba 30 KiB ich rozdeľ.
- **Stavy línií.** Línie "Aktívna" bez nového zdroja sú pravdepodobne zastarané (typicky 001 a 005).
- **Kategórie NPC.** Prehodnoť podľa kumulatívneho významu, nie po jednom sedení.
- **Spotreba tokenov.** Porovnaj s predchádzajúcim obdobím. Ak rastie, zisti, ktorý súbor agent číta zbytočne.
- **Opakujúca sa chyba agenta.** Oprav raz v `rules.md` alebo `AGENTS.md`, nie v každom zadaní.
- **Manifest zdrojov** aktualizuj len pri schválenom pridaní alebo premenovaní sedenia.

## 7. Keď niečo nevyjde

| Situácia | Čo urobiť |
|---|---|
| Agent číta príliš veľa súborov | Pripomeň v zadaní "riaď sa smerovacou tabuľkou v AGENTS.md" a pozri, či sa pravidlo nemá doplniť do `AGENTS.md`. |
| Agent tvrdí, že skripty spustil | Nevery výstupu bez textu. Skripty beží CI; porovnaj s jej komentárom. |
| Agent zmenil `01-source-sessions/` | PR nemerguj. `python scripts/validate.py --git-base main` nahlási rozdiel. Zdroje sa menia len s tvojím súhlasom. |
| Agent upravil `INDEX.md` ručne | Zahoď zmenu a pregeneruj: `python scripts/build_indexes.py`. |
| Dva PR naraz a konflikt | Zlúč starší, druhý aktualizuj z `main` a nechaj ho opraviť, potom skontroluj línie a časovú os. |
| CI nespúšťa sa na commite od CI | Správanie GitHub Actions. Ak máš povinné kontroly, nastav `AUTO_FIX_INDEXES: "false"` vo workflowe. |

## 8. Čakajúce úpravy pravidiel

Odškrtni po zapracovaní.

- [ ] `AGENTS.md`, sekcia "Read selectively": pridať vetu

  ```text
  - If you cannot run the scripts in `scripts/`, do not simulate their output and do not edit `INDEX.md` files by hand. State this in the PR description; CI runs `validate.py`, `session_diff.py` and regenerates the indexes on every pull request.
  ```

- [ ] `SKILL.md`, Phase A, bod 4: pridať ôsmu časť

  ```text
  8. process report: files read; threads opened; each unaffected thread with a one-line reason; files for which "no change" is claimed (must have been read or covered by an INDEX entry); whether the scripts could be run.
  ```

- [ ] `SKILL.md`, Phase C: pridať vetu `If scripts cannot be run, rely on the CI report and say so.`
- [ ] `rules.md` R5: doplniť "Do not split or merge sentences; do not change verbs or word forms beyond a clear grammatical fix." (ak ju chceš explicitne)
- [ ] `rules.md` R3: doplniť "A character's own conclusion ("it turned out", "it seemed") is not a confirmed fact; keep the wording that shows whose conclusion it is."
- [ ] `rules.md` R4: poznámka o jednorazovej výnimke z normalizácie koncov riadkov (ak ešte nie je).
- [ ] Zapnutá ochrana vetvy `main` (zákaz priameho pushu, PR povinný). Over v nastaveniach GitHubu.
