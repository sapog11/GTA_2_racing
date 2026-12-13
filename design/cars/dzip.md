# ТЗ: Džíp (`dzip`)

> Живой документ. Любое новое число или изменение — дописывать сюда и добавлять строку в «История». Листы деталей: `design/blueprints/dzip_parts/`, общий лист `design/blueprints/dzip.png`, замер: `tools/blueprint.html?id=dzip&an=1` (глубина) и `&col=side|front|rear` (текстура), листы: `tools/parts.html`.
> **Чистый чертёж:** `design/blueprints/dzip_clean.png` (контуры из GLB + замкнутые детали, сетка 50/100 мм) и 3D-таблица деталей `design/cars/dzip_parts.json` (x/y/глубина, контуры в мм, флаг `confirmed`). Генератор: `tools/clean/clean_sheet.py`.

**Прототип:** terénní SUV (orientačně). Размеры прототипа **orientační** (ověřit).

## A. Automaticky změřeno z modelu `public/models/cars/ai/dzip.glb` (hloubkové mapy + textura, ±10–20 mm)

Souřadnice: **z = vzdálenost od předního konce (mm), výška od země, x od osy auta** (u bokorysu v listech je předek vpravo).

| veličina | model | prototyp (terénní SUV (orientačně)) |
|---|---|---|
| délka | 4400 | 4400 |
| šířka se zrcátky | 2059 | 1850 (bez zrcátek) |
| šířka karoserie bez zrcátek (max, y<850) | 1812 | 1850 |
| výška | 1934 | 1800 |
| rozvor | 2650 (prototyp); model: osy kol viz níže | 2650 |
| kolej | – | – |
| pneu / disky | viz kolo | 235/70 R16 / 7J ×16, 5×139.7 |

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
| čelní sklo | -637…636 | 1822–1927 | 1273 × 105 |
| zadní sklo | -645…633 | 1829–1927 | 1278 × 98 |
| zrcátko (jedno) | 737…814 | 896–1087 | 77 × 191 |

### Nárazníky

- přední: výška do 575 mm, šířka 1800 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 1, '500': 467, '700': 101}
- zadní: výška do 620 mm, šířka 1800 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 224, '500': 244, '700': 316}

### Šířka karoserie podél délky (polovina, bez zrcátek, mm)
z200:864, z400:905, z600:905, z800:906, z1000:903, z1200:868, z1400:855, z1600:855, z1800:856, z2000:857, z2200:858, z2400:855, z2600:855, z2800:906, z3000:903, z3200:904, z3400:904, z3600:892, z3800:875, z4000:855, z4200:-158

### Náklon bočnice (polovina šířky v rovině vrcholu střechy: výška → polovina šířky)
600:877, 700:884, 800:833, 900:841, 1000:846, 1100:831, 1200:812, 1300:792, 1400:756, 1500:738, 1600:720, 1700:698, 1800:689, 1900:603

### Konvexnost čel (z od nejvyššího bodu středu, mm)
{'front': {450: {0: 0, 300: 259, 500: 219, 700: 35}, 550: {0: 0, 300: 428, 500: 70, 700: 294}}, 'rear': {450: {0: 0, 300: 32, 500: 260, 700: 378}, 550: {0: 0, 300: 549, 500: 111, 700: 372}}}

## B. Listy dílů (`design/blueprints/dzip_parts/`)

| list | díl | ks | rozměr (š × v, mm) | poznámka |
|---|---|---|---|---|
| 04_kapota | Kapota | 1× | 804 × 1618 | rozvinutý půdorys po ploše: délka 804 mm, šířka 1603→1616 mm (max 1618), sklon 4.9°, vzepětí 14.7/25.7 mm (±300/±500);  |
| 05_celni_sklo_plocha | Čelní sklo (plocha po ose) | 1× | 697 × 1618 | rozvinutý půdorys po ploše: délka 697 mm, šířka 1360→886 mm (max 1618), sklon 45.8°, vzepětí 21.3/46.9 mm (±300/±500);  |
| 06_strecha | Střecha | 1× | 2118 × 1430 | rozvinutý půdorys po ploše: délka 2118 mm, šířka 1319→1396 mm (max 1429), sklon 1.0°, vzepětí 14.4/31.7 mm (±300/±500);  |
| 07_zadni_sklo_plocha | Zadní sklo (plocha po ose) | 1× | 371 × 1492 | rozvinutý půdorys po ploše: délka 371 mm, šířka 1395→1493 mm (max 1493), sklon -64.2°, vzepětí -0.2/-1.0 mm (±300/±500);  |
| 08_zadni_plocha | Zadní horní plocha (víko / zadní část) | 1× | 924 × 1620 | rozvinutý půdorys po ploše: délka 924 mm, šířka 1592→90 mm (max 1621), sklon 38.3°, vzepětí ?/? mm (±300/±500);  |
| 30_celni_sklo | Čelní sklo (pohled zepředu) | 1× | 1273 × 105 | průmět: šířka 1273 mm (dole/nahoře viz obrys), výška 1822–1927 mm |
| 31_zadni_sklo | Zadní sklo (pohled zezadu) | 1× | 1278 × 98 | průmět: šířka 1278 mm (dole/nahoře viz obrys), výška 1829–1927 mm |
| 43_zrcatko | Zrcátko (pár L+P, souměrně) | 2× | 1628 × 191 | jedno: 77 × 191 mm, x 737…814 od osy, výška 896–1087 mm (z textury) |
| 50_kolo | Kolo (pneu + disk) | 4× | 828 × 828 | pneu r 414 mm, šířka 309 mm, disk r 298 mm, náboj r 83 mm; osy od předku: z 714/v 415, z 715/v 414, z 3153/v 414, z 3154/v 413 |
| 60_naraznik_predni | Přední nárazník | 1× | 1800 × 425 | výška 150–575 mm, vypouklost v půdorysu (výška 500): ±300 mm: 1, ±500 mm: 467, ±700 mm: 101 |
| 61_naraznik_zadni | Zadní nárazník | 1× | 1800 × 450 | výška 150–620 mm, vypouklost v půdorysu (výška 500): ±300 mm: 224, ±500 mm: 244, ±700 mm: 316 |
## G. План детализации решёток и мелких деталей (заранее, как у Golfík)

Golfík: решётки/габариты вносит другая сессия (не дублировать). Для этой машины заранее подготовлен список; **числа вписать в таблицу ниже по мере замера** (по тому же методу: `tools/blueprint.html?id=dzip&solo=front|rear|side` + `&col=` для текстуры, `tools/parts.html` для листа).

| деталь | что замерить | значение |
|---|---|---|
| верхняя решётка (радиатор) | ширина × высота, высота от земли, число/шаг ламелей, наклон, заглубление от носа бампера | см. автозамер ниже ☐ |
| нижняя решётка / воздухозаборник бампера | ширина × высота, форма (трапеция: верх/низ), перегородки, шаг сот | см. автозамер ниже ☐ |
| расстояние между решётками | зазор по вертикали, по оси x | см. автозамер ниже ☐ |
| фары (пара) | ширина × высота, база между фарами, наклон верхней/нижней кромки, выпуклость по z | см. автозамер ниже ☐ |
| противотуманки / вставки | размер, отступ от края бампера | см. автозамер ниже ☐ |
| зеркало | размер, высота, вылет от борта | см. автозамер ниже ☐ |
| ручки дверей, стыки капота/багажника/дверей | положение z/высота, длина, зазор (мм) | см. автозамер ниже ☐ |
| выхлоп | число, диаметр, положение x/высота | см. автозамер ниже ☐ |
| номерной знак (посадочное место) | 520×110 мм (ЧР), высота от земли, наклон | см. автозамер ниже ☐ |
| задние фонари (форма в 3 видах) | ширина × высота, выпуклость, граница стёкол | см. автозамер ниже ☐ |
| симметрия | ось x=0; левые/правые детали задавать одной половиной + зеркало (`mir()`/`full()` в parts.html) | см. автозамер ниже ☐ |


<!-- G-MANUAL -->
### Ручные замеры решёток и мелких деталей (2026-12-13, соло-виды с сеткой; ±10–15 мм)
Листы: `design/blueprints/dzip_parts/80…87_*.png`. Пары симметричны относительно x=0 (кроме 85, 86, 87).

| деталь | размеры (мм) | положение | лист |
|---|---|---|---|
| передняя решётка | 812 × 210, ≈6 горизонтальных ламелей | x −408…+404, y 866–1076 | 80 |
| фары (пара, почти квадратные, скошенные углы) | ≈ 271 × 213 | x 444…715, y 863–1076 | 81 |
| гнездо номера спереди | 464 × 159 | x −231…+233, y 592–751 | 82 |
| боковые блоки бампера | 132 × 253 | x ±399…±531, y 556–809 | 82 |
| буксирные проушины | Ø≈70 | x ±372, y 547 | 82 |
| зеркала (крупные прямоугольные) | 164 × 170 | x 865…1029, y 1269–1439 (ширина с зеркалами 2059); в профиле z 1425–1542 | 83 |
| багажник на крыше | ширина ≈1204, длина ≈1757 | y 1893–1929; z 1931–3688 от переда | 84 |
| запаска на задней двери | Ø≈832, диск Ø≈380, толщина 376 | x −264 (слева от оси), y 1211; z 0–376 от зада | 85 |
| заднее стекло | ≈ 686 × 428 | x 43…729, y 1286–1714 | 86 |
| гнездо номера сзади | 457 × 188 | x −224…+233, y 588–776 | 86 |
| ручки дверей | 166 × 60 | перед. z 1978–2144, зад. z 2805–2968; y 1114–1174 | 87 |
| боковой поворотник | 109 × 46 | z 1101–1210, y 1024–1070 | 87 |
| задний угловой фонарь | 125 × 259 | z 399–523 от зада, y 860–1120 | 87 |
| передний угловой фонарь | 160 × 272 | z 117–277, y 842–1114 | 87 |
| колёса | r ≈428; центры: перед z ≈718, зад z ≈3157; база по модели ≈2439 (прототип 2650) | ось y ≈415 | – |
| лобовое стекло | из двух частей, центральная стойка x ≈ −10 | | – |

<!-- G-AUTO -->
### Автозамер деталей (g_fill.py; ±15 мм; из текстуры + карты глубины)

**Элементы, видимые спереди** (не окрашенные в цвет кузова; пара = левая+правая, симметрия проверена по оси x):

| # | x от–до | высота от–до | ширина × высота | пара | база между (внутр. края) | отступ от земли |
|---|---|---|---|---|---|---|
| 1 | 737…814 | 896–1087 | 77 × 191 | да | 1474 | 896 |
| 2 | 520…649 | 905–1048 | 129 × 143 | да | 1040 | 905 |

**Элементы, видимые сзади** (не окрашенные в цвет кузова; пара = левая+правая, симметрия проверена по оси x):

| # | x от–до | высота от–до | ширина × высота | пара | база между (внутр. края) | отступ от земли |
|---|---|---|---|---|---|---|
| 1 | 728…842 | 889–1088 | 114 × 199 | да | 1456 | 889 |
| 2 | 494…611 | 1034–1067 | 117 × 33 | – |  | 1034 |
| 3 | 853…891 | 609–675 | 38 × 66 | да | 1706 | 609 |
| 4 | 842…877 | 560–588 | 35 × 28 | – |  | 560 |

**Карта глубины фасада** (мм от крайней точки носа/кормы вглубь; ноль = самая выступающая точка; чем больше число — тем глубже; строка = высота, столбец = смещение от оси): передняя часть

| výška od země mm | x=0 | x=200 | x=400 | x=600 | x=800 |
|---|---|---|---|---|---|
| 250 | – | – | – | – | 330 |
| 300 | – | – | – | – | 312 |
| 350 | 620 | – | – | 3127 | 301 |
| 400 | 599 | 631 | 597 | 619 | 292 |
| 450 | 330 | 334 | 317 | 595 | 294 |
| 500 | 203 | 203 | 200 | 674 | 303 |
| 550 | 613 | 678 | 238 | 1185 | 318 |
| 600 | 16 | 16 | 44 | 66 | 103 |
| 650 | 12 | 14 | 25 | 47 | 81 |
| 700 | 12 | 16 | 24 | 47 | 75 |
| 750 | 22 | 12 | 23 | 49 | 69 |
| 800 | 145 | 146 | 150 | 162 | 210 |
| 850 | 126 | 127 | 4006 | 370 | 186 |
| 900 | 143 | 145 | 146 | 180 | 174 |
| 950 | 121 | 121 | 122 | 179 | 172 |

задняя часть:

| výška od země mm | x=0 | x=200 | x=400 | x=600 | x=800 |
|---|---|---|---|---|---|
| 250 | – | – | – | – | 868 |
| 300 | – | – | – | – | 849 |
| 350 | 1173 | – | – | 1259 | 836 |
| 400 | 1140 | 1219 | 1242 | 1163 | 831 |
| 450 | 1140 | 1214 | 1104 | 1151 | 762 |
| 500 | 1092 | 1095 | 864 | 941 | 776 |
| 550 | 1164 | 1705 | 429 | 1722 | 791 |
| 600 | 352 | 352 | 290 | 294 | 319 |
| 650 | 350 | 350 | 272 | 274 | 300 |
| 700 | 348 | 347 | 265 | 269 | 292 |
| 750 | 346 | 345 | 265 | 265 | 286 |
| 800 | 396 | 399 | 403 | 409 | 408 |
| 850 | 394 | 394 | 394 | 396 | 404 |
| 900 | 30 | 388 | 388 | 389 | 400 |
| 950 | 29 | 387 | 387 | 388 | 398 |

Разница значений между соседними строками/столбцами = выпуклость/утопленность решёток, бампера, капота (по ней видно «заглубление верхней решётки относительно бампера»).

## Открытые вопросы
- [x] Интерьер: стиль приборки **mid** (Figma-арт `public/art/cockpit/mid.webp`) – чертёж `design/cars/interior/palubka_mid.png`, зоны в мм в `design/cars/interior/README.md`; 3D-узлы салона – `koncept_z_platform.md`.
- [ ] Швы дверей/капота/багажника – из текстуры не видны (после разбиения в Blender).
- [ ] Интерьер: в игре машина использует салон платформы Koncept Z (см. `design/cars/koncept_z_platform.md`), у модели .glb собственного салона нет.
- [ ] Решётки/фары/зеркала – заполнить раздел G.
- [ ] Автосегментация проверена не вручную: сверить листы окон/фонарей с видом в игре.

## История
| дата | что изменено |
|---|---|
| 2026-12-13 | Полный автозамер: размеры, углы, выпуклости, окна/фонари из текстуры, листы деталей; раздел F (модернизации); раздел G (план) |

<!-- UPGRADES -->
## F. Modernizace / tuning (design/upgrades/*.png, katalog `design/upgrades/kits.json`)

Platforma Koncept Z: hra staví toto auto na modelu Koncept Z a škáluje ho (`R3.ZB.dzip`): **w = 1**, **sx = 1**, **sy = 1.3**, třída `hatch`. Přepočet: 1 u (jednotka kitu) = **95.7 mm** podélně, **124.3 mm** svisle, **95.7 mm** příčně (délka auta 4400 mm / 46; výška × sy/sx; šířka × w/sx).

Základní výbava (stock): kit = –, přední světla `round`, zadní světla `slim`.

| modernizace | list | rozměr na tomto autě (d × v × š, mm) | poznámka |
|---|---|---|---|
| Křídlo GT (wing) | `design/upgrades/wing.png` | 505 × 486 × 1393 | profil: Bézier, tětiva 4.6 u (×0.85 skupina), rozpětí 19.6 u (×0.72·w), úhel -0.1 rad, druhý prvek -0.32 rad;  |
| Ducktail (zadní lipa) | `design/upgrades/duck.png` | 195 × 99 × 1530 | plochý box 2×0.45×16 u, sklon -0.18 rad |
| Prahy (boční lišty) | `design/upgrades/skirts.png` | 1722 × 75 × 2238 | 2× carbon 18×0.6×0.5 u |
| Sání na kapotě (scoop) | `design/upgrades/scoop.png` | 500 × 174 × 574 | lakovaný box 5×1.1×6 u, sklon -0.06; carbon čelo 0.4×0.8×5 |
| Zástěrky (blatníky) | `design/upgrades/flaps.png` | 38 × 448 × 2238 | 2× 0.4×3.6×3.4 u za zadními koly |
| Kompresor na kapotě (blower) | `design/upgrades/blower.png` | 622 × 721 × 517 | základna 6.5×1.4×5.4, blok 5.6×2.4×4.2, 5 žeber, chrom. sání r1.3/1.5 u v. 2.2, víčko r1.55 v. 0.4 |
| Boční výfuky (pipes) | `design/upgrades/pipes.png` | 1148 × 124 × 2315 | 2× válec r0.5 u, délka 12 u, chrom |
| Rally lišta se světly | `design/upgrades/rally.png` | 239 × 311 × 1243 | lišta 2×1×13 u + 4 světla 0.6×1.8×2.2 u (x .2, y 15.4, z ±1.5/±4.5), emisivní |
| Střešní nosiče (rails) | `design/upgrades/rails.png` | 1530 × 55 × 1119 | 2× 16×0.45×0.5 u |
| Žebřík na střeše | `design/upgrades/ladder.png` | 1406 × 37 × 1052 | 5 příček 0.3×0.3×11 u, rozteč 3.6 u |
| Pancíř (armor) | `design/upgrades/armor.png` | 4496 × 547 × 2357 | boční pláty 3× 7.4×3.4×0.45 u (x -9,-1,7; y 6.2; z ±12.1), nýty r0.18 u po 2.2 u, čelní/zadní pláty 0.5×2.6×20 |
| Přední rám / bull bar (grill=front) | `design/upgrades/grill_front.png` | 67 × 696 × 1913 | 2 vodorovné trubky r0.35 u délka 20 u (y 6.8 a 4, x 23.6), 4 svislé délka 5.6 u (z ±3, ±9.5, y 5.4), 2 šikmé d |
| Zadní mřížka (grill=both) | `design/upgrades/grill_rear.png` | 88 × 244 × 1435 | 6 lamel 0.25×0.25×15 u (y 12.9+0.3i, sklon 0.35 rad) + 4 svislé 0.25×2×0.25 u |
| Zadní světelná lišta (tl=bar) | `design/upgrades/tail_bar.png` | 19 × 22 × 1674 | emisivní 0.2×0.18×17.5 u, y 12.4 |
| Zadní světla split | `design/upgrades/tail_split.png` | 33 × 137 × 1588 | pouzdro 0.35×1.1×4.2 + svítivá část 0.4×0.35×3.8 u (y 11.6/11.75, z ±6.2 ·w), sklon ±0.08; brzdový bod 0.4×0.7 |
| Zadní světla kulatá | `design/upgrades/tail_round.png` | 29 × 236 × 1712 | 4× válec r0.95 u, délka 0.3, y 11.4, z ±5.4 a ±8 (·w) |
| Zadní světla svislá | `design/upgrades/tail_vertical.png` | 33 × 423 × 1789 | pouzdro 0.35×3.4×1.5 u + svítivá 0.4×3×0.9 u (y 10.8, z ±8.6·w) |
| Koncovky výfuku + difuzor | `design/upgrades/exhaust.png` | 86 × 104 × 1010 | koncovky r0.42 u délka 0.9 u (měřítko 0.7) y 4.35, x -22.6, z ±5.4 (nebo ±4.6/±6.2 s křídlem); difuzor = parts |
| SPZ (přední/zadní) | `design/upgrades/plate.png` | 4437 × 429 × 497 | deska 5.2×1.15 u; zadní x -23.15 y 5.6, přední x 23.2 y 3.3 |
| Sání plástve (intake_honeycomb) | `design/upgrades/intake.png` | 19 × 193 × 1856 | 3 sací otvory: střed (z 0, š 8, v 1.3, y 3.7), boky (z ±8.2, š 3, v 1.2, y 4, otočení 0.35 rad); parts/intake_ |

Další volby tuning-menu (`SAVE.tune[id]`): `wing`, `low` (snížení 0.8·zs), `tint`, `armor` (pancíř, šířka ×1.04), `nos`, `eng`, `gbx`, `turbo`, `aero`, `zkit`, `grill` (none/front/both), `rims` (stock/five/mesh/deep/turbine/split/te/multi – `public/models/parts/rim_*.glb`, jednotkový poloměr 0.95 u), `hl` (stock/led/angel/eye/slim), `tl`, `cal` (barva třmenů), `roof`/`hood`/`mir` (barva dílu), `pat`/`graf` (polepy), `spz` (SPZ text), `sw` (volant).

