# ТЗ: Mini (provoz) (`traffic_mini`)

> Живой документ. Любое новое число или изменение — дописывать сюда и добавлять строку в «История». Листы деталей: `design/blueprints/traffic_mini_parts/`, общий лист `design/blueprints/traffic_mini.png`, замер: `tools/blueprint.html?id=traffic_mini&an=1` (глубина) и `&col=side|front|rear` (текстура), листы: `tools/parts.html`.

**Прототип:** malý městský vůz (orientačně). Размеры прототипа **orientační** (ověřit).

## A. Automaticky změřeno z modelu `public/models/cars/ai/traffic_mini.glb` (hloubkové mapy + textura, ±10–20 mm)

Souřadnice: **z = vzdálenost od předního konce (mm), výška od země, x od osy auta** (u bokorysu v listech je předek vpravo).

| veličina | model | prototyp (malý městský vůz (orientačně)) |
|---|---|---|
| délka | 3600 | 3600 |
| šířka se zrcátky | 1937 | 1650 (bez zrcátek) |
| šířka karoserie bez zrcátek (max, y<850) | 1670 | 1650 |
| výška | 1543 | 1500 |
| rozvor | 2400 (prototyp); model: osy kol viz níže | 2400 |
| kolej | – | – |
| pneu / disky | viz kolo | 175/65 R14 / 5.5J ×14 |

**Kolo (model):** poloměr pneu 285 mm, šířka 162 mm, poloměr disku None mm; osy (z od předku, výška): [[638, 285], [638, 285], [2941, 275], [2941, 275]]

### Úhly a rozdělení horní linie (osa auta)

| díl | z od–do | výška od–do | délka po ploše | úhel | šířka (začátek → konec, max) | vzepětí ±300 / ±500 |
|---|---|---|---|---|---|---|
| Kapota | 250–1400 | 891→211 | 1925 | -32.9° | 1125 → 1561 (max 1587) | 57.3 / 71.3 |
| Čelní sklo (plocha po ose) | 1400–1600 | 212→1489 | 1400 | 81.1° | 1560 → 1139 (max 1560) | 1242.4 / 1242.4 |
| Střecha | 1600–3200 | 1504→1440 | 1515 | -2.5° | 1153 → 646 (max 1153) | 10.0 / 29.6 |
| Zadní sklo (plocha po ose) | 3200–3350 | 1442→240 | 1255 | -85.2° | 696 → 909 (max 1400) | 1204.4 / 957.1 |
| Zadní horní plocha (víko / zadní část) | 3350–3520 | 255→731 | 1123 | 72.5° | 1356 → 1400 (max 1400) | 24.6 / 101.1 |

Vrchol střechy: z=2100, výška 1543. Čelní sklo začíná z=1400, končí z=1600; zadní sklo z=3200–3350.

### Boční okna (z textury, obrys v listech `7x_okno_boc`)

| okno | z od–do | výška od–do | šířka × výška |
|---|---|---|---|
| 1 | 1102–2208 | 958–1466 | 1106 × 508 |
| 2 | 2288–3022 | 1000–1468 | 734 × 468 |

### Čelní / zadní sklo, světla, zrcátka (pohled zepředu/zezadu; x od osy)

| prvek | x od–do | výška od–do | šířka × výška |
|---|---|---|---|
| čelní sklo | -710…709 | 1013–1508 | 1419 × 495 |
| zadní sklo | -639…641 | 1070–1522 | 1280 × 452 |
| přední světlo (jedno) | -278…277 | 537–543 | 555 × 6 |
| zadní světlo (jedno) | -278…277 | 782–874 | 555 × 92 |
| zrcátko (jedno) | 739…968 | 965–1120 | 229 × 155 |

### Nárazníky

- přední: výška do 650 mm, šířka 1650 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 16, '500': 53, '700': 143}
- zadní: výška do 750 mm, šířka 1650 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 11, '500': 32, '700': 101}

### Šířka karoserie podél délky (polovina, bez zrcátek, mm)
z200:758, z400:821, z600:831, z800:835, z1000:823, z1200:822, z1400:823, z1600:824, z1800:825, z2000:826, z2200:828, z2400:825, z2600:822, z2800:835, z3000:832, z3200:821, z3400:774, z3600:156

### Náklon bočnice (polovina šířky v rovině vrcholu střechy: výška → polovina šířky)
300:800, 400:805, 500:820, 600:821, 700:824, 800:826, 900:804, 1000:747, 1100:706, 1200:666, 1300:624, 1400:584, 1500:525

### Konvexnost čel (z od nejvyššího bodu středu, mm)
{'front': {450: {0: 0, 300: 52, 500: 92, 700: 144}, 550: {0: 0, 300: 14, 500: 45, 700: 134}}, 'rear': {450: {0: 0, 300: 14, 500: 34, 700: 106}, 550: {0: 0, 300: 11, 500: 34, 700: 97}}}

## B. Listy dílů (`design/blueprints/traffic_mini_parts/`)

| list | díl | ks | rozměr (š × v, mm) | poznámka |
|---|---|---|---|---|
| 04_kapota | Kapota | 1× | 1925 × 1586 | rozvinutý půdorys po ploše: délka 1925 mm, šířka 1125→1561 mm (max 1587), sklon -32.9°, vzepětí 57.3/71.3 mm (±300/±500);  |
| 05_celni_sklo_plocha | Čelní sklo (plocha po ose) | 1× | 1400 × 1560 | rozvinutý půdorys po ploše: délka 1400 mm, šířka 1560→1139 mm (max 1560), sklon 81.1°, vzepětí 1242.4/1242.4 mm (±300/±500);  |
| 06_strecha | Střecha | 1× | 1515 × 1152 | rozvinutý půdorys po ploše: délka 1515 mm, šířka 1153→646 mm (max 1153), sklon -2.5°, vzepětí 10.0/29.6 mm (±300/±500);  |
| 07_zadni_sklo_plocha | Zadní sklo (plocha po ose) | 1× | 1255 × 1400 | rozvinutý půdorys po ploše: délka 1255 mm, šířka 696→909 mm (max 1400), sklon -85.2°, vzepětí 1204.4/957.1 mm (±300/±500);  |
| 08_zadni_plocha | Zadní horní plocha (víko / zadní část) | 1× | 1123 × 1400 | rozvinutý půdorys po ploše: délka 1123 mm, šířka 1356→1400 mm (max 1400), sklon 72.5°, vzepětí 24.6/101.1 mm (±300/±500);  |
| 30_celni_sklo | Čelní sklo (pohled zepředu) | 1× | 1419 × 495 | průmět: šířka 1419 mm (dole/nahoře viz obrys), výška 1013–1508 mm |
| 31_zadni_sklo | Zadní sklo (pohled zezadu) | 1× | 1280 × 452 | průmět: šířka 1280 mm (dole/nahoře viz obrys), výška 1070–1522 mm |
| 40_svetlo_predni | Přední světlo (pár L+P, souměrně) | 2× | 556 × 6 | jedno: 555 × 6 mm, x -278…277 od osy, výška 537–543 mm (z textury) |
| 42_svetlo_zadni | Zadní světlo (pár L+P, souměrně) | 2× | 556 × 92 | jedno: 555 × 92 mm, x -278…277 od osy, výška 782–874 mm (z textury) |
| 43_zrcatko | Zrcátko (pár L+P, souměrně) | 2× | 1936 × 155 | jedno: 229 × 155 mm, x 739…968 od osy, výška 965–1120 mm (z textury) |
| 50_kolo | Kolo (pneu + disk) | 4× | 570 × 570 | pneu r 285 mm, šířka 162 mm, disk r 205 mm, náboj r 57 mm; osy od předku: z 638/v 285, z 638/v 285, z 2941/v 275, z 2941/v 275 |
| 60_naraznik_predni | Přední nárazník | 1× | 1650 × 500 | výška 150–650 mm, vypouklost v půdorysu (výška 500): ±300 mm: 16, ±500 mm: 53, ±700 mm: 143 |
| 61_naraznik_zadni | Zadní nárazník | 1× | 1650 × 600 | výška 150–750 mm, vypouklost v půdorysu (výška 500): ±300 mm: 11, ±500 mm: 32, ±700 mm: 101 |
| 71_okno_boc | Boční okno 1 (z textury) | 2× | 1106 × 508 | poloha od předku: z 1102–2208 mm, výška 958–1466 mm; obrys z textury modelu |
| 72_okno_boc | Boční okno 2 (z textury) | 2× | 734 × 468 | poloha od předku: z 2288–3022 mm, výška 1000–1468 mm; obrys z textury modelu |
| 74_dvere | Dveře 1 (odvozeno z okna) | 2× | 1106 × 1136 | obrys okna + spodní hrana 330 mm (práh); hrany dveří odvozené, švy v textuře nejsou |
| 75_dvere | Dveře 2 (odvozeno z okna) | 2× | 734 × 1138 | obrys okna + spodní hrana 330 mm (práh); hrany dveří odvozené, švy v textuře nejsou |
## G. План детализации решёток и мелких деталей (заранее, как у Golfík)

Golfík: решётки/габариты вносит другая сессия (не дублировать). Для этой машины заранее подготовлен список; **числа вписать в таблицу ниже по мере замера** (по тому же методу: `tools/blueprint.html?id=traffic_mini&solo=front|rear|side` + `&col=` для текстуры, `tools/parts.html` для листа).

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
