# ТЗ: Toyda Supka (`supka`)

> Живой документ. Любое новое число или изменение — дописывать сюда и добавлять строку в «История». Листы деталей: `design/blueprints/supka_parts/`, замер: `tools/blueprint.html?id=supka&an=1` (глубина) и `&col=side|front|rear` (текстура), генерация листов: `tools/parts.html`.

**Прототип:** Toyota Supra A80. Размеры в таблице «прототип» – orientační (ověřit).

## A. Automaticky změřeno z modelu `public/models/cars/ai/supka.glb` (hloubkové mapy + textura, ±10–20 mm)

Souřadnice: **z = vzdálenost od předního konce (mm), výška od země, x od osy auta** (u bokorysu v listech je předek vpravo).

| veličina | model | prototyp (Toyota Supra A80) |
|---|---|---|
| délka | 4520 | 4520 |
| šířka se zrcátky | 2076 | 1810 (bez zrcátek) |
| šířka karoserie bez zrcátek (max, y<850) | 1886 | 1810 |
| výška | 1352 | 1265 |
| rozvor | 2550 (prototyp); model: osy kol viz níže | 2550 |
| kolej | – | 1520 / 1535 |
| pneu / disky | viz kolo | 235/45 ZR17 / 255/40 ZR17 / 8J ×17 / 10J ×17, 5×114.3 |

**Kolo (model):** poloměr pneu 384 mm, šířka 359 mm, poloměr disku None mm; osy (z od předku, výška): [[1002, 384], [1005, 383], [3498, 385], [3495, 385]]

### Úhly a rozdělení horní linie (osa auta)

| díl | z od–do | výška od–do | délka po ploše | úhel | šířka (začátek → konec, max) | vzepětí ±300 / ±500 |
|---|---|---|---|---|---|---|
| Kapota | 150–1550 | 680→968 | 1405 | 12.0° | 1192 → 1570 (max 1707) | 10.8 / 28.7 |
| Čelní sklo (plocha po ose) | 1550–2250 | 996→1302 | 674 | 27.1° | 1271 → 1205 (max 1271) | 19.9 / 55.7 |
| Střecha | 2250–3350 | 1315→1260 | 1061 | -3.0° | 1152 → 1108 (max 1188) | 9.9 / 38.0 |
| Zadní sklo (plocha po ose) | 3350–3950 | 1248→1065 | 627 | -17.0° | 1171 → 1181 (max 1216) | 17.7 / 53.8 |
| Zadní horní plocha (víko / zadní část) | 3950–4350 | 1055→1293 | 549 | 34.3° | 1321 → 1165 (max 1321) | 6.8 / -220.1 |

Vrchol střechy: z=2650, výška 1352. Čelní sklo začíná z=1550, končí z=2250; zadní sklo z=3350–3950.

### Boční okna (z textury, obrys v listech `7x_okno_boc`)

| okno | z od–do | výška od–do | šířka × výška |
|---|---|---|---|
| 1 | 1948–3327 | 917–1275 | 1379 × 358 |

### Čelní / zadní sklo, světla, zrcátka (pohled zepředu/zezadu; x od osy)

| prvek | x od–do | výška od–do | šířka × výška |
|---|---|---|---|
| čelní sklo | -764…763 | 918–1296 | 1527 × 378 |
| zadní sklo | -538…539 | 1046–1243 | 1077 × 197 |
| spodní otvor / mlhovka (jedno) | -681…-494 | 214–261 | 187 × 47 |
| zadní světlo (jedno) | -275…279 | 516–704 | 554 × 188 |

### Nárazníky

- přední: výška do 625 mm, šířka 1850 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 26, '500': 54, '700': 180}
- zadní: výška do 620 mm, šířka 1825 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 4, '500': 16, '700': 108}

### Šířka karoserie podél délky (polovina, bez zrcátek, mm)
z200:737, z400:853, z600:915, z800:935, z1000:939, z1200:939, z1400:928, z1600:919, z1800:918, z2000:918, z2200:918, z2400:918, z2600:918, z2800:929, z3000:927, z3200:938, z3400:943, z3600:941, z3800:928, z4000:884, z4200:827, z4400:710

### Náklon bočnice (polovina šířky v rovině vrcholu střechy: výška → polovina šířky)
200:844, 300:894, 400:875, 500:915, 600:918, 700:918, 800:923, 900:821, 1000:748, 1100:694, 1200:630, 1300:554

### Konvexnost čel (z od nejvyššího bodu středu, mm)
{'front': {450: {0: 0, 300: 138, 500: 349, 700: 299}, 550: {0: 0, 300: 33, 500: 66, 700: 169}}, 'rear': {450: {0: 0, 300: 5, 500: 25, 700: 122}, 550: {0: 0, 300: 31, 500: 9, 700: 79}}}

## B. Listy dílů (`design/blueprints/supka_parts/`)

| list | díl | ks | rozměr (š × v, mm) | poznámka |
|---|---|---|---|---|
| 04_kapota | Kapota | 1× | 1405 × 1708 | rozvinutý půdorys po ploše: délka 1405 mm, šířka 1192→1570 mm (max 1707), sklon 12.0°, vzepětí 10.8/28.7 mm (±300/±500);  |
| 05_celni_sklo_plocha | Čelní sklo (plocha po ose) | 1× | 674 × 1272 | rozvinutý půdorys po ploše: délka 674 mm, šířka 1271→1205 mm (max 1271), sklon 27.1°, vzepětí 19.9/55.7 mm (±300/±500);  |
| 06_strecha | Střecha | 1× | 1061 × 1188 | rozvinutý půdorys po ploše: délka 1061 mm, šířka 1152→1108 mm (max 1188), sklon -3.0°, vzepětí 9.9/38.0 mm (±300/±500);  |
| 07_zadni_sklo_plocha | Zadní sklo (plocha po ose) | 1× | 627 × 1216 | rozvinutý půdorys po ploše: délka 627 mm, šířka 1171→1181 mm (max 1216), sklon -17.0°, vzepětí 17.7/53.8 mm (±300/±500);  |
| 08_zadni_plocha | Zadní horní plocha (víko / zadní část) | 1× | 549 × 1322 | rozvinutý půdorys po ploše: délka 549 mm, šířka 1321→1165 mm (max 1321), sklon 34.3°, vzepětí 6.8/-220.1 mm (±300/±500);  |
| 30_celni_sklo | Čelní sklo (pohled zepředu) | 1× | 1527 × 378 | průmět: šířka 1527 mm (dole/nahoře viz obrys), výška 918–1296 mm |
| 31_zadni_sklo | Zadní sklo (pohled zezadu) | 1× | 1077 × 197 | průmět: šířka 1077 mm (dole/nahoře viz obrys), výška 1046–1243 mm |
| 41_mlhovka | Přední spodní otvor / mlhovka (pár L+P, souměrně) | 2× | 1362 × 47 | jedno: 187 × 47 mm, x -681…-494 od osy, výška 214–261 mm (z textury) |
| 42_svetlo_zadni | Zadní světlo (pár L+P, souměrně) | 2× | 558 × 188 | jedno: 554 × 188 mm, x -275…279 od osy, výška 516–704 mm (z textury) |
| 50_kolo | Kolo (pneu + disk) | 4× | 768 × 768 | pneu r 384 mm, šířka 359 mm, disk r 277 mm, náboj r 77 mm; osy od předku: z 1002/v 384, z 1005/v 383, z 3498/v 385, z 3495/v 385 |
| 60_naraznik_predni | Přední nárazník | 1× | 1850 × 475 | výška 150–625 mm, vypouklost v půdorysu (výška 500): ±300 mm: 26, ±500 mm: 54, ±700 mm: 180 |
| 61_naraznik_zadni | Zadní nárazník | 1× | 1825 × 450 | výška 150–620 mm, vypouklost v půdorysu (výška 500): ±300 mm: 4, ±500 mm: 16, ±700 mm: 108 |
| 71_okno_boc | Boční okno 1 (z textury) | 2× | 1379 × 358 | poloha od předku: z 1948–3327 mm, výška 917–1275 mm; obrys z textury modelu |
| 74_dvere | Dveře 1 (odvozeno z okna) | 2× | 1379 × 945 | obrys okna + spodní hrana 330 mm (práh); hrany dveří odvozené, švy v textuře nejsou |

## Открытые вопросы
- [ ] Швы дверей/капота/багажника – из текстуры не видны (после разбиения в Blender).
- [ ] Интерьер и задняя часть – не измерены (только прототип по таблице).
- [ ] Сверить лист «светлá» с видом в игре.

## История
| дата | что изменено |
|---|---|
| 2026-12-13 | Полный автозамер: размеры, углы, выпуклости, окна/фонари из текстуры, листы деталей |
