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

## Čo sa upravuje kde

| Chcem zmeniť | Kde |
|---|---|
| názov, podnázov, pätičku | `site/site.json` |
| úvodnú stránku | `site/home.md` |
| čo sa publikuje | `include` a `exclude_files` v `site/site.json` |
| vzhľad | konštanta `CSS` v `scripts/build_site.py` |
| povoliť indexovanie vyhľadávačmi | `"noindex": false` v `site/site.json` |

## Poznámky

- Odkazy medzi súbormi, na kotvy a vyhľadávanie fungujú automaticky; po zmene súborov nič nepíšeš ručne.
- Odkaz na nepublikovaný súbor sa na webe zobrazí ako obyčajný text s bodkovaným podčiarknutím.
- Zoznam navigácie sa skladá z registra postáv, línií a zoznamu sedení, takže nové sedenie a nová postava sa v menu objavia samy.
- Web neobsahuje ochranu pred spoilermi: obsahuje celý doterajší príbeh.
