# ТЗ: Škodovka Felda Turbo (`felda`)

> Живой документ. Любое новое число или изменение — дописывать сюда и добавлять строку в «История». Листы деталей: `design/blueprints/felda_parts/`, замер: `tools/blueprint.html?id=felda&an=1` (глубина) и `&col=side|front|rear` (текстура), генерация листов: `tools/parts.html`.

**Прототип:** Škoda Felicia. Размеры в таблице «прототип» – orientační (ověřit).

## A. Automaticky změřeno z modelu `public/models/cars/ai/felda.glb` (hloubkové mapy + textura, ±10–20 mm)

Souřadnice: **z = vzdálenost od předního konce (mm), výška od země, x od osy auta** (u bokorysu v listech je předek vpravo).

| veličina | model | prototyp (Škoda Felicia) |
|---|---|---|
| délka | 3855 | 3855 |
| šířka se zrcátky | 1927 | 1635 (bez zrcátek) |
| šířka karoserie bez zrcátek (max, y<850) | 1712 | 1635 |
| výška | 1497 | 1415 |
| rozvor | 2450 (prototyp); model: osy kol viz níže | 2450 |
| kolej | – | 1385 / 1400 |
| pneu / disky | viz kolo | 165/70 R13 … 185/60 R14 / 5J ×13/14, 4×100 |

**Kolo (model):** poloměr pneu 316 mm, šířka 205 mm, poloměr disku 194 mm; osy (z od předku, výška): [[757, 318], [759, 317], [3147, 335], [3145, 336]]

### Úhly a rozdělení horní linie (osa auta)

| díl | z od–do | výška od–do | délka po ploše | úhel | šířka (začátek → konec, max) | vzepětí ±300 / ±500 |
|---|---|---|---|---|---|---|
| Kapota | 250–950 | 872→1006 | 666 | 11.7° | 1492 → 1527 (max 1527) | 7.4 / 29.9 |
| Čelní sklo (plocha po ose) | 950–1700 | 1020→1433 | 786 | 32.4° | 1514 → 967 (max 1514) | 18.3 / 52.9 |
| Střecha | 1700–3150 | 1454→1472 | 1403 | 0.7° | 1173 → 1168 (max 1181) | 7.1 / 27.1 |
| Zadní sklo (plocha po ose) | 3150–3750 | 1464→981 | 787 | -38.8° | 1165 → 979 (max 1392) | 13.6 / 40.2 |

Vrchol střechy: z=2600, výška 1497. Čelní sklo začíná z=950, končí z=1700; zadní sklo z=3150–3750.

### Boční okna (z textury, obrys v listech `7x_okno_boc`)

| okno | z od–do | výška od–do | šířka × výška |
|---|---|---|---|
| 1 | 1248–2183 | 938–1412 | 935 × 474 |
| 2 | 2206–2977 | 968–1414 | 771 × 446 |
| 3 | 2873–3352 | 989–1427 | 479 × 438 |

### Čelní / zadní sklo, světla, zrcátka (pohled zepředu/zezadu; x od osy)

| prvek | x od–do | výška od–do | šířka × výška |
|---|---|---|---|
| čelní sklo | -716…710 | 1016–1442 | 1426 × 426 |
| zadní sklo | -671…672 | 1030–1437 | 1343 × 407 |
| přední světlo (jedno) | 386…668 | 647–771 | 282 × 124 |
| zadní světlo (jedno) | 673…794 | 730–978 | 121 × 248 |

### Nárazníky

- přední: výška do 725 mm, šířka 1675 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 12, '500': 33, '700': 82}
- zadní: výška do 620 mm, šířka 1675 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 4, '500': 17, '700': 45}

### Šířka karoserie podél délky (polovina, bez zrcátek, mm)
z200:786, z400:817, z600:827, z800:838, z1000:837, z1200:835, z1400:838, z1600:843, z1800:844, z2000:845, z2200:845, z2400:845, z2600:844, z2800:844, z3000:853, z3200:856, z3400:849, z3600:827, z3800:744

### Náklon bočnice (polovina šířky v rovině vrcholu střechy: výška → polovina šířky)
300:770, 400:794, 500:826, 600:842, 700:835, 800:838, 900:822, 1000:754, 1100:725, 1200:685, 1300:632, 1400:593

### Konvexnost čel (z od nejvyššího bodu středu, mm)
{'front': {450: {0: 0, 300: 22, 500: 46, 700: 98}, 550: {0: 0, 300: 12, 500: 35, 700: 80}}, 'rear': {450: {0: 0, 300: 4, 500: 17, 700: 46}, 550: {0: 0, 300: 4, 500: 16, 700: 41}}}

## B. Listy dílů (`design/blueprints/felda_parts/`)

| list | díl | ks | rozměr (š × v, mm) | poznámka |
|---|---|---|---|---|
| 04_kapota | Kapota | 1× | 666 × 1528 | rozvinutý půdorys po ploše: délka 666 mm, šířka 1492→1527 mm (max 1527), sklon 11.7°, vzepětí 7.4/29.9 mm (±300/±500);  |
| 05_celni_sklo_plocha | Čelní sklo (plocha po ose) | 1× | 786 × 1514 | rozvinutý půdorys po ploše: délka 786 mm, šířka 1514→967 mm (max 1514), sklon 32.4°, vzepětí 18.3/52.9 mm (±300/±500);  |
| 06_strecha | Střecha | 1× | 1403 × 1180 | rozvinutý půdorys po ploše: délka 1403 mm, šířka 1173→1168 mm (max 1181), sklon 0.7°, vzepětí 7.1/27.1 mm (±300/±500);  |
| 07_zadni_sklo_plocha | Zadní sklo (plocha po ose) | 1× | 787 × 1392 | rozvinutý půdorys po ploše: délka 787 mm, šířka 1165→979 mm (max 1392), sklon -38.8°, vzepětí 13.6/40.2 mm (±300/±500);  |
| 30_celni_sklo | Čelní sklo (pohled zepředu) | 1× | 1426 × 426 | průmět: šířka 1426 mm (dole/nahoře viz obrys), výška 1016–1442 mm |
| 31_zadni_sklo | Zadní sklo (pohled zezadu) | 1× | 1343 × 407 | průmět: šířka 1343 mm (dole/nahoře viz obrys), výška 1030–1437 mm |
| 40_svetlo_predni | Přední světlo (pár L+P, souměrně) | 2× | 1336 × 124 | jedno: 282 × 124 mm, x 386…668 od osy, výška 647–771 mm (z textury) |
| 42_svetlo_zadni | Zadní světlo (pár L+P, souměrně) | 2× | 1588 × 248 | jedno: 121 × 248 mm, x 673…794 od osy, výška 730–978 mm (z textury) |
| 50_kolo | Kolo (pneu + disk) | 4× | 632 × 632 | pneu r 316 mm, šířka 205 mm, disk r 194 mm, náboj r 63 mm; osy od předku: z 757/v 318, z 759/v 317, z 3147/v 335, z 3145/v 336 |
| 60_naraznik_predni | Přední nárazník | 1× | 1674 × 550 | výška 150–725 mm, vypouklost v půdorysu (výška 500): ±300 mm: 12, ±500 mm: 33, ±700 mm: 82 |
| 61_naraznik_zadni | Zadní nárazník | 1× | 1674 × 425 | výška 150–620 mm, vypouklost v půdorysu (výška 500): ±300 mm: 4, ±500 mm: 17, ±700 mm: 45 |
| 71_okno_boc | Boční okno 1 (z textury) | 2× | 935 × 474 | poloha od předku: z 1248–2183 mm, výška 938–1412 mm; obrys z textury modelu |
| 72_okno_boc | Boční okno 2 (z textury) | 2× | 771 × 446 | poloha od předku: z 2206–2977 mm, výška 968–1414 mm; obrys z textury modelu |
| 73_okno_boc | Boční okno 3 (z textury) | 2× | 479 × 438 | poloha od předku: z 2873–3352 mm, výška 989–1427 mm; obrys z textury modelu |
| 74_dvere | Dveře 1 (odvozeno z okna) | 2× | 935 × 1082 | obrys okna + spodní hrana 330 mm (práh); hrany dveří odvozené, švy v textuře nejsou |
| 75_dvere | Dveře 2 (odvozeno z okna) | 2× | 771 × 1084 | obrys okna + spodní hrana 330 mm (práh); hrany dveří odvozené, švy v textuře nejsou |

## Открытые вопросы
- [ ] Швы дверей/капота/багажника – из текстуры не видны (после разбиения в Blender).
- [ ] Интерьер и задняя часть – не измерены (только прототип по таблице).
- [ ] Сверить лист «светлá» с видом в игре.

## История
| дата | что изменено |
|---|---|
| 2026-12-13 | Полный автозамер: размеры, углы, выпуклости, окна/фонари из текстуры, листы деталей |
