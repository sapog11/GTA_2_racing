# ТЗ: Imprezka WRX (`imprezka`)

> Живой документ. Любое новое число или изменение — дописывать сюда и добавлять строку в «История». Листы деталей: `design/blueprints/imprezka_parts/`, замер: `tools/blueprint.html?id=imprezka&an=1` (глубина) и `&col=side|front|rear` (текстура), генерация листов: `tools/parts.html`.
> **Чистый чертёж:** `design/blueprints/imprezka_clean.png` (контуры из GLB + замкнутые детали, сетка 50/100 мм) и 3D-таблица деталей `design/cars/imprezka_parts.json` (x/y/глубина, контуры в мм, флаг `confirmed`). Генератор: `tools/clean/clean_sheet.py`.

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

## G. План детализации решёток и мелких деталей (заранее, как у Golfík)

Golfík: решётки/габариты вносит другая сессия (не дублировать). Для этой машины заранее подготовлен список; **числа вписать в таблицу ниже по мере замера** (по тому же методу: `tools/blueprint.html?id=imprezka&solo=front|rear|side` + `&col=` для текстуры, `tools/parts.html` для листа).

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
### Ручные замеры решёток и мелких деталей (2026-12-13, соло-виды с сеткой; ±10 мм)
Листы: `design/blueprints/imprezka_parts/80…88_*.png`. Парные детали симметричны относительно x=0 (кроме выхлопа).

| деталь | размеры (мм) | положение | лист |
|---|---|---|---|
| воздухозаборник на капоте | отверстие 530 × 61 (по бокам до 628 у капота), 3 перегородки x −136/0/+134 | y 893–954; в профиле z 655–950 от переда, высота вершины ≈974 | 80 |
| верхняя решётка | 717 × 130, R≈45 | y 561–691, x ±360 | 81 |
| фары (пара) | кругл. рефлектор Ø165; корпус 173 × 154 | рефл. x ±507, ось y 626; корпус x 417…590, y 548–702; база между внутр. краями 834 | 82 |
| противотуманки | рамка 342 × 142; лампа Ø120 | x 478…820, y 295–437; лампа x ±666, y 366; база 956 | 83 |
| нижний воздухозаборник | 752 × 186 | y 290–476, x ±376; вертикальные перегородки x ±208 / ±100, 2 горизонтальные ламели | 84 |
| гнездо номера спереди | 363 × 170 | x ±182, y 344–514 (номер 520×110 не влезает – см. вопросы) | 84 |
| выхлоп | 1 труба, Ø90 / Ø64 | x −511 (вид сзади слева), y 309 | 85 |
| зеркала | 196 × 150 | x 777…973 от оси (ширина с зеркалами 1945); в профиле z 1514–1719 | 86 |
| ручки дверей | перед. 210 × 35, зад. 192 × 35 | перед. z 2130–2340, y 797–879; зад. z 3117–3309, y 841–923 | 87 |
| заднее крыло | длина 393, высота торца 302 | z 56–449 от зада; верх y 1323 | 88 |
| заднее стекло | 1200 × 208 (низ) | x ±600, y 1098–1306 | – |
| колёса | r 341; центры: перед z 906 от переда, зад z 3404; база по модели ≈2497 (прототип 2520 ✓) | ось y 346 | – |
| порог | y 200–323, z ≈ 1070…2600 | | – |
| ширина по фасаду | кузов у колёсных арок ≈1776 (прототип 1690); с зеркалами 1945 | | – |
| низ бампера | y ≈178–192 (по центру) | | – |

Не найдено/не проверено: задние фонари (в контурах сзади их нет – только в текстуре), швы дверей/капота/багажника.

<!-- G-AUTO -->
### Автозамер деталей (g_fill.py; ±15 мм; из текстуры + карты глубины)

**Элементы, видимые спереди** (не окрашенные в цвет кузова; пара = левая+правая, симметрия проверена по оси x):

| # | x от–до | высота от–до | ширина × высота | пара | база между (внутр. края) | отступ от земли |
|---|---|---|---|---|---|---|
| 1 | -878…731 | 909–1416 | 1609 × 507 | – |  | 909 |
| 2 | 559…881 | 906–1365 | 322 × 459 | – |  | 906 |
| 3 | -288…271 | 891–957 | 559 × 66 | – |  | 891 |
| 4 | 415…798 | 560–782 | 383 × 222 | да | 830 | 560 |
| 5 | -349…349 | 554–692 | 698 × 138 | – |  | 554 |
| 7 | 523…560 | 602–646 | 37 × 44 | – |  | 602 |
| 8 | -378…372 | 278–514 | 750 × 236 | – |  | 278 |
| 10 | 505…808 | 298–429 | 303 × 131 | да | 1010 | 298 |
| 12 | -786…-731 | 293–337 | 55 × 44 | – |  | 293 |
| 13 | 468…774 | 216–261 | 306 × 45 | да | 936 | 216 |
| 14 | -423…422 | 180–216 | 845 × 36 | – |  | 180 |
| 15 | 606…880 | 1–194 | 274 × 193 | да | 1212 | 1 |

**Элементы, видимые сзади** (не окрашенные в цвет кузова; пара = левая+правая, симметрия проверена по оси x):

| # | x от–до | высота от–до | ширина × высота | пара | база между (внутр. края) | отступ от земли |
|---|---|---|---|---|---|---|
| 1 | -598…597 | 1096–1260 | 1195 × 164 | – |  | 1096 |
| 2 | 778…945 | 941–1033 | 167 × 92 | да | 1556 | 941 |
| 3 | 546…817 | 680–938 | 271 × 258 | да | 1092 | 680 |
| 4 | -175…180 | 436–553 | 355 × 117 | – |  | 436 |
| 5 | -881…882 | 1–387 | 1763 × 386 | – |  | 1 |

**Карта глубины фасада** (мм от крайней точки носа/кормы вглубь; ноль = самая выступающая точка; чем больше число — тем глубже; строка = высота, столбец = смещение от оси): передняя часть

| výška od země mm | x=0 | x=200 | x=400 | x=600 | x=800 |
|---|---|---|---|---|---|
| 250 | 1 | 7 | 37 | 118 | 252 |
| 300 | 139 | 139 | 49 | 207 | 292 |
| 350 | 12 | 116 | 42 | 215 | 274 |
| 400 | 9 | 128 | 38 | 214 | 284 |
| 450 | 7 | 22 | 36 | 107 | 264 |
| 500 | 4 | 14 | 44 | 113 | 275 |
| 550 | 76 | 74 | 76 | 174 | 324 |
| 600 | 162 | 164 | 122 | 245 | 411 |
| 650 | 175 | 179 | 164 | 264 | 455 |
| 700 | 163 | 168 | 216 | 297 | 530 |
| 750 | 223 | 231 | 273 | 347 | 657 |
| 800 | 318 | 329 | 371 | 456 | 904 |
| 850 | 478 | 491 | 539 | 645 | 1398 |
| 900 | 714 | 723 | 796 | 972 | 2564 |
| 950 | 693 | 713 | 1220 | 1390 | 1553 |

задняя часть:

| výška od země mm | x=0 | x=200 | x=400 | x=600 | x=800 |
|---|---|---|---|---|---|
| 250 | 632 | 690 | 1222 | 1326 | 405 |
| 300 | 67 | 67 | 67 | 86 | 202 |
| 350 | 36 | 38 | 43 | 61 | 207 |
| 400 | 20 | 21 | 26 | 45 | 167 |
| 450 | 27 | 9 | 15 | 34 | 154 |
| 500 | 30 | 1 | 6 | 27 | 142 |
| 550 | 26 | 1 | 6 | 27 | 144 |
| 600 | 0 | 2 | 9 | 31 | 149 |
| 650 | 80 | 82 | 91 | 82 | 243 |
| 700 | 80 | 82 | 90 | 102 | 253 |
| 750 | 83 | 85 | 90 | 102 | 253 |
| 800 | 87 | 88 | 90 | 104 | 260 |
| 850 | 79 | 82 | 93 | 112 | 474 |
| 900 | 80 | 90 | 100 | 122 | 737 |
| 950 | 88 | 100 | 112 | 134 | 2678 |

Разница значений между соседними строками/столбцами = выпуклость/утопленность решёток, бампера, капота (по ней видно «заглубление верхней решётки относительно бампера»).

## Открытые вопросы
- [x] Интерьер: стиль приборки **sport** (Figma-арт `public/art/cockpit/sport.webp`) – чертёж `design/cars/interior/palubka_sport.png`, зоны в мм в `design/cars/interior/README.md`; 3D-узлы салона – `koncept_z_platform.md`.
- [ ] Швы дверей/капота/багажника – из текстуры не видны (после разбиения в Blender).
- [ ] Интерьер и задняя часть – не измерены (только прототип по таблице).
- [ ] Сверить лист «светлá» с видом в игре.

## История
| дата | что изменено |
|---|---|
| 2026-12-13 | Полный автозамер: размеры, углы, выпуклости, окна/фонари из текстуры, листы деталей |

<!-- UPGRADES -->
## F. Modernizace / tuning (design/upgrades/*.png, katalog `design/upgrades/kits.json`)

Platforma Koncept Z: hra staví toto auto na modelu Koncept Z a škáluje ho (`R3.ZB.imprezka`): **w = 1**, **sx = 0.96**, **sy = 1.09**, třída `rally`. Přepočet: 1 u (jednotka kitu) = **94.3 mm** podélně, **107.1 mm** svisle, **98.3 mm** příčně (délka auta 4340 mm / 46; výška × sy/sx; šířka × w/sx).

Základní výbava (stock): kit = ['wing', 'scoop', 'flaps'], přední světla `oval`, zadní světla `round`.

| modernizace | list | rozměr na tomto autě (d × v × š, mm) | poznámka |
|---|---|---|---|
| Křídlo GT (wing) (stock) | `design/upgrades/wing.png` | 498 × 419 × 1431 | profil: Bézier, tětiva 4.6 u (×0.85 skupina), rozpětí 19.6 u (×0.72·w), úhel -0.1 rad, druhý prvek -0.32 rad;  |
| Ducktail (zadní lipa) | `design/upgrades/duck.png` | 192 × 86 × 1572 | plochý box 2×0.45×16 u, sklon -0.18 rad |
| Prahy (boční lišty) | `design/upgrades/skirts.png` | 1698 × 64 × 2300 | 2× carbon 18×0.6×0.5 u |
| Sání na kapotě (scoop) (stock) | `design/upgrades/scoop.png` | 493 × 150 × 590 | lakovaný box 5×1.1×6 u, sklon -0.06; carbon čelo 0.4×0.8×5 |
| Zástěrky (blatníky) (stock) | `design/upgrades/flaps.png` | 38 × 386 × 2300 | 2× 0.4×3.6×3.4 u za zadními koly |
| Kompresor na kapotě (blower) | `design/upgrades/blower.png` | 613 × 621 × 531 | základna 6.5×1.4×5.4, blok 5.6×2.4×4.2, 5 žeber, chrom. sání r1.3/1.5 u v. 2.2, víčko r1.55 v. 0.4 |
| Boční výfuky (pipes) | `design/upgrades/pipes.png` | 1132 × 107 × 2378 | 2× válec r0.5 u, délka 12 u, chrom |
| Rally lišta se světly | `design/upgrades/rally.png` | 236 × 268 × 1278 | lišta 2×1×13 u + 4 světla 0.6×1.8×2.2 u (x .2, y 15.4, z ±1.5/±4.5), emisivní |
| Střešní nosiče (rails) | `design/upgrades/rails.png` | 1510 × 47 × 1150 | 2× 16×0.45×0.5 u |
| Žebřík na střeše | `design/upgrades/ladder.png` | 1387 × 32 × 1081 | 5 příček 0.3×0.3×11 u, rozteč 3.6 u |
| Pancíř (armor) | `design/upgrades/armor.png` | 4434 × 471 × 2422 | boční pláty 3× 7.4×3.4×0.45 u (x -9,-1,7; y 6.2; z ±12.1), nýty r0.18 u po 2.2 u, čelní/zadní pláty 0.5×2.6×20 |
| Přední rám / bull bar (grill=front) | `design/upgrades/grill_front.png` | 66 × 600 × 1966 | 2 vodorovné trubky r0.35 u délka 20 u (y 6.8 a 4, x 23.6), 4 svislé délka 5.6 u (z ±3, ±9.5, y 5.4), 2 šikmé d |
| Zadní mřížka (grill=both) | `design/upgrades/grill_rear.png` | 87 × 210 × 1474 | 6 lamel 0.25×0.25×15 u (y 12.9+0.3i, sklon 0.35 rad) + 4 svislé 0.25×2×0.25 u |
| Zadní světelná lišta (tl=bar) | `design/upgrades/tail_bar.png` | 19 × 19 × 1720 | emisivní 0.2×0.18×17.5 u, y 12.4 |
| Zadní světla split | `design/upgrades/tail_split.png` | 33 × 118 × 1631 | корпус 0.35×1.1×4.2 + svítivá část 0.4×0.35×3.8 u (y 11.6/11.75, z ±6.2 ·w), sklon ±0.08; brzdový bod 0.4×0.7 |
| Zadní světla kulatá (stock) | `design/upgrades/tail_round.png` | 28 × 204 × 1759 | 4× válec r0.95 u, délka 0.3, y 11.4, z ±5.4 a ±8 (·w) |
| Zadní světla svislá | `design/upgrades/tail_vertical.png` | 33 × 364 × 1838 | корпус 0.35×3.4×1.5 u + svítivá 0.4×3×0.9 u (y 10.8, z ±8.6·w) |
| Koncovky výfuku + difuzor | `design/upgrades/exhaust.png` | 85 × 90 × 1038 | koncovky r0.42 u délka 0.9 u (měřítko 0.7) y 4.35, x -22.6, z ±5.4 (nebo ±4.6/±6.2 s křídlem); difuzor = parts |
| SPZ (přední/zadní) | `design/upgrades/plate.png` | 4377 × 370 × 511 | deska 5.2×1.15 u; zadní x -23.15 y 5.6, přední x 23.2 y 3.3 |
| Sání plástve (intake_honeycomb) | `design/upgrades/intake.png` | 19 × 166 × 1907 | 3 sací otvory: střed (z 0, š 8, v 1.3, y 3.7), boky (z ±8.2, š 3, v 1.2, y 4, otočení 0.35 rad); parts/intake_ |

Další volby tuning-menu (`SAVE.tune[id]`): `wing`, `low` (snížení 0.8·zs), `tint`, `armor` (pancíř, šířka ×1.04), `nos`, `eng`, `gbx`, `turbo`, `aero`, `zkit`, `grill` (none/front/both), `rims` (stock/five/mesh/deep/turbine/split/te/multi – `public/models/parts/rim_*.glb`, jednotkový poloměr 0.95 u), `hl` (stock/led/angel/eye/slim), `tl`, `cal` (barva třmenů), `roof`/`hood`/`mir` (barva dílu), `pat`/`graf` (polepy), `spz` (SPZ text), `sw` (volant).

