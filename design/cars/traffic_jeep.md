# ТЗ: Jeep (provoz) (`traffic_jeep`)

> Живой документ. Любое новое число или изменение — дописывать сюда и добавлять строку в «История». Листы деталей: `design/blueprints/traffic_jeep_parts/`, общий лист `design/blueprints/traffic_jeep.png`, замер: `tools/blueprint.html?id=traffic_jeep&an=1` (глубина) и `&col=side|front|rear` (текстура), листы: `tools/parts.html`.

**Прототип:** terénní SUV (orientačně). Размеры прототипа **orientační** (ověřit).

## A. Automaticky změřeno z modelu `public/models/cars/ai/traffic_jeep.glb` (hloubkové mapy + textura, ±10–20 mm)

Souřadnice: **z = vzdálenost od předního konce (mm), výška od země, x od osy auta** (u bokorysu v listech je předek vpravo).

| veličina | model | prototyp (terénní SUV (orientačně)) |
|---|---|---|
| délka | 4400 | 4400 |
| šířka se zrcátky | 2059 | 1850 (bez zrcátek) |
| šířka karoserie bez zrcátek (max, y<850) | 1812 | 1850 |
| výška | 1934 | 1850 |
| rozvor | 2650 (prototyp); model: osy kol viz níže | 2650 |
| kolej | – | – |
| pneu / disky | viz kolo | 235/70 R16 / 7J ×16 |

**Kolo (model):** poloměr pneu 414 mm, šířka 309 mm, poloměr disku None mm; osy (z od předku, výška): [[714, 415], [715, 414], [3153, 414], [3154, 413]]

### Úhly a rozdělení horní linie (osa auta)

| díl | z od–do | výška od–do | délka po ploše | úhel | šířka (začátek → konec, max) | vzepětí ±300 / ±500 |
|---|---|---|---|---|---|---|
| Kapota | 250–1150 | 1222→1290 | 804 | 4.9° | 1603 → 1616 (max 1618) | 14.7 / 25.7 |
| Čelní sklo (plocha po ose) | 1150–1650 | 1332→1795 | 697 | 45.8° | 1360 → 886 (max 1618) | 21.3 / 46.9 |
| Střecha | 1650–3700 | 1821→1855 | 2118 | 1.0° | 1319 → 1396 (max 1429) | 14.4 / 31.7 |
| Zadní sklo (plocha po ose) | 3700–3950 | 1854→1543 | 371 | -64.2° | 1395 → 1493 (max 1493) | -0.2 / -1.0 |
| Zadní horní plocha (víko / zadní část) | 3950–4320 | 1305→1581 | 924 | 38.3° | 1592 → 90 (max 1621) | – / – |

Vrchol střechy: z=3650, výška 1924. Čelní sklo začíná z=1150, končí z=1650; zadní sklo z=3700–3950.

### Boční okna (z textury, obrys v listech `7x_okno_boc`)

| okno | z od–do | výška od–do | šířka × výška |
|---|---|---|---|

### Čelní / zadní sklo, světla, zrcátka (pohled zepředu/zezadu; x od osy)

| prvek | x od–do | výška od–do | šířka × výška |
|---|---|---|---|
| čelní sklo | -637…638 | 1822–1927 | 1275 × 105 |
| zadní sklo | -645…633 | 1829–1927 | 1278 × 98 |
| zrcátko (jedno) | 737…814 | 894–1087 | 77 × 193 |

### Nárazníky

- přední: výška do 575 mm, šířka 1800 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 1, '500': 467, '700': 101}
- zadní: výška do 620 mm, šířka 1800 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 224, '500': 244, '700': 316}

### Šířka karoserie podél délky (polovina, bez zrcátek, mm)
z200:864, z400:905, z600:905, z800:906, z1000:903, z1200:868, z1400:855, z1600:855, z1800:856, z2000:857, z2200:858, z2400:855, z2600:855, z2800:906, z3000:903, z3200:904, z3400:904, z3600:892, z3800:875, z4000:855, z4200:-158

### Náklon bočnice (polovina šířky v rovině vrcholu střechy: výška → polovina šířky)
600:877, 700:884, 800:833, 900:841, 1000:846, 1100:831, 1200:812, 1300:792, 1400:756, 1500:738, 1600:720, 1700:698, 1800:689, 1900:603

### Konvexnost čel (z od nejvyššího bodu středu, mm)
{'front': {450: {0: 0, 300: 259, 500: 219, 700: 35}, 550: {0: 0, 300: 428, 500: 70, 700: 294}}, 'rear': {450: {0: 0, 300: 32, 500: 260, 700: 378}, 550: {0: 0, 300: 549, 500: 111, 700: 372}}}

## B. Listy dílů (`design/blueprints/traffic_jeep_parts/`)

| list | díl | ks | rozměr (š × v, mm) | poznámka |
|---|---|---|---|---|
| 04_kapota | Kapota | 1× | 804 × 1618 | rozvinutý půdorys po ploše: délka 804 mm, šířka 1603→1616 mm (max 1618), sklon 4.9°, vzepětí 14.7/25.7 mm (±300/±500);  |
| 05_celni_sklo_plocha | Čelní sklo (plocha po ose) | 1× | 697 × 1618 | rozvinutý půdorys po ploše: délka 697 mm, šířka 1360→886 mm (max 1618), sklon 45.8°, vzepětí 21.3/46.9 mm (±300/±500);  |
| 06_strecha | Střecha | 1× | 2118 × 1430 | rozvinutý půdorys po ploše: délka 2118 mm, šířka 1319→1396 mm (max 1429), sklon 1.0°, vzepětí 14.4/31.7 mm (±300/±500);  |
| 07_zadni_sklo_plocha | Zadní sklo (plocha po ose) | 1× | 371 × 1492 | rozvinutý půdorys po ploše: délka 371 mm, šířka 1395→1493 mm (max 1493), sklon -64.2°, vzepětí -0.2/-1.0 mm (±300/±500);  |
| 08_zadni_plocha | Zadní horní plocha (víko / zadní část) | 1× | 924 × 1620 | rozvinutý půdorys po ploše: délka 924 mm, šířka 1592→90 mm (max 1621), sklon 38.3°, vzepětí ?/? mm (±300/±500);  |
| 30_celni_sklo | Čelní sklo (pohled zepředu) | 1× | 1275 × 105 | průmět: šířka 1275 mm (dole/nahoře viz obrys), výška 1822–1927 mm |
| 31_zadni_sklo | Zadní sklo (pohled zezadu) | 1× | 1278 × 98 | průmět: šířka 1278 mm (dole/nahoře viz obrys), výška 1829–1927 mm |
| 43_zrcatko | Zrcátko (pár L+P, souměrně) | 2× | 1628 × 193 | jedno: 77 × 193 mm, x 737…814 od osy, výška 894–1087 mm (z textury) |
| 50_kolo | Kolo (pneu + disk) | 4× | 828 × 828 | pneu r 414 mm, šířka 309 mm, disk r 298 mm, náboj r 83 mm; osy od předku: z 714/v 415, z 715/v 414, z 3153/v 414, z 3154/v 413 |
| 60_naraznik_predni | Přední nárazník | 1× | 1800 × 425 | výška 150–575 mm, vypouklost v půdorysu (výška 500): ±300 mm: 1, ±500 mm: 467, ±700 mm: 101 |
| 61_naraznik_zadni | Zadní nárazník | 1× | 1800 × 450 | výška 150–620 mm, vypouklost v půdorysu (výška 500): ±300 mm: 224, ±500 mm: 244, ±700 mm: 316 |
## G. План детализации решёток и мелких деталей (заранее, как у Golfík)

Golfík: решётки/габариты вносит другая сессия (не дублировать). Для этой машины заранее подготовлен список; **числа вписать в таблицу ниже по мере замера** (по тому же методу: `tools/blueprint.html?id=traffic_jeep&solo=front|rear|side` + `&col=` для текстуры, `tools/parts.html` для листа).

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
