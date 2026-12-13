# ТЗ: Kombi (provoz) (`traffic_kombi`)

> Живой документ. Любое новое число или изменение — дописывать сюда и добавлять строку в «История». Листы деталей: `design/blueprints/traffic_kombi_parts/`, общий лист `design/blueprints/traffic_kombi.png`, замер: `tools/blueprint.html?id=traffic_kombi&an=1` (глубина) и `&col=side|front|rear` (текстура), листы: `tools/parts.html`.

**Прототип:** kombi (orientačně). Размеры прототипа **orientační** (ověřit).

## A. Automaticky změřeno z modelu `public/models/cars/ai/traffic_kombi.glb` (hloubkové mapy + textura, ±10–20 mm)

Souřadnice: **z = vzdálenost od předního konce (mm), výška od země, x od osy auta** (u bokorysu v listech je předek vpravo).

| veličina | model | prototyp (kombi (orientačně)) |
|---|---|---|
| délka | 4650 | 4650 |
| šířka se zrcátky | 2011 | 1750 (bez zrcátek) |
| šířka karoserie bez zrcátek (max, y<850) | 1922 | 1750 |
| výška | 1716 | 1450 |
| rozvor | 2700 (prototyp); model: osy kol viz níže | 2700 |
| kolej | – | – |
| pneu / disky | viz kolo | 195/65 R15 / 6J ×15 |

**Kolo (model):** poloměr pneu 342 mm, šířka 383 mm, poloměr disku 164 mm; osy (z od předku, výška): [[979, 349], [972, 352], [3721, 342], [3728, 347]]

### Úhly a rozdělení horní linie (osa auta)

| díl | z od–do | výška od–do | délka po ploše | úhel | šířka (začátek → konec, max) | vzepětí ±300 / ±500 |
|---|---|---|---|---|---|---|
| Kapota | 300–1950 | 944→584 | 1974 | -12.7° | 1174 → 1816 (max 1902) | 23.3 / 32.8 |
| Čelní sklo (plocha po ose) | 1950–2200 | 582→1493 | 990 | 77.6° | 1806 → 1165 (max 1806) | 13.1 / 447.9 |
| Střecha | 2200–4200 | 1506→1495 | 1953 | -0.3° | 1202 → 1191 (max 1245) | 7.5 / -27.9 |
| Zadní sklo (plocha po ose) | 4200–4400 | 1478→1089 | 424 | -75.6° | 1189 → 1657 (max 1657) | -4.2 / 3.9 |

Vrchol střechy: z=3000, výška 1540. Čelní sklo začíná z=1950, končí z=2200; zadní sklo z=4200–4400.

### Boční okna (z textury, obrys v listech `7x_okno_boc`)

| okno | z od–do | výška od–do | šířka × výška |
|---|---|---|---|
| 1 | 2553–2747 | 1080–1478 | 194 × 398 |
| 2 | 3369–3649 | 1104–1480 | 280 × 376 |

### Čelní / zadní sklo, světla, zrcátka (pohled zepředu/zezadu; x od osy)

| prvek | x od–do | výška od–do | šířka × výška |
|---|---|---|---|
| spodní otvor / mlhovka (jedno) | -952…-828 | 181–449 | 124 × 268 |

### Nárazníky

- přední: výška do 475 mm, šířka 1925 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 23, '500': 76, '700': 234}
- zadní: výška do 350 mm, šířka 1925 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 14, '500': 34, '700': 70}

### Šířka karoserie podél délky (polovina, bez zrcátek, mm)
z200:673, z400:837, z600:902, z800:922, z1000:913, z1200:961, z1400:905, z1600:913, z1800:915, z2000:924, z2200:931, z2400:926, z2600:920, z2800:920, z3000:915, z3200:911, z3400:917, z3600:923, z3800:920, z4000:917, z4200:897, z4400:883, z4600:509

### Náklon bočnice (polovina šířky v rovině vrcholu střechy: výška → polovina šířky)
300:862, 400:895, 500:899, 600:905, 700:907, 800:910, 900:900, 1000:858, 1100:715, 1200:710, 1300:666, 1400:624, 1500:572

### Konvexnost čel (z od nejvyššího bodu středu, mm)
{'front': {450: {0: 0, 300: 13, 500: 70, 700: 283}, 550: {0: 0, 300: 30, 500: 78, 700: 219}}, 'rear': {450: {0: 0, 300: 14, 500: 33, 700: 67}, 550: {0: 0, 300: 16, 500: 38, 700: 66}}}

## B. Listy dílů (`design/blueprints/traffic_kombi_parts/`)

| list | díl | ks | rozměr (š × v, mm) | poznámka |
|---|---|---|---|---|
| 04_kapota | Kapota | 1× | 1974 × 1902 | rozvinutý půdorys po ploše: délka 1974 mm, šířka 1174→1816 mm (max 1902), sklon -12.7°, vzepětí 23.3/32.8 mm (±300/±500);  |
| 05_celni_sklo_plocha | Čelní sklo (plocha po ose) | 1× | 990 × 1806 | rozvinutý půdorys po ploše: délka 990 mm, šířka 1806→1165 mm (max 1806), sklon 77.6°, vzepětí 13.1/447.9 mm (±300/±500);  |
| 06_strecha | Střecha | 1× | 1953 × 1244 | rozvinutý půdorys po ploše: délka 1953 mm, šířka 1202→1191 mm (max 1245), sklon -0.3°, vzepětí 7.5/-27.9 mm (±300/±500);  |
| 07_zadni_sklo_plocha | Zadní sklo (plocha po ose) | 1× | 424 × 1658 | rozvinutý půdorys po ploše: délka 424 mm, šířka 1189→1657 mm (max 1657), sklon -75.6°, vzepětí -4.2/3.9 mm (±300/±500);  |
| 41_mlhovka | Přední spodní otvor / mlhovka (pár L+P, souměrně) | 2× | 1904 × 268 | jedno: 124 × 268 mm, x -952…-828 od osy, výška 181–449 mm (z textury) |
| 50_kolo | Kolo (pneu + disk) | 4× | 684 × 684 | pneu r 342 mm, šířka 383 mm, disk r 164 mm, náboj r 68 mm; osy od předku: z 979/v 349, z 972/v 352, z 3721/v 342, z 3728/v 347 |
| 60_naraznik_predni | Přední nárazník | 1× | 1925 × 325 | výška 150–475 mm, vypouklost v půdorysu (výška 500): ±300 mm: 23, ±500 mm: 76, ±700 mm: 234 |
| 61_naraznik_zadni | Zadní nárazník | 1× | 1925 × 200 | výška 150–350 mm, vypouklost v půdorysu (výška 500): ±300 mm: 14, ±500 mm: 34, ±700 mm: 70 |
| 71_okno_boc | Boční okno 1 (z textury) | 2× | 194 × 398 | poloha od předku: z 2553–2747 mm, výška 1080–1478 mm; obrys z textury modelu |
| 72_okno_boc | Boční okno 2 (z textury) | 2× | 280 × 376 | poloha od předku: z 3369–3649 mm, výška 1104–1480 mm; obrys z textury modelu |
| 74_dvere | Dveře 1 (odvozeno z okna) | 2× | 194 × 1148 | obrys okna + spodní hrana 330 mm (práh); hrany dveří odvozené, švy v textuře nejsou |
| 75_dvere | Dveře 2 (odvozeno z okna) | 2× | 280 × 1150 | obrys okna + spodní hrana 330 mm (práh); hrany dveří odvozené, švy v textuře nejsou |
## G. План детализации решёток и мелких деталей (заранее, как у Golfík)

Golfík: решётки/габариты вносит другая сессия (не дублировать). Для этой машины заранее подготовлен список; **числа вписать в таблицу ниже по мере замера** (по тому же методу: `tools/blueprint.html?id=traffic_kombi&solo=front|rear|side` + `&col=` для текстуры, `tools/parts.html` для листа).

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
