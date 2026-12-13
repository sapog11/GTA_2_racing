# ТЗ: Imprezka WRX (`imprezka`)

> Живой документ. Любое новое число или изменение — дописывать сюда и добавлять строку в «История». Листы деталей: `design/blueprints/imprezka_parts/`, замер: `tools/blueprint.html?id=imprezka&an=1` (глубина) и `&col=side|front|rear` (текстура), генерация листов: `tools/parts.html`.

**Прототип:** Subaru Impreza WRX (GC8). Размеры в таблице «прототип» – orientační (ověřit).

## A. Automaticky změřeno z modelu `public/models/cars/ai/imprezka.glb` (hloubkové mapy + textura, ±10–20 mm)

Souřadnice: **z = vzdálenost od předního konce (mm), výška od země, x od osy auta** (u bokorysu v listech je předek vpravo).

| veličina | model | prototyp (Subaru Impreza WRX (GC8)) |
|---|---|---|
| délka | 4340 | 4340 |
| šířka se zrcátky | 1945 | 1690 (bez zrcátek) |
| šířka karoserie bez zrcátek (max, y<850) | 1776 | 1690 |
| výška | 1437 | 1405 |
| rozvor | 2520 (prototyp); model: osy kol viz níže | 2520 |
| kolej | – | 1460 / 1455 |
| pneu / disky | viz kolo | 205/55 R16 / 6.5–7J ×16/17, 5×100 |

**Kolo (model):** poloměr pneu 370 mm, šířka 407 mm, poloměr disku None mm; osy (z od předku, výška): [[912, 370], [907, 371], [3395, 365], [3397, 364]]

### Úhly a rozdělení horní linie (osa auta)

| díl | z od–do | výška od–do | délka po ploše | úhel | šířka (začátek → konec, max) | vzepětí ±300 / ±500 |
|---|---|---|---|---|---|---|
| Kapota | 300–1250 | 813→1011 | 1008 | 12.4° | 1237 → 299 (max 1572) | 47.4 / 63.1 |
| Čelní sklo (plocha po ose) | 1250–2000 | 982→1377 | 805 | 29.4° | 1523 → 1188 (max 1523) | 18.0 / 55.3 |
| Střecha | 2000–3200 | 1388→1396 | 1156 | 0.4° | 1152 → 1134 (max 1156) | 6.9 / 28.0 |
| Zadní sklo (plocha po ose) | 3200–3850 | 1375→1107 | 614 | -25.9° | 1162 → 1334 (max 1334) | 16.2 / 51.9 |
| Zadní horní plocha (víko / zadní část) | 3850–4200 | 1076→1306 | 528 | 33.3° | 1441 → 1278 (max 1441) | -99.1 / -208.0 |

Vrchol střechy: z=2650, výška 1437. Čelní sklo začíná z=1250, končí z=2000; zadní sklo z=3200–3850.

### Boční okna (z textury, obrys v listech `7x_okno_boc`)

| okno | z od–do | výška od–do | šířka × výška |
|---|---|---|---|
| 1 | 1256–3380 | 905–1404 | 2124 × 499 |

### Čelní / zadní sklo, světla, zrcátka (pohled zepředu/zezadu; x od osy)

| prvek | x od–do | výška od–do | šířka × výška |
|---|---|---|---|
| čelní sklo | -882…731 | 908–1415 | 1613 × 507 |
| zadní sklo | -597…596 | 1095–1260 | 1193 × 165 |
| přední světlo (jedno) | -794…-617 | 589–773 | 177 × 184 |
| spodní otvor / mlhovka (jedno) | -701…-622 | 323–411 | 79 × 88 |
| zadní světlo (jedno) | -818…-553 | 682–937 | 265 × 255 |

### Nárazníky

- přední: výška do 575 mm, šířka 1750 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 22, '500': 69, '700': 165}
- zadní: výška do 625 mm, šířka 1750 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 27, '500': 16, '700': 27}

### Šířka karoserie podél délky (polovina, bez zrcátek, mm)
z200:762, z400:862, z600:886, z800:888, z1000:886, z1200:884, z1400:860, z1600:851, z1800:850, z2000:851, z2200:859, z2400:852, z2600:854, z2800:859, z3000:874, z3200:883, z3400:884, z3600:884, z3800:884, z4000:858, z4200:803

### Náklon bočnice (polovina šířky v rovině vrcholu střechy: výška → polovina šířky)
200:828, 300:821, 400:835, 500:849, 600:845, 700:847, 800:839, 900:804, 1000:728, 1100:693, 1200:646, 1300:587, 1400:522

### Konvexnost čel (z od nejvyššího bodu středu, mm)
{'front': {450: {0: 0, 300: 25, 500: 58, 700: 153}, 550: {0: 0, 300: 12, 500: 82, 700: 160}}, 'rear': {450: {0: 0, 300: 15, 500: 6, 700: 37}, 550: {0: 0, 300: 25, 500: 14, 700: 30}}}

## B. Listy dílů (`design/blueprints/imprezka_parts/`)

| list | díl | ks | rozměr (š × v, mm) | poznámka |
|---|---|---|---|---|
| 04_kapota | Kapota | 1× | 1008 × 1572 | rozvinutý půdorys po ploše: délka 1008 mm, šířka 1237→299 mm (max 1572), sklon 12.4°, vzepětí 47.4/63.1 mm (±300/±500);  |
| 05_celni_sklo_plocha | Čelní sklo (plocha po ose) | 1× | 805 × 1524 | rozvinutý půdorys po ploše: délka 805 mm, šířka 1523→1188 mm (max 1523), sklon 29.4°, vzepětí 18.0/55.3 mm (±300/±500);  |
| 06_strecha | Střecha | 1× | 1156 × 1156 | rozvinutý půdorys po ploše: délka 1156 mm, šířka 1152→1134 mm (max 1156), sklon 0.4°, vzepětí 6.9/28.0 mm (±300/±500);  |
| 07_zadni_sklo_plocha | Zadní sklo (plocha po ose) | 1× | 614 × 1334 | rozvinutý půdorys po ploše: délka 614 mm, šířka 1162→1334 mm (max 1334), sklon -25.9°, vzepětí 16.2/51.9 mm (±300/±500);  |
| 08_zadni_plocha | Zadní horní plocha (víko / zadní část) | 1× | 528 × 1440 | rozvinutý půdorys po ploše: délka 528 mm, šířka 1441→1278 mm (max 1441), sklon 33.3°, vzepětí -99.1/-208.0 mm (±300/±500);  |
| 30_celni_sklo | Čelní sklo (pohled zepředu) | 1× | 1613 × 507 | průmět: šířka 1613 mm (dole/nahoře viz obrys), výška 908–1415 mm |
| 31_zadni_sklo | Zadní sklo (pohled zezadu) | 1× | 1193 × 165 | průmět: šířka 1193 mm (dole/nahoře viz obrys), výška 1095–1260 mm |
| 40_svetlo_predni | Přední světlo (pár L+P, souměrně) | 2× | 1588 × 184 | jedno: 177 × 184 mm, x -794…-617 od osy, výška 589–773 mm (z textury) |
| 41_mlhovka | Přední spodní otvor / mlhovka (pár L+P, souměrně) | 2× | 1402 × 88 | jedno: 79 × 88 mm, x -701…-622 od osy, výška 323–411 mm (z textury) |
| 42_svetlo_zadni | Zadní světlo (pár L+P, souměrně) | 2× | 1636 × 255 | jedno: 265 × 255 mm, x -818…-553 od osy, výška 682–937 mm (z textury) |
| 50_kolo | Kolo (pneu + disk) | 4× | 740 × 740 | pneu r 370 mm, šířka 407 mm, disk r 266 mm, náboj r 74 mm; osy od předku: z 912/v 370, z 907/v 371, z 3395/v 365, z 3397/v 364 |
| 60_naraznik_predni | Přední nárazník | 1× | 1750 × 425 | výška 150–575 mm, vypouklost v půdorysu (výška 500): ±300 mm: 22, ±500 mm: 69, ±700 mm: 165 |
| 61_naraznik_zadni | Zadní nárazník | 1× | 1750 × 475 | výška 150–625 mm, vypouklost v půdorysu (výška 500): ±300 mm: 27, ±500 mm: 16, ±700 mm: 27 |
| 71_okno_boc | Boční okno 1 (z textury) | 2× | 2124 × 499 | poloha od předku: z 1256–3380 mm, výška 905–1404 mm; obrys z textury modelu |
| 74_dvere | Dveře 1 (odvozeno z okna) | 2× | 2124 × 1074 | obrys okna + spodní hrana 330 mm (práh); hrany dveří odvozené, švy v textuře nejsou |

## Открытые вопросы
- [ ] Швы дверей/капота/багажника – из текстуры не видны (после разбиения в Blender).
- [ ] Интерьер и задняя часть – не измерены (только прототип по таблице).
- [ ] Сверить лист «светлá» с видом в игре.

## История
| дата | что изменено |
|---|---|
| 2026-12-13 | Полный автозамер: размеры, углы, выпуклости, окна/фонари из текстуры, листы деталей |
