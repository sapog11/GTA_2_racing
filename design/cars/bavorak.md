# ТЗ: Bavorák E46 (`bavorak`)

> Живой документ. Любое новое число или изменение — дописывать сюда и добавлять строку в «История». Листы деталей: `design/blueprints/bavorak_parts/`, замер: `tools/blueprint.html?id=bavorak&an=1` (глубина) и `&col=side|front|rear` (текстура), генерация листов: `tools/parts.html`.

**Прототип:** BMW řady 3 E46 sedan. Размеры в таблице «прототип» – orientační (ověřit).

## A. Automaticky změřeno z modelu `public/models/cars/ai/bavorak.glb` (hloubkové mapy + textura, ±10–20 mm)

Souřadnice: **z = vzdálenost od předního konce (mm), výška od země, x od osy auta** (u bokorysu v listech je předek vpravo).

| veličina | model | prototyp (BMW řady 3 E46 sedan) |
|---|---|---|
| délka | 4471 | 4471 |
| šířka se zrcátky | 2012 | 1739 (bez zrcátek) |
| šířka karoserie bez zrcátek (max, y<850) | 1830 | 1739 |
| výška | 1365 | 1415 |
| rozvor | 2725 (prototyp); model: osy kol viz níže | 2725 |
| kolej | – | 1480 / 1488 |
| pneu / disky | viz kolo | 205/55 R16 … 225/45 R17 / 7–7.5J ×16/17, 5×120 |

**Kolo (model):** poloměr pneu 371 mm, šířka 299 mm, poloměr disku 260 mm; osy (z od předku, výška): [[934, 372], [929, 369], [3489, 378], [3489, 375]]

### Úhly a rozdělení horní linie (osa auta)

| díl | z od–do | výška od–do | délka po ploše | úhel | šířka (začátek → konec, max) | vzepětí ±300 / ±500 |
|---|---|---|---|---|---|---|
| Kapota | 200–1500 | 733→978 | 1340 | 10.7° | 892 → 1468 (max 1590) | 8.2 / 38.9 |
| Čelní sklo (plocha po ose) | 1500–2150 | 1008→1301 | 623 | 28.0° | 1132 → 1233 (max 1360) | 17.3 / 50.1 |
| Střecha | 2150–3150 | 1320→1335 | 1005 | 0.8° | 1197 → 1132 (max 1205) | 8.4 / 25.2 |
| Zadní sklo (plocha po ose) | 3150–3950 | 1323→1034 | 808 | -21.1° | 1165 → 1332 (max 1375) | 16.1 / 52.6 |
| Zadní horní plocha (víko / zadní část) | 3950–4350 | 1016→984 | 352 | -5.2° | 1489 → 1124 (max 1525) | 5.2 / 16.2 |

Vrchol střechy: z=2600, výška 1364. Čelní sklo začíná z=1500, končí z=2150; zadní sklo z=3150–3950.

### Boční okna (z textury, obrys v listech `7x_okno_boc`)

| okno | z od–do | výška od–do | šířka × výška |
|---|---|---|---|
| 1 | 1867–3422 | 904–1301 | 1555 × 397 |

### Čelní / zadní sklo, světla, zrcátka (pohled zepředu/zezadu; x od osy)

| prvek | x od–do | výška od–do | šířka × výška |
|---|---|---|---|
| čelní sklo | -730…746 | 925–1311 | 1476 × 386 |
| zadní sklo | -665…669 | 1003–1336 | 1334 × 333 |
| přední světlo (jedno) | -757…-623 | 575–703 | 134 × 128 |
| spodní otvor / mlhovka (jedno) | -753…-617 | 329–374 | 136 × 45 |
| zadní světlo (jedno) | 745…807 | 714–851 | 62 × 137 |

### Nárazníky

- přední: výška do 350 mm, šířka 1775 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 25, '500': 73, '700': 153}
- zadní: výška do 620 mm, šířka 1800 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 49, '500': 36, '700': 3}

### Šířka karoserie podél délky (polovina, bez zrcátek, mm)
z200:767, z400:850, z600:896, z800:907, z1000:911, z1200:907, z1400:905, z1600:906, z1800:906, z2000:906, z2200:907, z2400:908, z2600:909, z2800:909, z3000:910, z3200:909, z3400:915, z3600:910, z3800:895, z4000:866, z4200:835, z4400:750

### Náklon bočnice (polovina šířky v rovině vrcholu střechy: výška → polovina šířky)
200:825, 300:865, 400:874, 500:894, 600:880, 700:888, 800:882, 900:810, 1000:739, 1100:692, 1200:628, 1300:570

### Konvexnost čel (z od nejvyššího bodu středu, mm)
{'front': {450: {0: 0, 300: 27, 500: 78, 700: 158}, 550: {0: 0, 300: 23, 500: 126, 700: 180}}, 'rear': {450: {0: 0, 300: 40, 500: 26, 700: 7}, 550: {0: 0, 300: 3, 500: 17, 700: 48}}}

## B. Listy dílů (`design/blueprints/bavorak_parts/`)

| list | díl | ks | rozměr (š × v, mm) | poznámka |
|---|---|---|---|---|
| 04_kapota | Kapota | 1× | 1340 × 1590 | rozvinutý půdorys po ploše: délka 1340 mm, šířka 892→1468 mm (max 1590), sklon 10.7°, vzepětí 8.2/38.9 mm (±300/±500);  |
| 05_celni_sklo_plocha | Čelní sklo (plocha po ose) | 1× | 623 × 1360 | rozvinutý půdorys po ploše: délka 623 mm, šířka 1132→1233 mm (max 1360), sklon 28.0°, vzepětí 17.3/50.1 mm (±300/±500);  |
| 06_strecha | Střecha | 1× | 1005 × 1204 | rozvinutý půdorys po ploše: délka 1005 mm, šířka 1197→1132 mm (max 1205), sklon 0.8°, vzepětí 8.4/25.2 mm (±300/±500);  |
| 07_zadni_sklo_plocha | Zadní sklo (plocha po ose) | 1× | 808 × 1376 | rozvinutý půdorys po ploše: délka 808 mm, šířka 1165→1332 mm (max 1375), sklon -21.1°, vzepětí 16.1/52.6 mm (±300/±500);  |
| 08_zadni_plocha | Zadní horní plocha (víko / zadní část) | 1× | 352 × 1526 | rozvinutý půdorys po ploše: délka 352 mm, šířka 1489→1124 mm (max 1525), sklon -5.2°, vzepětí 5.2/16.2 mm (±300/±500);  |
| 30_celni_sklo | Čelní sklo (pohled zepředu) | 1× | 1476 × 386 | průmět: šířka 1476 mm (dole/nahoře viz obrys), výška 925–1311 mm |
| 31_zadni_sklo | Zadní sklo (pohled zezadu) | 1× | 1334 × 333 | průmět: šířka 1334 mm (dole/nahoře viz obrys), výška 1003–1336 mm |
| 40_svetlo_predni | Přední světlo (pár L+P, souměrně) | 2× | 1514 × 128 | jedno: 134 × 128 mm, x -757…-623 od osy, výška 575–703 mm (z textury) |
| 41_mlhovka | Přední spodní otvor / mlhovka (pár L+P, souměrně) | 2× | 1506 × 45 | jedno: 136 × 45 mm, x -753…-617 od osy, výška 329–374 mm (z textury) |
| 42_svetlo_zadni | Zadní světlo (pár L+P, souměrně) | 2× | 1614 × 137 | jedno: 62 × 137 mm, x 745…807 od osy, výška 714–851 mm (z textury) |
| 50_kolo | Kolo (pneu + disk) | 4× | 742 × 742 | pneu r 371 mm, šířka 299 mm, disk r 260 mm, náboj r 74 mm; osy od předku: z 934/v 372, z 929/v 369, z 3489/v 378, z 3489/v 375 |
| 60_naraznik_predni | Přední nárazník | 1× | 1775 × 175 | výška 150–350 mm, vypouklost v půdorysu (výška 500): ±300 mm: 25, ±500 mm: 73, ±700 mm: 153 |
| 61_naraznik_zadni | Zadní nárazník | 1× | 1800 × 425 | výška 150–620 mm, vypouklost v půdorysu (výška 500): ±300 mm: 49, ±500 mm: 36, ±700 mm: 3 |
| 71_okno_boc | Boční okno 1 (z textury) | 2× | 1555 × 397 | poloha od předku: z 1867–3422 mm, výška 904–1301 mm; obrys z textury modelu |
| 74_dvere | Dveře 1 (odvozeno z okna) | 2× | 1555 × 971 | obrys okna + spodní hrana 330 mm (práh); hrany dveří odvozené, švy v textuře nejsou |

## Открытые вопросы
- [ ] Швы дверей/капота/багажника – из текстуры не видны (после разбиения в Blender).
- [ ] Интерьер и задняя часть – не измерены (только прототип по таблице).
- [ ] Сверить лист «светлá» с видом в игре.

## История
| дата | что изменено |
|---|---|
| 2026-12-13 | Полный автозамер: размеры, углы, выпуклости, окна/фонари из текстуры, листы деталей |
