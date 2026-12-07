# Návod: pridávanie skladieb na SoundCloud

Tento návod opisuje, ako pridať ďalšiu skladbu na stránku [Hudba a zvuky](hudba.md), doplniť jej text a zmeniť predvolenú hlasitosť.

## 1. Priprav si odkaz na prehrávač

1. Otvor skladbu na [SoundCloude](https://soundcloud.com/).
2. V ponuke skladby vyber **Share** a následne kartu **Embed**.
3. Skopíruj kód prehrávača (embed code).
4. V skopírovanom kóde nájdi atribút `src="..."` a skopíruj celý jeho obsah – teda URL začínajúcu na `https://w.soundcloud.com/player/...`.

Použi URL z embed kódu, nie obyčajný odkaz na stránku skladby. Ak SoundCloud pri skladbe zobrazí secret token, musí zostať súčasťou URL, inak nemusí byť možné skladbu prehrať.

## 2. Pridaj skladbu do `hudba.md`

Otvor súbor `07-media/hudba.md`. Na koniec pridaj nadpis s interpretom a názvom skladby a pod neho direktívu `:::soundcloud` s celou URL z predchádzajúceho kroku.

Vzor:

```markdown
## Interpret – Názov skladby

:::soundcloud https://w.soundcloud.com/player/?url=SEM_VLOZ_CELY_EMBED_ODKAZ&ďalšie-parametre

:::lyrics
Text skladby bude doplnený.
:::
```

Vzorová URL je iba ilustračná. Nahraď ju celou skopírovanou URL z atribútu `src`; nevkladaj doslovný text `SEM_VLOZ_CELY_EMBED_ODKAZ`.

Každá skladba musí mať vlastný nadpis a vlastnú direktívu `:::soundcloud`. Blok `:::lyrics` je voliteľný, ale ak ho použiješ, musí byť ukončený samostatným riadkom `:::`. Text môže obsahovať viac riadkov a odsekov. Blok sa na stránke zobrazí ako rozbaľovacia sekcia **Zobraziť text skladby**, ktorá je predvolene zatvorená.

Ak text skladby zatiaľ nemáš, ponechaj zástupný text `Text skladby bude doplnený.`. Keď budeš mať skutočný text, nahraď ním iba obsah bloku `:::lyrics`; prehrávač ani jeho URL meniť nemusíš.

## 3. Zmeň predvolenú hlasitosť

Predvolená hlasitosť všetkých SoundCloud prehrávačov sa nastavuje na jednom mieste v súbore `scripts/build_site.py`, v konštante na začiatku súboru:

```python
SOUNDCLOUD_DEFAULT_VOLUME = 50
```

Zmeň číslo na požadovanú hodnotu od **0 do 100** (napríklad `35` znamená 35 %). Hodnota sa použije pre každý prehrávač pri načítaní stránky a nastaví aj počiatočnú polohu jeho posuvníka. Po načítaní môže návštevník hlasitosť každej skladby meniť samostatne; zmena posuvníka jedného prehrávača neovplyvní ostatné.

Po úprave konštanty znovu zostav web, aby sa zmena prejavila vo vygenerovaných stránkach.

## 4. Čo sa nastaví automaticky

- Každá skladba sa zobrazí ako samostatný SoundCloud prehrávač.
- Pod prehrávačom sa zobrazí vlastný posuvník hlasitosti v rozsahu 0–100 %.
- Predvolená hlasitosť je určená konštantou `SOUNDCLOUD_DEFAULT_VOLUME` (aktuálne 50 %).
- Text skladby sa zobrazí v samostatnej rozbaľovacej sekcii, predvolene zatvorenej.
- Pri pridávaní ďalšej skladby alebo textu nie je potrebné upravovať generátor ani JavaScript. Generátor uprav iba vtedy, keď chceš zmeniť predvolenú hlasitosť.

## 5. Skontroluj zmenu

Po pridaní skladby alebo úprave predvolenej hlasitosti:

1. Skontroluj, či je nadpis správne napísaný a či je URL kompletná.
2. Spusti kontrolu repozitára:
   ```bash
   python scripts/validate.py
   ```
3. Zostav web:
   ```bash
   python scripts/build_site.py --strict
   ```
4. Otvor vygenerovanú stránku Hudba a zvuky a over, že sa prehrávač načíta, skladbu možno spustiť, posuvník hlasitosti funguje a text sa dá rozbaliť.

Ak prehrávač nefunguje, skontroluj najmä to, či si skopíroval celý obsah atribútu `src` z embed kódu a či skladba povoľuje vloženie na externé stránky.

## 6. Dôležité upozornenie k secret tokenom

Niektoré SoundCloud skladby používajú v embed URL parameter `secret_token`. Ak je taká URL uložená v tomto verejnom GitHub repozitári, token je verejne dostupný v zdrojovom Markdown súbore aj vo vygenerovanom webe. Nejde o súkromné uloženie tokenu. Pridávaj iba skladby, pri ktorých je zverejnenie embed URL prijateľné.
