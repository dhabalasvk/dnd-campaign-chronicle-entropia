# Publikovanie kroniky ako webovej stránky

Web sa generuje zo súborov v `02-corrected-sessions/` až `06-campaign/` skriptom `scripts/build_site.py`. Nepublikujú sa `00-project/`, `01-source-sessions/`, `scripts/` ani `.agents/`. Úvodná stránka je `site/home.md`, nastavenia sú v `site/site.json`.

## Vyskúšanie u seba

```powershell
python scripts/build_site.py          # vytvorí priečinok _site/
start _site\index.html               # otvorí web v prehliadači (funguje aj bez servera)
```

Skript nepotrebuje žiadne balíky (stačí Python 3.9+). Výpis ukáže varovania, napríklad odkaz na nepublikovaný súbor. `_site/` pridaj do `.gitignore`.

## Zverejnenie cez GitHub Pages

1. Pridaj súbory z balíka (`scripts/build_site.py`, `site/`, `.github/workflows/pages.yml`) cez pull request a zlúč ho do `main`.
2. Na GitHub-e: **Settings → Pages → Build and deployment → Source: GitHub Actions**.
3. Po zlúčení (alebo v záložke **Actions → Publikovanie webu → Run workflow**) sa web postaví a zverejní. Adresa je v behu úlohy `deploy` a v Settings → Pages, zvyčajne `https://<používateľ>.github.io/<repozitár>/`.
4. Pošli kamarátom adresu. Kamaráti **nepotrebujú účet na GitHub-e**.
5. Od teraz sa web aktualizuje po každom zlúčenom PR.

**Pozor na súkromie.** Stránka je dostupná každému, kto pozná adresu. Je označená `noindex` a `robots.txt` bráni indexovaniu vyhľadávačmi, ale nie je to ochrana heslom. GitHub Pages z **privátneho** repozitára býva dostupné len na platených plánoch (over si to v Settings → Pages). Ak je repozitár privátny a plán bezplatný, pozri nižšie.

## Alternatíva pre privátny repozitár (Cloudflare Pages alebo Netlify)

Obe služby vedia zostaviť web priamo z privátneho repozitára a majú bezplatný plán (podmienky si over u poskytovateľa):

- build príkaz: `python scripts/build_site.py --out _site`
- priečinok s výstupom: `_site`
- verzia Pythonu: 3.12 (premenná prostredia `PYTHON_VERSION=3.12`)

Heslo alebo prihlásenie na stránku je u nich väčšinou platená funkcia; verejná adresa bez indexovania je zadarmo.

## Obrázky

Obrázky sú **len na webe**: ležia v `site/images/` a priraďujú sa v `site/images.json`. Nie sú v `02-` až `06-`, takže ich AI pri práci s kronikou nevidí a nič v zápisoch sa kvôli nim nemení.

1. Skopíruj súbor do `site/images/` (odporúčam JPG alebo WebP, do približne 300 KB; generátor obrázky nezmenšuje).
2. V `site/images.json` pridaj obrázok do `images` (jedno **id** = jeden fyzický súbor) a umiestni ho v `places`.

```json
{
  "images": {
    "mapa": {"file": "mapa-hlbiny.jpg", "alt": "Mapa Hlbiny", "caption": "Mapa Hlbiny"},
    "vajra": {"file": "vajra.jpg", "alt": "Vajra Safahr"}
  },
  "places": [
    {"page": "04-world/hlbina.md",                  "image": "mapa",  "where": "top", "size": "large"},
    {"page": "04-world/locations.md",               "image": "mapa",  "where": "after:Hád", "size": "medium"},
    {"page": "03-characters/npc/npc-010-*.md",      "image": "vajra", "where": "portrait"}
  ]
}
```

- **Jeden obrázok na viacerých miestach:** rovnaké `image` použiješ vo viacerých riadkoch `places` alebo zadáš viac stránok naraz: `"page": ["04-world/hlbina.md", "05-timeline/timeline-short.md"]`. Súbor sa na web skopíruje raz.
- **`page`:** cesta súboru v repozitári, môže mať hviezdičku (`03-characters/npc/npc-010-*.md`).
- **`where`:** `top` (pod nadpisom), `portrait` (malý obrázok vpravo hore, pre postavy), `bottom` (na konci) alebo `after:Názov sekcie` (za nadpisom sekcie, presne ako je v súbore).
- **Za konkrétny riadok (odsek alebo položku zoznamu):** `"where": "after-text:úryvok textu"` vloží obrázok **za** odsek, ktorý obsahuje daný úryvok; `"before-text:úryvok"` ho vloží **pred** neho. Príklad:

  ```json
  {"page": "02-corrected-sessions/026-*.md", "image": "cela", "where": "after-text:Gorim sa zobudil v cele", "size": "medium", "caption": "Cela"}
  ```

  - Stačí **krátky, ale jedinečný úryvok** z textu (aj z jeho stredu). Nezáleží na veľkých a malých písmenách ani na diakritike. Hľadá sa v zobrazenom texte, takže tučné písmo, odkazy ani `&nbsp;` nevadia.
  - Ak sa úryvok nachádza vo viacerých odsekoch, použije sa prvý a skript to vypíše ako varovanie. Vtedy pridaj dlhší úryvok alebo `"occurrence": 2` (druhý výskyt), `3` atď.
  - Ak je odsek položkou zoznamu, obrázok sa vloží za **celý zoznam** (a pri `before-text` pred celý zoznam), nie doprostred.
  - Ak sa úryvok nenájde (napríklad po oprave textu v zápise), skript vypíše varovanie a obrázok sa nezobrazí. Po úprave zápisov preto spusti `python scripts/build_site.py` a pozri varovania.
  - Obrázok sa teda neviaže na číslo riadku, ale na text; presun odsekov ho nepokazí, zmena samotného úryvku áno.
- **Obrázok vľavo od bloku s opisom:** `"where": "left-of-fields:úryvok textu"` umiestni obrázok vedľa celého bloku vlastností (napríklad bloku `Stav / Popis / História`). Úryvok slúži na nájdenie správneho bloku; môže byť z ľubovoľného jeho poľa. Príklad:

  ```json
  {"page": "04-world/items.md", "image": "cierny-prut", "where": "left-of-fields:Palica a odznak úradu Čierneho prúta", "size": "medium", "caption": "Čierny prút"}
  ```

  - Obrázok sa zobrazí vľavo a celý blok vlastností vpravo; blok zostane jeden celok.
  - Cieľom musí byť blok vlastností vytvorený z označených odrážok (napríklad `**Stav:**`, `**Popis:**`, `**História:**`). Samostatný odsek ani bežný zoznam sa týmto spôsobom necieli.
  - Ak úryvok nájde viac blokov, použije sa prvý a skript vypíše varovanie; konkrétny výskyt možno vybrať cez `"occurrence": 2` atď.
  - Na úzkych obrazovkách sa obrázok presunie nad text, aby zostal čitateľný.
- **`size`:** `small`, `medium`, `large` alebo `full`; pri `left-of-fields` určuje šírku obrázka v ľavom stĺpci. Pri ostatných spôsoboch umiestnenia platia doterajšie veľkosti a zarovnanie: `align` `left`, `center`, `right`. **`caption`** a **`alt`** môžeš pri umiestnení prepísať.
- **Skupina obrázkov (`group`):** Ak chceš zobraziť viac obrázkov vedľa seba, pridaj im rovnakú hodnotu parametra `group`. Všetky obrázky skupiny musia mať rovnaké `page` a `where`. Skupiny podporujú umiestnenie `after-text`.
  - Na desktopoch sa obrázky zobrazia v dvoch stĺpcoch.
  - Na mobilných zariadeniach sa automaticky zobrazia pod sebou.
  - Každý obrázok si zachová vlastný `alt`, `caption`, `caption_align` a odkaz na originálny súbor.
  - Obrázky bez parametra `group` sa zobrazujú pôvodným spôsobom.

  Príklad:

  ```json
  {
    "page": "02-corrected-sessions/052-*.md",
    "image": "victoro-cassalanter",
    "where": "after-text:Ja som zatiaľ zbehol",
    "size": "medium",
    "caption": "Victoro Cassalanter",
    "group": "cassalanter"
  },
  {
    "page": "02-corrected-sessions/052-*.md",
    "image": "amalia-cassalanter",
    "where": "after-text:Ja som zatiaľ zbehol",
    "size": "medium",
    "caption": "Amalia Cassalanter",
    "group": "cassalanter"
  }
- Obrázok klikom otvoríš vo veľkom. Súbor, ktorý nie je nikde použitý, sa na web nedostane a skript to vypíše ako poznámku. Chyby (chýbajúci súbor, neznáme id, sekcia sa nenašla) vypíše ako varovanie.

### Zarovnanie popisu obrázka

Parameter `caption_align` určuje zarovnanie textu popisu obrázka. Je nezávislý od parametra `align`, ktorý určuje zarovnanie samotného obrázka.

Podporované hodnoty:

- `left` – zarovnanie doľava
- `center` – zarovnanie na stred (predvolená hodnota)
- `right` – zarovnanie doprava

Ak parameter `caption_align` neuvedieš, popis sa automaticky zarovná na stred.

Príklad:

```json
{
  "page": "02-corrected-sessions/046-*.md",
  "image": "tasha",
  "where": "after-text:Konečne sme vstúpili do hlavnej",
  "size": "medium",
  "align": "center",
  "caption": "Iggwilv so zástupmi démonov",
  "caption_align": "left"
}
```

## Čo sa upravuje kde

| Chcem zmeniť | Kde |
|---|---|
| názov, podnázov, pätičku | `site/site.json` |
| úvodnú stránku | `site/home.md` |
| obrázky | `site/images/` a `site/images.json` |
| čo sa publikuje | `include` a `exclude_files` v `site/site.json` |
| vzhľad | konštanta `CSS` v `scripts/build_site.py` |
| povoliť indexovanie vyhľadávačmi | `"noindex": false` v `site/site.json` |

## Poznámky

- Odkazy medzi súbormi, na kotvy a vyhľadávanie fungujú automaticky; po zmene súborov nič nepíšeš ručne.
- Odkaz na nepublikovaný súbor sa na webe zobrazí ako obyčajný text s bodkovaným podčiarknutím.
- Zoznam navigácie sa skladá z registra postáv, línií a zoznamu sedení, takže nové sedenie a nová postava sa v menu objavia samy.
- Web neobsahuje ochranu pred spoilermi: obsahuje celý doterajší príbeh.
