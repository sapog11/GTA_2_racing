# ТЗ: Golfík IV GTI (`golfik`)

> Живой документ. Любое новое число или изменение — дописывать сюда и добавлять строку в «История». Листы деталей: `design/blueprints/golfik_parts/`, замер: `tools/blueprint.html?id=golfik&an=1` (глубина) и `&col=side|front|rear` (текстура), генерация листов: `tools/parts.html`.

**Прототип:** VW Golf IV (3dv.). Размеры в таблице «прототип» – orientační (ověřit).

## A. Automaticky změřeno z modelu `public/models/cars/ai/golfik.glb` (hloubkové mapy + textura, ±10–20 mm)

Souřadnice: **z = vzdálenost od předního konce (mm), výška od země, x od osy auta** (u bokorysu v listech je předek vpravo).

| veličina | model | prototyp (VW Golf IV (3dv.)) |
|---|---|---|
| délka | 4149 | 4149 |
| šířka se zrcátky | 1969 | 1735 (bez zrcátek) |
| šířka karoserie bez zrcátek (max, y<850) | 1752 | 1735 |
| výška | 1454 | 1440 |
| rozvor | 2511 (prototyp); model: osy kol viz níže | 2511 |
| kolej | – | 1513 / 1494 |
| pneu / disky | viz kolo | 205/55 R16 (GTI 225/45 R17) / 6.5–7.5J ×16/17, 5×100 |

**Kolo (model):** poloměr pneu 362 mm, šířka 337 mm, poloměr disku None mm; osy (z od předku, výška): [[893, 363], [896, 361], [3398, 362], [3403, 362]]

### Úhly a rozdělení horní linie (osa auta)

| díl | z od–do | výška od–do | délka po ploše | úhel | šířka (začátek → konec, max) | vzepětí ±300 / ±500 |
|---|---|---|---|---|---|---|
| Kapota | 250–1150 | 826→1012 | 889 | 12.4° | 1414 → 1406 (max 1523) | 6.6 / 25.3 |
| Čelní sklo (plocha po ose) | 1150–1950 | 1001→1382 | 799 | 28.6° | 1513 → 1223 (max 1513) | 15.4 / 46.5 |
| Střecha | 1950–3700 | 1398→1398 | 1756 | -0.0° | 1194 → 1032 (max 1194) | 9.6 / 28.7 |
| Zadní sklo (plocha po ose) | 3700–4050 | 1390→1021 | 453 | -55.9° | 554 → 881 (max 996) | 25.6 / 82.7 |

Vrchol střechy: z=2700, výška 1454. Čelní sklo začíná z=1150, končí z=1950; zadní sklo z=3700–4050.

### Boční okna (z textury, obrys v listech `7x_okno_boc`)

| okno | z od–do | výška od–do | šířka × výška |
|---|---|---|---|
| 1 | 1577–2643 | 888–1428 | 1066 × 540 |
| 2 | 2651–3521 | 919–1426 | 870 × 507 |

### Čelní / zadní sklo, světla, zrcátka (pohled zepředu/zezadu; x od osy)

| prvek | x od–do | výška od–do | šířka × výška |
|---|---|---|---|
| čelní sklo | -727…714 | 962–1411 | 1441 × 449 |
| zadní sklo | -620…619 | 969–1394 | 1239 × 425 |
| přední světlo (jedno) | -713…-618 | 613–737 | 95 × 124 |
| zadní světlo (jedno) | 403…785 | 714–930 | 382 × 216 |

### Nárazníky

- přední: výška do 625 mm, šířka 1725 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 13, '500': 50, '700': 126}
- zadní: výška do 575 mm, šířka 1725 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 11, '500': 16, '700': 87}

### Šířka karoserie podél délky (polovina, bez zrcátek, mm)
z200:756, z400:801, z600:863, z800:870, z1000:870, z1200:863, z1400:854, z1600:858, z1800:862, z2000:866, z2200:866, z2400:866, z2600:865, z2800:862, z3000:847, z3200:876, z3400:876, z3600:868, z3800:817, z4000:747

### Náklon bočnice (polovina šířky v rovině vrcholu střechy: výška → polovina šířky)
300:825, 400:816, 500:841, 600:864, 700:852, 800:837, 900:794, 1000:749, 1100:716, 1200:669, 1300:607, 1400:550

### Konvexnost čel (z od nejvyššího bodu středu, mm)
{'front': {450: {0: 0, 300: 15, 500: 57, 700: 136}, 550: {0: 0, 300: 17, 500: 56, 700: 131}}, 'rear': {450: {0: 0, 300: 11, 500: 32, 700: 105}, 550: {0: 0, 300: 10, 500: 5, 700: 75}}}

## B. Listy dílů (`design/blueprints/golfik_parts/`)

| list | díl | ks | rozměr (š × v, mm) | poznámka |
|---|---|---|---|---|
| 04_kapota | Kapota | 1× | 889 × 1524 | rozvinutý půdorys po ploše: délka 889 mm, šířka 1414→1406 mm (max 1523), sklon 12.4°, vzepětí 6.6/25.3 mm (±300/±500);  |
| 05_celni_sklo_plocha | Čelní sklo (plocha po ose) | 1× | 799 × 1512 | rozvinutý půdorys po ploše: délka 799 mm, šířka 1513→1223 mm (max 1513), sklon 28.6°, vzepětí 15.4/46.5 mm (±300/±500);  |
| 06_strecha | Střecha | 1× | 1756 × 1194 | rozvinutý půdorys po ploše: délka 1756 mm, šířka 1194→1032 mm (max 1194), sklon -0.0°, vzepětí 9.6/28.7 mm (±300/±500);  |
| 07_zadni_sklo_plocha | Zadní sklo (plocha po ose) | 1× | 453 × 996 | rozvinutý půdorys po ploše: délka 453 mm, šířka 554→881 mm (max 996), sklon -55.9°, vzepětí 25.6/82.7 mm (±300/±500);  |
| 08_vicko_hatch | Víko kufru (hatchback) | 1× | 1650 × 655 | vnitřní obrys = zadní sklo (díl 05) |
| 09_naraznik_predni | Přední nárazník (souměrný) | 1× | 1752 × 400 | souměrné podle osy auta (čerchovaná); otvory: mřížka, spodní mřížka, 2× mlhovky |
| 10_naraznik_zadni | Zadní nárazník (souměrný) | 1× | 1752 × 372 | obrys souměrný; výřez výfuku (Ø≈90 mm) je jen vpravo, x≈1355–1525 mm |
| 13_maska | Maska chladiče (souměrná) | 1× | 778 × 106 |  |
| 14_spodni_mrizka | Spodní mřížka (souměrná) | 1× | 640 × 52 |  |
| 19_vyfuk | Koncovka výfuku (2 trubky) | 1× | 170 × 95 | kryt 170 × 95 mm, 2 trubky Ø 75 mm; osa x=1392 / 1470 mm od boku, výška osy 262 mm; vpravo (po směru jízdy) |
| 20_spz | Registrační značka (přední i zadní) | 2× | 520 × 110 | EU značka 520 × 110 mm; zadní: x 724–1244 mm, y 450–560 mm (vystředěno 984) |
| 21_spoiler_strecha | Střešní spoiler (zadní) | 1× | 1000 × 115 | půdorys 1000 × 115 mm, výška profilu 40 mm; umístění: zadní horní hrana střechy, x≈384 mm od zádi |
| 22_klika | Vnější klika dveří | 2× | 150 × 45 | 150 × 45 mm; poloha: x 1705 mm od zádi, výška 795 mm |
| 23_stirace | Stěrače (řidič / spolujezdec) | 2× | 580 × 62 | 580 mm a 470 mm – orientační podle prototypu |
| 24_volant | Volant | 1× | 370 × 370 | Ø 370 mm, věnec 30 mm, náboj Ø 90 mm, 3 paprsky; orientační podle prototypu |
| 25_palubni_deska | Palubní deska (pohled zepředu) | 1× | 1400 × 380 | 1400 × 380 mm; přístrojový štít 420 × 150, 3 větrací mřížky 90 × 45, středový panel 200 × 140, odkládací schránka 330 × 190; orientační |
| 26_sedadlo | Přední sedadlo (profil) | 2× | 665 × 840 | sedák 480 × 110 mm, opěradlo sklon ≈ 105° (výška 640 mm), opěrka hlavy 90 × 200 mm; šířka sedadla 500 mm; orientační |
| 27_zadni_lavice | Zadní lavice (3 místa) | 1× | 1300 × 720 | sedák 1300 × 100 × 450 hloubka; opěradlo 1300 × 520 mm; orientační podle prototypu |
| 28_stredova_konzole | Středová konzole (shora) | 1× | 200 × 720 | 200 × 720 mm, přehazovačka páka Ø 30, výška 180 mm; ruční brzda; orientační |
| 30_celni_sklo | Čelní sklo (pohled zepředu) | 1× | 1441 × 449 | průmět: šířka 1441 mm (dole/nahoře viz obrys), výška 962–1411 mm |
| 31_zadni_sklo | Zadní sklo (pohled zezadu) | 1× | 1239 × 425 | průmět: šířka 1239 mm (dole/nahoře viz obrys), výška 969–1394 mm |
| 40_svetlo_predni | Přední světlo (pár L+P, souměrně) | 2× | 1426 × 124 | jedno: 95 × 124 mm, x -713…-618 od osy, výška 613–737 mm (z textury) |
| 42_svetlo_zadni | Zadní světlo (pár L+P, souměrně) | 2× | 1570 × 216 | jedno: 382 × 216 mm, x 403…785 od osy, výška 714–930 mm (z textury) |
| 50_kolo | Kolo (pneu + disk) | 4× | 724 × 724 | pneu r 362 mm, šířka 337 mm, disk r 261 mm, náboj r 72 mm; osy od předku: z 893/v 363, z 896/v 361, z 3398/v 362, z 3403/v 362 |
| 60_naraznik_predni | Přední nárazník | 1× | 1725 × 450 | výška 150–625 mm, vypouklost v půdorysu (výška 500): ±300 mm: 13, ±500 mm: 50, ±700 mm: 126 |
| 61_naraznik_zadni | Zadní nárazník | 1× | 1725 × 400 | výška 150–575 mm, vypouklost v půdorysu (výška 500): ±300 mm: 11, ±500 mm: 16, ±700 mm: 87 |
| 71_okno_boc | Boční okno 1 (z textury) | 2× | 1066 × 540 | poloha od předku: z 1577–2643 mm, výška 888–1428 mm; obrys z textury modelu |
| 72_okno_boc | Boční okno 2 (z textury) | 2× | 870 × 507 | poloha od předku: z 2651–3521 mm, výška 919–1426 mm; obrys z textury modelu |
| 74_dvere | Dveře 1 (odvozeno z okna) | 2× | 1066 × 1098 | obrys okna + spodní hrana 330 mm (práh); hrany dveří odvozené, švy v textuře nejsou |
| 75_dvere | Dveře 2 (odvozeno z okna) | 2× | 870 × 1096 | obrys okna + spodní hrana 330 mm (práh); hrany dveří odvozené, švy v textuře nejsou |

## 5. Přední čelo – rozestupy (pohled zepředu, x od boku auta, y od země)
| prvek | x od–do | šířka | y od–do | výška |
|---|---|---|---|---|
| přední světlo L | 285–583 | 298 | 600–729 | 129 |
| přední světlo P | 1385–1683 | 298 | 600–729 | 129 |
| horní mřížka (maska) | 595–1373 | 778 | 607–713 | 106 |
| dolní mřížka | 610–1358 | 748 | 285–404 | 119 |
| mlhovka L | 295–585 | 290 | 289–404 | 115 |
| mlhovka P | 1383–1673 | 290 | 289–404 | 115 |
| spodní mřížka | 664–1304 | 640 | 207–259 | 52 |
| zrcátko L | 0–187 | 187 | 885–1054 | 169 |

Mezery: světlo–maska 12 mm; mlhovka–dolní mřížka 25 mm; maska ↔ dolní mřížka (svisle) 203 mm; dolní mřížka ↔ spodní mřížka (svisle) 145 mm; rozteč mlhovek 1088 mm (osy 440 / 1528); rozteč světel 1100 mm (osy 434 / 1534). Nárazník: výška 400 mm (153–553), šířka 1752 mm.


## D. Интерьер (по прототипу Golf IV, orientační)
volant Ø 370; palubní deska 1400 × 380; sedák 480 × 110 × hloubka; opěradlo ≈105°; zadní lavice 1300 × (100+520); středová konzole 200 × 720. Листы 24–28.

## E. Дополнительно (SPZ, výfuk, spoiler, klika, stěrače)
- SPZ 520 × 110 (zadní: x 724–1244, y 450–560)
- výfuk: kryt 170×95 (x 1355–1525, y 215–310), 2 trubky Ø75 (x 1392/1470, y 262)
- střešní spoiler 1000 × 115 × 40
- klika 150 × 45 (x 1705 od zádi, y 795)
- stěrače 580 / 470 (orientační)

## Открытые вопросы
Закрыто 2026-12-13:
- [x] Фонари: измерены по текстуре модели (раздел A), а не по прототипу.
- [x] Границы окон: берутся из текстуры (чёрные зоны); двери выведены из окна + нижняя кромка 330 мм (швы в текстуре отсутствуют).
- [x] Радиус шины: **решение – оставить модельный** (343 мм, диск ≈255); прототип 316 мм – только справочно.
- [x] Ширина: кузов без зеркал ≈1730–1752 мм (соответствует прототипу 1735), 1969 мм – со зеркалами.
Остаётся: сверить интерьер (раздел D) с реальным прототипом, если он понадобится; швы дверей/капота появятся только после разбиения в Blender.

## История
| дата | что изменено |
|---|---|
| 2026-12-13 | Полный автозамер: размеры, углы, выпуклости, окна/фонари из текстуры, листы деталей |
