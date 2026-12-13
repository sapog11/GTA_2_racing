# ТЗ: Bavorák E46 (`bavorak`)

> Живой документ. Любое новое число или изменение — дописывать сюда и добавлять строку в «История». Листы деталей: `design/blueprints/bavorak_parts/`, замер: `tools/blueprint.html?id=bavorak&an=1` (глубина) и `&col=side|front|rear` (текстура), генерация листов: `tools/parts.html`.
> **Чистый чертёж:** `design/blueprints/bavorak_clean.png` (контуры из GLB + замкнутые детали, сетка 50/100 мм) и 3D-таблица деталей `design/cars/bavorak_parts.json` (x/y/глубина, контуры в мм, флаг `confirmed`). Генератор: `tools/clean/clean_sheet.py`.

**Прототип:** BMW řady 3 E46 sedan. Размеры в таблице «прототип» – orientační (ověřit).

## A. Automaticky změřeno z modelu `public/models/cars/ai/bavorak.glb` (hloubkové mapy + textura, ±10–20 mm)

Souřadnice: **z = vzdálenost od předního konce (mm), výška od země, x od osy auta** (u bokorysu v listech je předek vpravo).

| veličina | model | prototyp (BMW řady 3 E46 sedan) |
|---|---|---|
| délka | 4471 | 4471 |
| šířka se zrcátky | 2012 | 1739 (bez zrcátek) |
| šířka karoserie bez zrcátek (max, y<850) | 1830 | 1739 |
| výška | 1365 | 1415 |
| rozvor | 2725 (prototyp); model: osy kol viz níže | 2725 |
| kolej | – | 1480 / 1488 |
| pneu / disky | viz kolo | 205/55 R16 … 225/45 R17 / 7–7.5J ×16/17, 5×120 |

**Kolo (model):** poloměr pneu 371 mm, šířka 299 mm, poloměr disku 260 mm; osy (z od předku, výška): [[934, 372], [929, 369], [3489, 378], [3489, 375]]

### Úhly a rozdělení horní linie (osa auta)

| díl | z od–do | výška od–do | délka po ploše | úhel | šířka (začátek → konec, max) | vzepětí ±300 / ±500 |
|---|---|---|---|---|---|---|
| Kapota | 200–1500 | 733→978 | 1340 | 10.7° | 892 → 1468 (max 1590) | 8.2 / 38.9 |
| Čelní sklo (plocha po ose) | 1500–2150 | 1008→1301 | 623 | 28.0° | 1132 → 1233 (max 1360) | 17.3 / 50.1 |
| Střecha | 2150–3150 | 1320→1335 | 1005 | 0.8° | 1197 → 1132 (max 1205) | 8.4 / 25.2 |
| Zadní sklo (plocha po ose) | 3150–3950 | 1323→1034 | 808 | -21.1° | 1165 → 1332 (max 1375) | 16.1 / 52.6 |
| Zadní horní plocha (víko / zadní část) | 3950–4350 | 1016→984 | 352 | -5.2° | 1489 → 1124 (max 1525) | 5.2 / 16.2 |

Vrchol střechy: z=2600, výška 1364. Čelní sklo začíná z=1500, končí z=2150; zadní sklo z=3150–3950.

### Boční okna (z textury, obrys v listech `7x_okno_boc`)

| okno | z od–do | výška od–do | šířka × výška |
|---|---|---|---|
| 1 | 1867–3422 | 904–1301 | 1555 × 397 |

### Čelní / zadní sklo, světla, zrcátka (pohled zepředu/zezadu; x od osy)

| prvek | x od–do | výška od–do | šířka × výška |
|---|---|---|---|
| čelní sklo | -730…746 | 925–1311 | 1476 × 386 |
| zadní sklo | -665…669 | 1003–1336 | 1334 × 333 |
| přední světlo (jedno) | -757…-623 | 575–703 | 134 × 128 |
| spodní otvor / mlhovka (jedno) | -753…-617 | 329–374 | 136 × 45 |
| zadní světlo (jedno) | 745…807 | 714–851 | 62 × 137 |

### Nárazníky

- přední: výška do 350 mm, šířka 1775 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 25, '500': 73, '700': 153}
- zadní: výška do 620 mm, šířka 1800 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 49, '500': 36, '700': 3}

### Šířka karoserie podél délky (polovina, bez zrcátek, mm)
z200:767, z400:850, z600:896, z800:907, z1000:911, z1200:907, z1400:905, z1600:906, z1800:906, z2000:906, z2200:907, z2400:908, z2600:909, z2800:909, z3000:910, z3200:909, z3400:915, z3600:910, z3800:895, z4000:866, z4200:835, z4400:750

### Náklon bočnice (polovina šířky v rovině vrcholu střechy: výška → polovina šířky)
200:825, 300:865, 400:874, 500:894, 600:880, 700:888, 800:882, 900:810, 1000:739, 1100:692, 1200:628, 1300:570

### Konvexnost čel (z od nejvyššího bodu středu, mm)
{'front': {450: {0: 0, 300: 27, 500: 78, 700: 158}, 550: {0: 0, 300: 23, 500: 126, 700: 180}}, 'rear': {450: {0: 0, 300: 40, 500: 26, 700: 7}, 550: {0: 0, 300: 3, 500: 17, 700: 48}}}

## B. Listy dílů (`design/blueprints/bavorak_parts/`)

| list | díl | ks | rozměr (š × v, mm) | poznámka |
|---|---|---|---|---|
| 04_kapota | Kapota | 1× | 1340 × 1590 | rozvinutý půdorys po ploše: délka 1340 mm, šířka 892→1468 mm (max 1590), sklon 10.7°, vzepětí 8.2/38.9 mm (±300/±500);  |
| 05_celni_sklo_plocha | Čelní sklo (plocha po ose) | 1× | 623 × 1360 | rozvinutý půdorys po ploše: délka 623 mm, šířka 1132→1233 mm (max 1360), sklon 28.0°, vzepětí 17.3/50.1 mm (±300/±500);  |
| 06_strecha | Střecha | 1× | 1005 × 1204 | rozvinutý půdorys po ploše: délka 1005 mm, šířka 1197→1132 mm (max 1205), sklon 0.8°, vzepětí 8.4/25.2 mm (±300/±500);  |
| 07_zadni_sklo_plocha | Zadní sklo (plocha po ose) | 1× | 808 × 1376 | rozvinutý půdorys po ploše: délka 808 mm, šířka 1165→1332 mm (max 1375), sklon -21.1°, vzepětí 16.1/52.6 mm (±300/±500);  |
| 08_zadni_plocha | Zadní horní plocha (víko / zadní část) | 1× | 352 × 1526 | rozvinutý půdorys po ploše: délka 352 mm, šířka 1489→1124 mm (max 1525), sklon -5.2°, vzepětí 5.2/16.2 mm (±300/±500);  |
| 30_celni_sklo | Čelní sklo (pohled zepředu) | 1× | 1476 × 386 | průmět: šířka 1476 mm (dole/nahoře viz obrys), výška 925–1311 mm |
| 31_zadni_sklo | Zadní sklo (pohled zezadu) | 1× | 1334 × 333 | průmět: šířka 1334 mm (dole/nahoře viz obrys), výška 1003–1336 mm |
| 40_svetlo_predni | Přední světlo (pár L+P, souměrně) | 2× | 1514 × 128 | jedno: 134 × 128 mm, x -757…-623 od osy, výška 575–703 mm (z textury) |
| 41_mlhovka | Přední spodní otvor / mlhovka (pár L+P, souměrně) | 2× | 1506 × 45 | jedno: 136 × 45 mm, x -753…-617 od osy, výška 329–374 mm (z textury) |
| 42_svetlo_zadni | Zadní světlo (pár L+P, souměrně) | 2× | 1614 × 137 | jedno: 62 × 137 mm, x 745…807 od osy, výška 714–851 mm (z textury) |
| 50_kolo | Kolo (pneu + disk) | 4× | 742 × 742 | pneu r 371 mm, šířka 299 mm, disk r 260 mm, náboj r 74 mm; osy od předku: z 934/v 372, z 929/v 369, z 3489/v 378, z 3489/v 375 |
| 60_naraznik_predni | Přední nárazník | 1× | 1775 × 175 | výška 150–350 mm, vypouklost v půdorysu (výška 500): ±300 mm: 25, ±500 mm: 73, ±700 mm: 153 |
| 61_naraznik_zadni | Zadní nárazník | 1× | 1800 × 425 | výška 150–620 mm, vypouklost v půdorysu (výška 500): ±300 mm: 49, ±500 mm: 36, ±700 mm: 3 |
| 71_okno_boc | Boční okno 1 (z textury) | 2× | 1555 × 397 | poloha od předku: z 1867–3422 mm, výška 904–1301 mm; obrys z textury modelu |
| 74_dvere | Dveře 1 (odvozeno z okna) | 2× | 1555 × 971 | obrys okna + spodní hrana 330 mm (práh); hrany dveří odvozené, švy v textuře nejsou |

## G. План детализации решёток и мелких деталей (заранее, как у Golfík)

Golfík: решётки/габариты вносит другая сессия (не дублировать). Для этой машины заранее подготовлен список; **числа вписать в таблицу ниже по мере замера** (по тому же методу: `tools/blueprint.html?id=bavorak&solo=front|rear|side` + `&col=` для текстуры, `tools/parts.html` для листа).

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
### Ручные замеры решёток и мелких деталей (2026-12-13, по соло-видам спереди/сзади/сбоку с сеткой; ±10 мм)
Листы: `design/blueprints/bavorak_parts/80…87_*.png`. Все парные детали симметричны относительно оси x=0 (проверено).

| деталь | размеры (мм) | положение | лист |
|---|---|---|---|
| нижняя решётка | 1037 (верх) / 982 (низ) × 137 | y 265–402, x ±519; 2 горизонтальные ламели по 48 мм (y 309, 357); 3 вертикальные перегородки x −272 / 0 / +271 (шаг 271); утоплена на 100–220 мм от носа бампера | 80 |
| «верхняя решётка» | отдельной решётки нет: капот и бампер сплошные, проём только нижний | шов капот/бампер y 534 | – |
| фары (пара) | корпус 400 × 168; 2 круглых рефлектора: внутр. Ø160 (x 510), внешн. Ø140 (x 708) | y 551–719, ось y 634; корпус x 396…796; база между внутренними краями корпусов 792; утоплены ≈100 мм от бампера | 81 |
| противотуманки | 193 × 89 каждая | x 587…780, y 303–392; база между внутр. краями 1174 | 82 |
| гнездо номера спереди | 579 × 142 | x ±288, y 392–534; сам номер 520 × 110 | 83 |
| гнездо номера сзади | 348 × 135 (в модели; номер 520 × 110 целиком не влезает – проверить) | x ±174, y 394–529 | 84 |
| выхлоп | 2 трубы: внешн. Ø134, внутр. Ø94 | x ±487, ось y 290; нижняя кромка бампера 148 | 85 |
| зеркала | 229 × 128 каждое | x 775…1004 от оси, y 913–1041; ширина с зеркалами 2008; в профиле z 1669–1906 от переда | 86 |
| ручка двери | 193 × 35 | z 2500–2693 от переда, y 733–768 | 87 |
| задние фонари (полоски) | тонкие линии отражателей y 583–614, x ≈199…663 от оси | + угловые части x 745–807, y 714–851 | (см. автозамер) |
| линия характера борта | длина ≈1807, y ≈509 | z 1326–3133 от переда | – |
| верхняя линия окон (пояс) | y ≈926–940 | z ≈1430–2590 | – |
| порог | y 298–319 | вдоль арок | – |
| крышка багажника, ручка-планка | 343 мм шириной, y ≈800 | x ±172 | – |
| колёса | r 343, центры: перед z 914 от переда, зад z 3474; база по модели ≈2560 мм (прототип 2725 – расхождение, учесть) | высота оси 346; верх арки ≈ 690–700 | – |
| низ бампера (центр) | трапеция x ±361 | y 148–169 | – |

Открыто по bavorak: швы/стыки дверей, капота, багажника (после Blender-split); размер реальной SPZ-рамки сзади.

<!-- G-AUTO -->
### Автозамер деталей (g_fill.py; ±15 мм; из текстуры + карты глубины)

**Элементы, видимые спереди** (не окрашенные в цвет кузова; пара = левая+правая, симметрия проверена по оси x):

| # | x от–до | высота от–до | ширина × высота | пара | база между (внутр. края) | отступ от земли |
|---|---|---|---|---|---|---|
| 1 | 440…587 | 573–708 | 147 × 135 | да | 880 | 573 |
| 2 | 622…761 | 576–702 | 139 × 126 | да | 1244 | 576 |
| 4 | 624…748 | 329–378 | 124 × 49 | да | 1248 | 329 |

**Элементы, видимые сзади** (не окрашенные в цвет кузова; пара = левая+правая, симметрия проверена по оси x):

| # | x от–до | высота от–до | ширина × высота | пара | база между (внутр. края) | отступ от земли |
|---|---|---|---|---|---|---|
| 1 | 745…807 | 714–851 | 62 × 137 | да | 1490 | 714 |

**Карта глубины фасада** (мм от крайней точки носа/кормы вглубь; ноль = самая выступающая точка; чем больше число — тем глубже; строка = высота, столбец = смещение от оси): передняя часть

| výška od země mm | x=0 | x=200 | x=400 | x=600 | x=800 |
|---|---|---|---|---|---|
| 250 | 14 | 29 | 70 | 139 | 275 |
| 300 | 98 | 208 | 222 | 151 | 285 |
| 350 | 102 | 186 | 199 | 170 | 263 |
| 400 | 1 | 8 | 177 | 133 | 248 |
| 450 | 1 | 12 | 50 | 110 | 238 |
| 500 | 2 | 12 | 45 | 107 | 228 |
| 550 | 78 | 86 | 161 | 241 | 307 |
| 600 | 100 | 109 | 172 | 227 | 342 |
| 650 | 105 | 113 | 169 | 231 | 356 |
| 700 | 153 | 162 | 213 | 263 | 425 |
| 750 | 227 | 238 | 286 | 354 | 559 |
| 800 | 343 | 353 | 394 | 516 | 748 |
| 850 | 510 | 523 | 577 | 747 | 1088 |
| 900 | 768 | 790 | 866 | 1271 | 1691 |
| 950 | 1304 | 1318 | 1356 | 1556 | 1733 |

задняя часть:

| výška od země mm | x=0 | x=200 | x=400 | x=600 | x=800 |
|---|---|---|---|---|---|
| 250 | 521 | 524 | 339 | 440 | 529 |
| 300 | 52 | 55 | 61 | 84 | 314 |
| 350 | 40 | 40 | 49 | 70 | 284 |
| 400 | 50 | 28 | 35 | 56 | 202 |
| 450 | 54 | 11 | 18 | 38 | 146 |
| 500 | 56 | 5 | 12 | 31 | 125 |
| 550 | 1 | 1 | 8 | 28 | 117 |
| 600 | 34 | 36 | 46 | 67 | 195 |
| 650 | 62 | 65 | 76 | 100 | 242 |
| 700 | 79 | 60 | 73 | 98 | 235 |
| 750 | 83 | 59 | 73 | 97 | 242 |
| 800 | 70 | 61 | 74 | 99 | 272 |
| 850 | 59 | 69 | 81 | 106 | 341 |
| 900 | 71 | 82 | 94 | 119 | 563 |
| 950 | 90 | 94 | 105 | 130 | 2667 |

Разница значений между соседними строками/столбцами = выпуклость/утопленность решёток, бампера, капота (по ней видно «заглубление верхней решётки относительно бампера»).

## Открытые вопросы
- [x] Интерьер: стиль приборки **mid** (Figma-арт `public/art/cockpit/mid.webp`) – чертёж `design/cars/interior/palubka_mid.png`, зоны в мм в `design/cars/interior/README.md`; 3D-узлы салона – `koncept_z_platform.md`.
- [ ] Швы дверей/капота/багажника – из текстуры не видны (после разбиения в Blender).
- [ ] Интерьер и задняя часть – не измерены (только прототип по таблице).
- [ ] Сверить лист «светлá» с видом в игре.

## История
| дата | что изменено |
|---|---|
| 2026-12-13 | Полный автозамер: размеры, углы, выпуклости, окна/фонари из текстуры, листы деталей |

<!-- UPGRADES -->
## F. Modernizace / tuning (design/upgrades/*.png, katalog `design/upgrades/kits.json`)

Platforma Koncept Z: hra staví toto auto na modelu Koncept Z a škáluje ho (`R3.ZB.bavorak`): **w = 1**, **sx = 1**, **sy = 1.07**, třída `sedan`. Přepočet: 1 u (jednotka kitu) = **97.2 mm** podélně, **104.0 mm** svisle, **97.2 mm** příčně (délka auta 4471 mm / 46; výška × sy/sx; šířka × w/sx).

Základní výbava (stock): kit = ['duck', 'skirts'], přední světla `angel`, zadní světla `split`.

| modernizace | list | rozměr na tomto autě (d × v × š, mm) | poznámka |
|---|---|---|---|
| Křídlo GT (wing) | `design/upgrades/wing.png` | 513 × 407 × 1415 | profil: Bézier, tětiva 4.6 u (×0.85 skupina), rozpětí 19.6 u (×0.72·w), úhel -0.1 rad, druhý prvek -0.32 rad;  |
| Ducktail (zadní lipa) (stock) | `design/upgrades/duck.png` | 198 × 83 × 1555 | plochý box 2×0.45×16 u, sklon -0.18 rad |
| Prahy (boční lišty) (stock) | `design/upgrades/skirts.png` | 1750 × 62 × 2274 | 2× carbon 18×0.6×0.5 u |
| Sání na kapotě (scoop) | `design/upgrades/scoop.png` | 508 × 146 × 583 | lakovaný box 5×1.1×6 u, sklon -0.06; carbon čelo 0.4×0.8×5 |
| Zástěrky (blatníky) | `design/upgrades/flaps.png` | 39 × 374 × 2274 | 2× 0.4×3.6×3.4 u za zadními koly |
| Kompresor na kapotě (blower) | `design/upgrades/blower.png` | 632 × 603 × 525 | základna 6.5×1.4×5.4, blok 5.6×2.4×4.2, 5 žeber, chrom. sání r1.3/1.5 u v. 2.2, víčko r1.55 v. 0.4 |
| Boční výfuky (pipes) | `design/upgrades/pipes.png` | 1166 × 104 × 2352 | 2× válec r0.5 u, délka 12 u, chrom |
| Rally lišta se světly | `design/upgrades/rally.png` | 243 × 260 × 1264 | lišta 2×1×13 u + 4 světla 0.6×1.8×2.2 u (x .2, y 15.4, z ±1.5/±4.5), emisivní |
| Střešní nosiče (rails) | `design/upgrades/rails.png` | 1555 × 46 × 1137 | 2× 16×0.45×0.5 u |
| Žebřík na střeše | `design/upgrades/ladder.png` | 1429 × 31 × 1069 | 5 příček 0.3×0.3×11 u, rozteč 3.6 u |
| Pancíř (armor) | `design/upgrades/armor.png` | 4568 × 458 × 2395 | boční pláty 3× 7.4×3.4×0.45 u (x -9,-1,7; y 6.2; z ±12.1), nýty r0.18 u po 2.2 u, čelní/zadní pláty 0.5×2.6×20 |
| Přední rám / bull bar (grill=front) | `design/upgrades/grill_front.png` | 68 × 582 × 1944 | 2 vodorovné trubky r0.35 u délka 20 u (y 6.8 a 4, x 23.6), 4 svislé délka 5.6 u (z ±3, ±9.5, y 5.4), 2 šikmé d |
| Zadní mřížka (grill=both) | `design/upgrades/grill_rear.png` | 89 × 204 × 1458 | 6 lamel 0.25×0.25×15 u (y 12.9+0.3i, sklon 0.35 rad) + 4 svislé 0.25×2×0.25 u |
| Zadní světelná lišta (tl=bar) | `design/upgrades/tail_bar.png` | 19 × 19 × 1701 | emisivní 0.2×0.18×17.5 u, y 12.4 |
| Zadní světla split (stock) | `design/upgrades/tail_split.png` | 34 × 114 × 1613 | pouzdro 0.35×1.1×4.2 + svítivá část 0.4×0.35×3.8 u (y 11.6/11.75, z ±6.2 ·w), sklon ±0.08; brzdový bod 0.4×0.7 |
| Zadní světla kulatá | `design/upgrades/tail_round.png` | 29 × 198 × 1740 | 4× válec r0.95 u, délka 0.3, y 11.4, z ±5.4 a ±8 (·w) |
| Zadní světla svislá | `design/upgrades/tail_vertical.png` | 34 × 354 × 1818 | pouzdro 0.35×3.4×1.5 u + svítivá 0.4×3×0.9 u (y 10.8, z ±8.6·w) |
| Koncovky výfuku + difuzor | `design/upgrades/exhaust.png` | 87 × 87 × 1026 | koncovky r0.42 u délka 0.9 u (měřítko 0.7) y 4.35, x -22.6, z ±5.4 (nebo ±4.6/±6.2 s křídlem); difuzor = parts |
| SPZ (přední/zadní) | `design/upgrades/plate.png` | 4509 × 359 × 505 | deska 5.2×1.15 u; zadní x -23.15 y 5.6, přední x 23.2 y 3.3 |
| Sání plástve (intake_honeycomb) | `design/upgrades/intake.png` | 19 × 161 × 1886 | 3 sací otvory: střed (z 0, š 8, v 1.3, y 3.7), boky (z ±8.2, š 3, v 1.2, y 4, otočení 0.35 rad); parts/intake_ |

Další volby tuning-menu (`SAVE.tune[id]`): `wing`, `low` (snížení 0.8·zs), `tint`, `armor` (pancíř, šířka ×1.04), `nos`, `eng`, `gbx`, `turbo`, `aero`, `zkit`, `grill` (none/front/both), `rims` (stock/five/mesh/deep/turbine/split/te/multi – `public/models/parts/rim_*.glb`, jednotkový poloměr 0.95 u), `hl` (stock/led/angel/eye/slim), `tl`, `cal` (barva třmenů), `roof`/`hood`/`mir` (barva dílu), `pat`/`graf` (polepy), `spz` (SPZ text), `sw` (volant).

