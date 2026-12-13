# ТЗ: Taxi (provoz) (`traffic_taxi`)

> Живой документ. Любое новое число или изменение — дописывать сюда и добавлять строку в «История». Листы деталей: `design/blueprints/traffic_taxi_parts/`, общий лист `design/blueprints/traffic_taxi.png`, замер: `tools/blueprint.html?id=traffic_taxi&an=1` (глубина) и `&col=side|front|rear` (текстура), листы: `tools/parts.html`.

**Прототип:** sedan taxi (orientačně). Размеры прототипа **orientační** (ověřit).

## A. Automaticky změřeno z modelu `public/models/cars/ai/traffic_taxi.glb` (hloubkové mapy + textura, ±10–20 mm)

Souřadnice: **z = vzdálenost od předního konce (mm), výška od země, x od osy auta** (u bokorysu v listech je předek vpravo).

| veličina | model | prototyp (sedan taxi (orientačně)) |
|---|---|---|
| délka | 4800 | 4800 |
| šířka se zrcátky | 2212 | 1800 (bez zrcátek) |
| šířka karoserie bez zrcátek (max, y<850) | 2028 | 1800 |
| výška | 1784 | 1450 |
| rozvor | 2750 (prototyp); model: osy kol viz níže | 2750 |
| kolej | – | – |
| pneu / disky | viz kolo | 205/60 R16 / 6.5J ×16 |

**Kolo (model):** poloměr pneu 421 mm, šířka 518 mm, poloměr disku None mm; osy (z od předku, výška): [[977, 421], [969, 419], [3659, 388], [3656, 389]]

### Úhly a rozdělení horní linie (osa auta)

| díl | z od–do | výška od–do | délka po ploše | úhel | šířka (začátek → konec, max) | vzepětí ±300 / ±500 |
|---|---|---|---|---|---|---|
| Kapota | 200–1200 | 928→1089 | 928 | 10.1° | 1222 → 1680 (max 1680) | 9.8 / 20.5 |
| Čelní sklo (plocha po ose) | 1200–2050 | 1145→1526 | 896 | 25.5° | 1608 → 1374 (max 1634) | 10.9 / 34.2 |
| Střecha | 2050–3550 | 1545→1553 | 1728 | 0.3° | 1348 → 1319 (max 1361) | 5.5 / 20.5 |
| Zadní sklo (plocha po ose) | 3550–4300 | 1539→1242 | 716 | -24.5° | 1295 → 1431 (max 1431) | 13.3 / 40.9 |
| Zadní horní plocha (víko / zadní část) | 4300–4650 | 1219→1177 | 303 | -7.9° | 1511 → 1279 (max 1511) | 5.5 / 18.2 |

Vrchol střechy: z=2350, výška 1782. Čelní sklo začíná z=1200, končí z=2050; zadní sklo z=3550–4300.

### Boční okna (z textury, obrys v listech `7x_okno_boc`)

| okno | z od–do | výška od–do | šířka × výška |
|---|---|---|---|
| 1 | 1696–3673 | 1061–1559 | 1977 × 498 |

### Čelní / zadní sklo, světla, zrcátka (pohled zepředu/zezadu; x od osy)

| prvek | x od–do | výška od–do | šířka × výška |
|---|---|---|---|
| čelní sklo | -750…560 | 1093–1545 | 1310 × 452 |
| zadní sklo | -687…681 | 1205–1569 | 1368 × 364 |
| zadní světlo (jedno) | -258…246 | 862–915 | 504 × 53 |
| zrcátko (jedno) | 862…1104 | 1122–1237 | 242 × 115 |

### Nárazníky

- přední: výška do 700 mm, šířka 2025 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 37, '500': 17, '700': 195}
- zadní: výška do 620 mm, šířka 2025 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 9, '500': 32, '700': 106}

### Šířka karoserie podél délky (polovina, bez zrcátek, mm)
z200:743, z400:896, z600:952, z800:1014, z1000:966, z1200:967, z1400:958, z1600:959, z1800:960, z2000:961, z2200:962, z2400:963, z2600:966, z2800:962, z3000:957, z3200:955, z3400:969, z3600:974, z3800:970, z4000:951, z4200:912, z4400:866, z4600:797, z4800:-134

### Náklon bočnice (polovina šířky v rovině vrcholu střechy: výška → polovina šířky)
300:926, 400:953, 500:942, 600:949, 700:960, 800:963, 900:921, 1000:929, 1100:855, 1200:800, 1300:758, 1400:708, 1500:651, 1600:300, 1700:257

### Konvexnost čel (z od nejvyššího bodu středu, mm)
{'front': {450: {0: 0, 300: 14, 500: 2338, 700: 163}, 550: {0: 0, 300: 14, 500: 47, 700: 177}}, 'rear': {450: {0: 0, 300: 9, 500: 32, 700: 107}, 550: {0: 0, 300: 12, 500: 35, 700: 108}}}

## B. Listy dílů (`design/blueprints/traffic_taxi_parts/`)

| list | díl | ks | rozměr (š × v, mm) | poznámka |
|---|---|---|---|---|
| 04_kapota | Kapota | 1× | 928 × 1680 | rozvinutý půdorys po ploše: délka 928 mm, šířka 1222→1680 mm (max 1680), sklon 10.1°, vzepětí 9.8/20.5 mm (±300/±500);  |
| 05_celni_sklo_plocha | Čelní sklo (plocha po ose) | 1× | 896 × 1634 | rozvinutý půdorys po ploše: délka 896 mm, šířka 1608→1374 mm (max 1634), sklon 25.5°, vzepětí 10.9/34.2 mm (±300/±500);  |
| 06_strecha | Střecha | 1× | 1728 × 1362 | rozvinutý půdorys po ploše: délka 1728 mm, šířka 1348→1319 mm (max 1361), sklon 0.3°, vzepětí 5.5/20.5 mm (±300/±500);  |
| 07_zadni_sklo_plocha | Zadní sklo (plocha po ose) | 1× | 716 × 1432 | rozvinutý půdorys po ploše: délka 716 mm, šířka 1295→1431 mm (max 1431), sklon -24.5°, vzepětí 13.3/40.9 mm (±300/±500);  |
| 08_zadni_plocha | Zadní horní plocha (víko / zadní část) | 1× | 303 × 1510 | rozvinutý půdorys po ploše: délka 303 mm, šířka 1511→1279 mm (max 1511), sklon -7.9°, vzepětí 5.5/18.2 mm (±300/±500);  |
| 30_celni_sklo | Čelní sklo (pohled zepředu) | 1× | 1310 × 452 | průmět: šířka 1310 mm (dole/nahoře viz obrys), výška 1093–1545 mm |
| 31_zadni_sklo | Zadní sklo (pohled zezadu) | 1× | 1368 × 364 | průmět: šířka 1368 mm (dole/nahoře viz obrys), výška 1205–1569 mm |
| 42_svetlo_zadni | Zadní světlo (pár L+P, souměrně) | 2× | 516 × 53 | jedno: 504 × 53 mm, x -258…246 od osy, výška 862–915 mm (z textury) |
| 43_zrcatko | Zrcátko (pár L+P, souměrně) | 2× | 2208 × 115 | jedno: 242 × 115 mm, x 862…1104 od osy, výška 1122–1237 mm (z textury) |
| 50_kolo | Kolo (pneu + disk) | 4× | 842 × 842 | pneu r 421 mm, šířka 518 mm, disk r 303 mm, náboj r 84 mm; osy od předku: z 977/v 421, z 969/v 419, z 3659/v 388, z 3656/v 389 |
| 60_naraznik_predni | Přední nárazník | 1× | 2025 × 550 | výška 150–700 mm, vypouklost v půdorysu (výška 500): ±300 mm: 37, ±500 mm: 17, ±700 mm: 195 |
| 61_naraznik_zadni | Zadní nárazník | 1× | 2025 × 450 | výška 150–620 mm, vypouklost v půdorysu (výška 500): ±300 mm: 9, ±500 mm: 32, ±700 mm: 106 |
| 71_okno_boc | Boční okno 1 (z textury) | 2× | 1977 × 498 | poloha od předku: z 1696–3673 mm, výška 1061–1559 mm; obrys z textury modelu |
| 74_dvere | Dveře 1 (odvozeno z okna) | 2× | 1977 × 1229 | obrys okna + spodní hrana 330 mm (práh); hrany dveří odvozené, švy v textuře nejsou |
## G. План детализации решёток и мелких деталей (заранее, как у Golfík)

Golfík: решётки/габариты вносит другая сессия (не дублировать). Для этой машины заранее подготовлен список; **числа вписать в таблицу ниже по мере замера** (по тому же методу: `tools/blueprint.html?id=traffic_taxi&solo=front|rear|side` + `&col=` для текстуры, `tools/parts.html` для листа).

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
