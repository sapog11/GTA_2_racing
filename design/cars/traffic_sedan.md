# ТЗ: Sedan (provoz) (`traffic_sedan`)

> Живой документ. Любое новое число или изменение — дописывать сюда и добавлять строку в «История». Листы деталей: `design/blueprints/traffic_sedan_parts/`, общий лист `design/blueprints/traffic_sedan.png`, замер: `tools/blueprint.html?id=traffic_sedan&an=1` (глубина) и `&col=side|front|rear` (текстура), листы: `tools/parts.html`.

**Прототип:** sedan (orientačně). Размеры прототипа **orientační** (ověřit).

## A. Automaticky změřeno z modelu `public/models/cars/ai/traffic_sedan.glb` (hloubkové mapy + textura, ±10–20 mm)

Souřadnice: **z = vzdálenost od předního konce (mm), výška od země, x od osy auta** (u bokorysu v listech je předek vpravo).

| veličina | model | prototyp (sedan (orientačně)) |
|---|---|---|
| délka | 4600 | 4600 |
| šířka se zrcátky | 1996 | 1780 (bez zrcátek) |
| šířka karoserie bez zrcátek (max, y<850) | 1802 | 1780 |
| výška | 1482 | 1450 |
| rozvor | 2700 (prototyp); model: osy kol viz níže | 2700 |
| kolej | – | – |
| pneu / disky | viz kolo | 205/55 R16 / 6.5J ×16 |

**Kolo (model):** poloměr pneu 335 mm, šířka 261 mm, poloměr disku None mm; osy (z od předku, výška): [[935, 335], [933, 335], [3480, 351], [3481, 352]]

### Úhly a rozdělení horní linie (osa auta)

| díl | z od–do | výška od–do | délka po ploše | úhel | šířka (začátek → konec, max) | vzepětí ±300 / ±500 |
|---|---|---|---|---|---|---|
| Kapota | 250–1250 | 862→1021 | 969 | 9.5° | 1167 → 1571 (max 1601) | 11.1 / 22.6 |
| Čelní sklo (plocha po ose) | 1250–2000 | 1052→1421 | 792 | 27.8° | 1513 → 1228 (max 1513) | 21.8 / 56.1 |
| Střecha | 2000–3350 | 1433→1434 | 1256 | 0.1° | 1181 → 1178 (max 1213) | 8.2 / 23.0 |
| Zadní sklo (plocha po ose) | 3350–4050 | 1424→1096 | 774 | -25.1° | 1212 → 1445 (max 1445) | 17.8 / 49.1 |
| Zadní horní plocha (víko / zadní část) | 4050–4450 | 1095→1071 | 351 | -3.9° | 1431 → 1121 (max 1431) | 6.9 / 14.8 |

Vrchol střechy: z=2800, výška 1482. Čelní sklo začíná z=1250, končí z=2000; zadní sklo z=3350–4050.

### Boční okna (z textury, obrys v listech `7x_okno_boc`)

| okno | z od–do | výška od–do | šířka × výška |
|---|---|---|---|
| 1 | 1672–3537 | 967–1416 | 1865 × 449 |

### Čelní / zadní sklo, světla, zrcátka (pohled zepředu/zezadu; x od osy)

| prvek | x od–do | výška od–do | šířka × výška |
|---|---|---|---|
| čelní sklo | -743…728 | 982–1451 | 1471 × 469 |
| zadní sklo | -679…664 | 1074–1454 | 1343 × 380 |
| přední světlo (jedno) | 419…812 | 647–792 | 393 × 145 |
| spodní otvor / mlhovka (jedno) | -745…-407 | 324–450 | 338 × 126 |
| zadní světlo (jedno) | 533…783 | 771–996 | 250 × 225 |

### Nárazníky

- přední: výška do 675 mm, šířka 1750 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 9, '500': 61, '700': 148}
- zadní: výška do 620 mm, šířka 1750 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 12, '500': 31, '700': 121}

### Šířka karoserie podél délky (polovina, bez zrcátek, mm)
z200:754, z400:832, z600:883, z800:896, z1000:899, z1200:893, z1400:873, z1600:894, z1800:894, z2000:894, z2200:896, z2400:897, z2600:897, z2800:897, z3000:895, z3200:890, z3400:899, z3600:901, z3800:885, z4000:843, z4200:815, z4400:767

### Náklon bočnice (polovina šířky v rovině vrcholu střechy: výška → polovina šířky)
200:208, 300:849, 400:858, 500:874, 600:897, 700:875, 800:876, 900:862, 1000:798, 1100:737, 1200:695, 1300:640, 1400:591

### Konvexnost čel (z od nejvyššího bodu středu, mm)
{'front': {450: {0: 0, 300: 17, 500: 70, 700: 159}, 550: {0: 0, 300: 3, 500: 52, 700: 141}}, 'rear': {450: {0: 0, 300: 11, 500: 35, 700: 130}, 550: {0: 0, 300: 10, 500: 31, 700: 112}}}

## B. Listy dílů (`design/blueprints/traffic_sedan_parts/`)

| list | díl | ks | rozměr (š × v, mm) | poznámka |
|---|---|---|---|---|
| 04_kapota | Kapota | 1× | 969 × 1600 | rozvinutý půdorys po ploše: délka 969 mm, šířka 1167→1571 mm (max 1601), sklon 9.5°, vzepětí 11.1/22.6 mm (±300/±500);  |
| 05_celni_sklo_plocha | Čelní sklo (plocha po ose) | 1× | 792 × 1514 | rozvinutý půdorys po ploše: délka 792 mm, šířka 1513→1228 mm (max 1513), sklon 27.8°, vzepětí 21.8/56.1 mm (±300/±500);  |
| 06_strecha | Střecha | 1× | 1256 × 1212 | rozvinutý půdorys po ploše: délka 1256 mm, šířka 1181→1178 mm (max 1213), sklon 0.1°, vzepětí 8.2/23.0 mm (±300/±500);  |
| 07_zadni_sklo_plocha | Zadní sklo (plocha po ose) | 1× | 774 × 1446 | rozvinutý půdorys po ploše: délka 774 mm, šířka 1212→1445 mm (max 1445), sklon -25.1°, vzepětí 17.8/49.1 mm (±300/±500);  |
| 08_zadni_plocha | Zadní horní plocha (víko / zadní část) | 1× | 351 × 1432 | rozvinutý půdorys po ploše: délka 351 mm, šířka 1431→1121 mm (max 1431), sklon -3.9°, vzepětí 6.9/14.8 mm (±300/±500);  |
| 30_celni_sklo | Čelní sklo (pohled zepředu) | 1× | 1471 × 469 | průmět: šířka 1471 mm (dole/nahoře viz obrys), výška 982–1451 mm |
| 31_zadni_sklo | Zadní sklo (pohled zezadu) | 1× | 1343 × 380 | průmět: šířka 1343 mm (dole/nahoře viz obrys), výška 1074–1454 mm |
| 40_svetlo_predni | Přední světlo (pár L+P, souměrně) | 2× | 1624 × 145 | jedno: 393 × 145 mm, x 419…812 od osy, výška 647–792 mm (z textury) |
| 41_mlhovka | Přední spodní otvor / mlhovka (pár L+P, souměrně) | 2× | 1490 × 126 | jedno: 338 × 126 mm, x -745…-407 od osy, výška 324–450 mm (z textury) |
| 42_svetlo_zadni | Zadní světlo (pár L+P, souměrně) | 2× | 1566 × 225 | jedno: 250 × 225 mm, x 533…783 od osy, výška 771–996 mm (z textury) |
| 50_kolo | Kolo (pneu + disk) | 4× | 670 × 670 | pneu r 335 mm, šířka 261 mm, disk r 241 mm, náboj r 67 mm; osy od předku: z 935/v 335, z 933/v 335, z 3480/v 351, z 3481/v 352 |
| 60_naraznik_predni | Přední nárazník | 1× | 1750 × 500 | výška 150–675 mm, vypouklost v půdorysu (výška 500): ±300 mm: 9, ±500 mm: 61, ±700 mm: 148 |
| 61_naraznik_zadni | Zadní nárazník | 1× | 1750 × 425 | výška 150–620 mm, vypouklost v půdorysu (výška 500): ±300 mm: 12, ±500 mm: 31, ±700 mm: 121 |
| 71_okno_boc | Boční okno 1 (z textury) | 2× | 1865 × 449 | poloha od předku: z 1672–3537 mm, výška 967–1416 mm; obrys z textury modelu |
| 74_dvere | Dveře 1 (odvozeno z okna) | 2× | 1865 × 1086 | obrys okna + spodní hrana 330 mm (práh); hrany dveří odvozené, švy v textuře nejsou |
## G. План детализации решёток и мелких деталей (заранее, как у Golfík)

Golfík: решётки/габариты вносит другая сессия (не дублировать). Для этой машины заранее подготовлен список; **числа вписать в таблицу ниже по мере замера** (по тому же методу: `tools/blueprint.html?id=traffic_sedan&solo=front|rear|side` + `&col=` для текстуры, `tools/parts.html` для листа).

| деталь | что замерить | значение |
|---|---|---|
| верхняя решётка (радиатор) | ширина × высота, высота от земли, число/шаг ламелей, наклон, заглубление от носа бампера | ☐ |
| нижняя решётка / воздухозаборник бампера | ширина × высота, форма (трапеция: верх/низ), перегородки, шаг сот | ☐ |
| расстояние между решётками | зазор по вертикали, по оси x | ☐ |
| фары (пара) | ширина × высота, база между фарами, наклон верхней/нижней кромки, выпуклость по z | ☐ |
| противотуманки / вставки | размер, отступ от края бампера | ☐ |
| зеркало | размер, высота, вылет от борта | ☐ |
| ручки дверей, стыки капота/багажника/дверей | положение z/высота, длина, зазор (мм) | ☐ |
| выхлоп | число, диаметр, положение x/высота | ☐ |
| номерной знак (посадочное место) | 520×110 мм (ЧР), высота от земли, наклон | ☐ |
| задние фонари (форма в 3 видах) | ширина × высота, выпуклость, граница стёкол | ☐ |
| симметрия | ось x=0; левые/правые детали задавать одной половиной + зеркало (`mir()`/`full()` в parts.html) | ☐ |

## Открытые вопросы
- [ ] Швы дверей/капота/багажника – из текстуры не видны (после разбиения в Blender).
- [ ] Интерьер: в игре машина использует салон платформы Koncept Z (см. `design/cars/koncept_z_platform.md`), у модели .glb собственного салона нет.
- [ ] Решётки/фары/зеркала – заполнить раздел G.
- [ ] Автосегментация проверена не вручную: сверить листы окон/фонарей с видом в игре.

## История
| дата | что изменено |
|---|---|
| 2026-12-13 | Полный автозамер: размеры, углы, выпуклости, окна/фонари из текстуры, листы деталей; раздел F (модернизации); раздел G (план) |
