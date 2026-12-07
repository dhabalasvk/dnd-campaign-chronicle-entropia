# Návod: pridávanie skladieb na SoundCloud

Tento návod opisuje, ako pridať ďalšiu skladbu na stránku [Hudba a zvuky](hudba.md). Nie je potrebné upravovať generátor webu ani JavaScript.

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
```

Vzorová URL je iba ilustračná. Nahraď ju celou skopírovanou URL z atribútu `src`; nevkladaj doslovný text `SEM_VLOZ_CELY_EMBED_ODKAZ`.

Každá skladba musí mať vlastný nadpis a vlastnú direktívu `:::soundcloud`. Existujúce skladby neupravuj, ak ich nechceš zámerne zmeniť.

## 3. Čo sa nastaví automaticky

- Každá skladba sa zobrazí ako samostatný SoundCloud prehrávač.
- Pod prehrávačom sa automaticky zobrazí vlastný posuvník hlasitosti v rozsahu 0–100 %.
- Predvolená hlasitosť je **50 %**.
- Hlasitosť každej skladby sa ovláda nezávisle.
- Netreba dopĺňať HTML, CSS ani JavaScript a netreba meniť `scripts/build_site.py`.

## 4. Skontroluj zmenu

Po pridaní skladby:

1. Skontroluj, či je nadpis správne napísaný a či je URL kompletná.
2. Spusti kontrolu repozitára:
   ```bash
   python scripts/validate.py
   ```
3. Zostav web:
   ```bash
   python scripts/build_site.py --strict
   ```
4. Otvor vygenerovanú stránku Hudba a zvuky a over, že sa prehrávač načíta, skladbu možno spustiť a posuvník hlasitosti funguje.

Ak prehrávač nefunguje, skontroluj najmä to, či si skopíroval celý obsah atribútu `src` z embed kódu a či skladba povoľuje vloženie na externé stránky.

## 5. Dôležité upozornenie k secret tokenom

Niektoré SoundCloud skladby používajú v embed URL parameter `secret_token`. Ak je taká URL uložená v tomto verejnom GitHub repozitári, token je verejne dostupný v zdrojovom Markdown súbore aj vo vygenerovanom webe. Nejde o súkromné uloženie tokenu. Pridávaj iba skladby, pri ktorých je zverejnenie embed URL prijateľné.
