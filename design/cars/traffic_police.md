# ТЗ: Policie (provoz) (`traffic_police`)

> Живой документ. Любое новое число или изменение — дописывать сюда и добавлять строку в «История». Листы деталей: `design/blueprints/traffic_police_parts/`, общий лист `design/blueprints/traffic_police.png`, замер: `tools/blueprint.html?id=traffic_police&an=1` (глубина) и `&col=side|front|rear` (текстура), листы: `tools/parts.html`.

**Прототип:** policejní sedan (orientačně). Размеры прототипа **orientační** (ověřit).

## A. Automaticky změřeno z modelu `public/models/cars/ai/traffic_police.glb` (hloubkové mapy + textura, ±10–20 mm)

Souřadnice: **z = vzdálenost od předního konce (mm), výška od země, x od osy auta** (u bokorysu v listech je předek vpravo).

| veličina | model | prototyp (policejní sedan (orientačně)) |
|---|---|---|
| délka | 4800 | 4800 |
| šířka se zrcátky | 2048 | 1830 (bez zrcátek) |
| šířka karoserie bez zrcátek (max, y<850) | 1806 | 1830 |
| výška | 1593 | 1480 |
| rozvor | 2750 (prototyp); model: osy kol viz níže | 2750 |
| kolej | – | – |
| pneu / disky | viz kolo | 215/60 R16 / 6.5J ×16 |

**Kolo (model):** poloměr pneu 350 mm, šířka 271 mm, poloměr disku None mm; osy (z od předku, výška): [[911, 350], [910, 351], [3714, 352], [3714, 350]]

### Úhly a rozdělení horní linie (osa auta)

| díl | z od–do | výška od–do | délka po ploše | úhel | šířka (začátek → konec, max) | vzepětí ±300 / ±500 |
|---|---|---|---|---|---|---|
| Kapota | 150–1300 | 842→1055 | 1137 | 11.0° | 993 → 1588 (max 1627) | 6.1 / 13.5 |
| Čelní sklo (plocha po ose) | 1300–2000 | 1086→1406 | 681 | 28.1° | 1497 → 1325 (max 1497) | 15.6 / 41.4 |
| Střecha | 2000–3400 | 1424→1492 | 1490 | 2.8° | 1298 → 882 (max 1298) | 6.2 / 30.4 |
| Zadní sklo (plocha po ose) | 3400–4250 | 1448→1157 | 853 | -20.0° | 1256 → 1438 (max 1438) | 17.0 / 44.8 |
| Zadní horní plocha (víko / zadní část) | 4250–4650 | 1134→1113 | 301 | -4.0° | 1422 → 1292 (max 1456) | 3.6 / 15.0 |

Vrchol střechy: z=2500, výška 1590. Čelní sklo začíná z=1300, končí z=2000; zadní sklo z=3400–4250.

### Boční okna (z textury, obrys v listech `7x_okno_boc`)

| okno | z od–do | výška od–do | šířka × výška |
|---|---|---|---|
| 1 | 1793–3762 | 1001–1430 | 1969 × 429 |

### Čelní / zadní sklo, světla, zrcátka (pohled zepředu/zezadu; x od osy)

| prvek | x od–do | výška od–do | šířka × výška |
|---|---|---|---|
| čelní sklo | -718…710 | 1025–1415 | 1428 × 390 |
| zadní sklo | -672…674 | 1118–1443 | 1346 × 325 |
| zadní světlo (jedno) | -261…264 | 776–902 | 525 × 126 |
| zrcátko (jedno) | 781…1021 | 1041–1154 | 240 × 113 |

### Nárazníky

- přední: výška do 375 mm, šířka 1800 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 26, '500': 89, '700': 222}
- zadní: výška do 375 mm, šířka 1800 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 11, '500': 33, '700': 111}

### Šířka karoserie podél délky (polovina, bez zrcátek, mm)
z200:656, z400:846, z600:896, z800:902, z1000:903, z1200:902, z1400:889, z1600:894, z1800:900, z2000:900, z2200:901, z2400:902, z2600:903, z2800:902, z3000:900, z3200:899, z3400:897, z3600:901, z3800:902, z4000:903, z4200:868, z4400:834, z4600:774

### Náklon bočnice (polovina šířky v rovině vrcholu střechy: výška → polovina šířky)
300:870, 400:896, 500:879, 600:895, 700:903, 800:904, 900:881, 1000:834, 1100:772, 1200:736, 1300:668, 1400:620, 1500:511

### Konvexnost čel (z od nejvyššího bodu středu, mm)
{'front': {450: {0: 0, 300: 27, 500: 2418, 700: 257}, 550: {0: 0, 300: 23, 500: 88, 700: 234}}, 'rear': {450: {0: 0, 300: 7, 500: 28, 700: 89}, 550: {0: 0, 300: 15, 500: 39, 700: 119}}}

## B. Listy dílů (`design/blueprints/traffic_police_parts/`)

| list | díl | ks | rozměr (š × v, mm) | poznámka |
|---|---|---|---|---|
| 04_kapota | Kapota | 1× | 1137 × 1626 | rozvinutý půdorys po ploše: délka 1137 mm, šířka 993→1588 mm (max 1627), sklon 11.0°, vzepětí 6.1/13.5 mm (±300/±500);  |
| 05_celni_sklo_plocha | Čelní sklo (plocha po ose) | 1× | 681 × 1498 | rozvinutý půdorys po ploše: délka 681 mm, šířka 1497→1325 mm (max 1497), sklon 28.1°, vzepětí 15.6/41.4 mm (±300/±500);  |
| 06_strecha | Střecha | 1× | 1490 × 1298 | rozvinutý půdorys po ploše: délka 1490 mm, šířka 1298→882 mm (max 1298), sklon 2.8°, vzepětí 6.2/30.4 mm (±300/±500);  |
| 07_zadni_sklo_plocha | Zadní sklo (plocha po ose) | 1× | 853 × 1438 | rozvinutý půdorys po ploše: délka 853 mm, šířka 1256→1438 mm (max 1438), sklon -20.0°, vzepětí 17.0/44.8 mm (±300/±500);  |
| 08_zadni_plocha | Zadní horní plocha (víko / zadní část) | 1× | 301 × 1456 | rozvinutý půdorys po ploše: délka 301 mm, šířka 1422→1292 mm (max 1456), sklon -4.0°, vzepětí 3.6/15.0 mm (±300/±500);  |
| 30_celni_sklo | Čelní sklo (pohled zepředu) | 1× | 1428 × 390 | průmět: šířka 1428 mm (dole/nahoře viz obrys), výška 1025–1415 mm |
| 31_zadni_sklo | Zadní sklo (pohled zezadu) | 1× | 1346 × 325 | průmět: šířka 1346 mm (dole/nahoře viz obrys), výška 1118–1443 mm |
| 42_svetlo_zadni | Zadní světlo (pár L+P, souměrně) | 2× | 528 × 126 | jedno: 525 × 126 mm, x -261…264 od osy, výška 776–902 mm (z textury) |
| 43_zrcatko | Zrcátko (pár L+P, souměrně) | 2× | 2042 × 113 | jedno: 240 × 113 mm, x 781…1021 od osy, výška 1041–1154 mm (z textury) |
| 50_kolo | Kolo (pneu + disk) | 4× | 700 × 700 | pneu r 350 mm, šířka 271 mm, disk r 252 mm, náboj r 70 mm; osy od předku: z 911/v 350, z 910/v 351, z 3714/v 352, z 3714/v 350 |
| 60_naraznik_predni | Přední nárazník | 1× | 1800 × 225 | výška 150–375 mm, vypouklost v půdorysu (výška 500): ±300 mm: 26, ±500 mm: 89, ±700 mm: 222 |
| 61_naraznik_zadni | Zadní nárazník | 1× | 1800 × 225 | výška 150–375 mm, vypouklost v půdorysu (výška 500): ±300 mm: 11, ±500 mm: 33, ±700 mm: 111 |
| 71_okno_boc | Boční okno 1 (z textury) | 2× | 1969 × 429 | poloha od předku: z 1793–3762 mm, výška 1001–1430 mm; obrys z textury modelu |
| 74_dvere | Dveře 1 (odvozeno z okna) | 2× | 1969 × 1100 | obrys okna + spodní hrana 330 mm (práh); hrany dveří odvozené, švy v textuře nejsou |
## G. План детализации решёток и мелких деталей (заранее, как у Golfík)

Golfík: решётки/габариты вносит другая сессия (не дублировать). Для этой машины заранее подготовлен список; **числа вписать в таблицу ниже по мере замера** (по тому же методу: `tools/blueprint.html?id=traffic_police&solo=front|rear|side` + `&col=` для текстуры, `tools/parts.html` для листа).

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
