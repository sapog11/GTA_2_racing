# ТЗ: MPV (provoz) (`traffic_mpv`)

> Живой документ. Любое новое число или изменение — дописывать сюда и добавлять строку в «История». Листы деталей: `design/blueprints/traffic_mpv_parts/`, общий лист `design/blueprints/traffic_mpv.png`, замер: `tools/blueprint.html?id=traffic_mpv&an=1` (глубина) и `&col=side|front|rear` (текстура), листы: `tools/parts.html`.

**Прототип:** MPV (orientačně). Размеры прототипа **orientační** (ověřit).

## A. Automaticky změřeno z modelu `public/models/cars/ai/traffic_mpv.glb` (hloubkové mapy + textura, ±10–20 mm)

Souřadnice: **z = vzdálenost od předního konce (mm), výška od země, x od osy auta** (u bokorysu v listech je předek vpravo).

| veličina | model | prototyp (MPV (orientačně)) |
|---|---|---|
| délka | 4500 | 4500 |
| šířka se zrcátky | 2122 | 1790 (bez zrcátek) |
| šířka karoserie bez zrcátek (max, y<850) | 1876 | 1790 |
| výška | 1752 | 1650 |
| rozvor | 2750 (prototyp); model: osy kol viz níže | 2750 |
| kolej | – | – |
| pneu / disky | viz kolo | 205/60 R16 / 6.5J ×16 |

**Kolo (model):** poloměr pneu 330 mm, šířka 194 mm, poloměr disku 247 mm; osy (z od předku, výška): [[933, 330], [933, 330], [3589, 330], [3589, 330]]

### Úhly a rozdělení horní linie (osa auta)

| díl | z od–do | výška od–do | délka po ploše | úhel | šířka (začátek → konec, max) | vzepětí ±300 / ±500 |
|---|---|---|---|---|---|---|
| Kapota | 300–1100 | 892→1064 | 907 | 12.2° | 1139 → 1633 (max 1743) | 8.9 / 15.8 |
| Čelní sklo (plocha po ose) | 1100–2000 | 1100→1606 | 993 | 30.8° | 1603 → 1352 (max 1603) | 17.5 / 42.2 |
| Střecha | 2000–4250 | 1618→1649 | 2207 | 0.8° | 1339 → 1081 (max 1348) | 9.5 / 18.6 |

Vrchol střechy: z=2900, výška 1699. Čelní sklo začíná z=1100, končí z=2000; zadní sklo z=4250–4350.

### Boční okna (z textury, obrys v listech `7x_okno_boc`)

| okno | z od–do | výška od–do | šířka × výška |
|---|---|---|---|
| 1 | 1206–4065 | 1016–1624 | 2859 × 608 |

### Čelní / zadní sklo, světla, zrcátka (pohled zepředu/zezadu; x od osy)

| prvek | x od–do | výška od–do | šířka × výška |
|---|---|---|---|
| čelní sklo | -714…715 | 1077–1570 | 1429 × 493 |
| zadní sklo | -740…739 | 1073–1616 | 1479 × 543 |
| přední světlo (jedno) | 478…853 | 649–880 | 375 × 231 |
| zadní světlo (jedno) | -279…282 | 891–1011 | 561 × 120 |

### Nárazníky

- přední: výška do 350 mm, šířka 1825 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 29, '500': 78, '700': 203}
- zadní: výška do 620 mm, šířka 1825 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 12, '500': 36, '700': 78}

### Šířka karoserie podél délky (polovina, bez zrcátek, mm)
z200:690, z400:851, z600:917, z800:929, z1000:938, z1200:938, z1400:921, z1600:922, z1800:924, z2000:926, z2200:927, z2400:928, z2600:927, z2800:925, z3000:923, z3200:928, z3400:938, z3600:938, z3800:925, z4000:904, z4200:865, z4400:756

### Náklon bočnice (polovina šířky v rovině vrcholu střechy: výška → polovina šířky)
300:892, 400:911, 500:914, 600:920, 700:924, 800:921, 900:916, 1000:906, 1100:836, 1200:801, 1300:767, 1400:735, 1500:701, 1600:668, 1700:-25

### Konvexnost čel (z od nejvyššího bodu středu, mm)
{'front': {450: {0: 0, 300: 27, 500: 79, 700: 280}, 550: {0: 0, 300: 32, 500: 77, 700: 208}}, 'rear': {450: {0: 0, 300: 12, 500: 36, 700: 79}, 550: {0: 0, 300: 12, 500: 36, 700: 77}}}

## B. Listy dílů (`design/blueprints/traffic_mpv_parts/`)

| list | díl | ks | rozměr (š × v, mm) | poznámka |
|---|---|---|---|---|
| 04_kapota | Kapota | 1× | 907 × 1744 | rozvinutý půdorys po ploše: délka 907 mm, šířka 1139→1633 mm (max 1743), sklon 12.2°, vzepětí 8.9/15.8 mm (±300/±500);  |
| 05_celni_sklo_plocha | Čelní sklo (plocha po ose) | 1× | 993 × 1604 | rozvinutý půdorys po ploše: délka 993 mm, šířka 1603→1352 mm (max 1603), sklon 30.8°, vzepětí 17.5/42.2 mm (±300/±500);  |
| 06_strecha | Střecha | 1× | 2207 × 1348 | rozvinutý půdorys po ploše: délka 2207 mm, šířka 1339→1081 mm (max 1348), sklon 0.8°, vzepětí 9.5/18.6 mm (±300/±500);  |
| 30_celni_sklo | Čelní sklo (pohled zepředu) | 1× | 1429 × 493 | průmět: šířka 1429 mm (dole/nahoře viz obrys), výška 1077–1570 mm |
| 31_zadni_sklo | Zadní sklo (pohled zezadu) | 1× | 1479 × 543 | průmět: šířka 1479 mm (dole/nahoře viz obrys), výška 1073–1616 mm |
| 40_svetlo_predni | Přední světlo (pár L+P, souměrně) | 2× | 1706 × 231 | jedno: 375 × 231 mm, x 478…853 od osy, výška 649–880 mm (z textury) |
| 42_svetlo_zadni | Zadní světlo (pár L+P, souměrně) | 2× | 564 × 120 | jedno: 561 × 120 mm, x -279…282 od osy, výška 891–1011 mm (z textury) |
| 50_kolo | Kolo (pneu + disk) | 4× | 660 × 660 | pneu r 330 mm, šířka 194 mm, disk r 247 mm, náboj r 66 mm; osy od předku: z 933/v 330, z 933/v 330, z 3589/v 330, z 3589/v 330 |
| 60_naraznik_predni | Přední nárazník | 1× | 1825 × 175 | výška 150–350 mm, vypouklost v půdorysu (výška 500): ±300 mm: 29, ±500 mm: 78, ±700 mm: 203 |
| 61_naraznik_zadni | Zadní nárazník | 1× | 1825 × 425 | výška 150–620 mm, vypouklost v půdorysu (výška 500): ±300 mm: 12, ±500 mm: 36, ±700 mm: 78 |
| 71_okno_boc | Boční okno 1 (z textury) | 2× | 2859 × 608 | poloha od předku: z 1206–4065 mm, výška 1016–1624 mm; obrys z textury modelu |
| 74_dvere | Dveře 1 (odvozeno z okna) | 2× | 2859 × 1294 | obrys okna + spodní hrana 330 mm (práh); hrany dveří odvozené, švy v textuře nejsou |
## G. План детализации решёток и мелких деталей (заранее, как у Golfík)

Golfík: решётки/габариты вносит другая сессия (не дублировать). Для этой машины заранее подготовлен список; **числа вписать в таблицу ниже по мере замера** (по тому же методу: `tools/blueprint.html?id=traffic_mpv&solo=front|rear|side` + `&col=` для текстуры, `tools/parts.html` для листа).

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
