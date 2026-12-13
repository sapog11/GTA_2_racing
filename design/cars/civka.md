# ТЗ: Civka (Drago) (`civka`)

> Живой документ. Любое новое число или изменение — дописывать сюда и добавлять строку в «История». Листы деталей: `design/blueprints/civka_parts/`, общий лист `design/blueprints/civka.png`, замер: `tools/blueprint.html?id=civka&an=1` (глубина) и `&col=side|front|rear` (текстура), листы: `tools/parts.html`.
> **Чистый чертёж:** `design/blueprints/civka_clean.png` (контуры из GLB + замкнутые детали, сетка 50/100 мм) и 3D-таблица деталей `design/cars/civka_parts.json` (x/y/глубина, контуры в мм, флаг `confirmed`). Генератор: `tools/clean/clean_sheet.py`.

**Прототип:** kompaktní japonský hatchback ~2001 (Honda Civic EK/EP, orientačně). Размеры прототипа **orientační** (ověřit).

## A. Automaticky změřeno z modelu `public/models/cars/ai/civka.glb` (hloubkové mapy + textura, ±10–20 mm)

Souřadnice: **z = vzdálenost od předního konce (mm), výška od země, x od osy auta** (u bokorysu v listech je předek vpravo).

| veličina | model | prototyp (kompaktní japonský hatchback ~2001 (Honda Civic EK/EP, orientačně)) |
|---|---|---|
| délka | 4000 | 4000 |
| šířka se zrcátky | 1878 | 1700 (bez zrcátek) |
| šířka karoserie bez zrcátek (max, y<850) | 1736 | 1700 |
| výška | 1324 | 1380 |
| rozvor | 2620 (prototyp); model: osy kol viz níže | 2620 |
| kolej | – | – |
| pneu / disky | viz kolo | 195/55 R15 / 6J ×15, 4×100 |

**Kolo (model):** poloměr pneu 336 mm, šířka 277 mm, poloměr disku 222 mm; osy (z od předku, výška): [[834, 336], [837, 336], [3226, 333], [3228, 334]]

### Úhly a rozdělení horní linie (osa auta)

| díl | z od–do | výška od–do | délka po ploše | úhel | šířka (začátek → konec, max) | vzepětí ±300 / ±500 |
|---|---|---|---|---|---|---|
| Kapota | 250–1150 | 708→874 | 871 | 11.0° | 1324 → 1526 (max 1526) | 8.2 / 30.1 |
| Čelní sklo (plocha po ose) | 1150–1950 | 889→1268 | 849 | 26.8° | 1489 → 1142 (max 1489) | 15.5 / 48.5 |
| Střecha | 1950–3550 | 1278→1287 | 1505 | 0.4° | 1152 → 1040 (max 1152) | 7.5 / 25.5 |
| Zadní sklo (plocha po ose) | 3550–3850 | 1286→991 | 417 | -49.8° | 1021 → 1009 (max 1021) | 24.4 / 80.7 |

Vrchol střechy: z=2650, výška 1323. Čelní sklo začíná z=1150, končí z=1950; zadní sklo z=3550–3850.

### Boční okna (z textury, obrys v listech `7x_okno_boc`)

| okno | z od–do | výška od–do | šířka × výška |
|---|---|---|---|

### Čelní / zadní sklo, světla, zrcátka (pohled zepředu/zezadu; x od osy)

| prvek | x od–do | výška od–do | šířka × výška |
|---|---|---|---|
| přední světlo (jedno) | -699…-387 | 564–651 | 312 × 87 |
| zadní světlo (jedno) | -160…158 | 717–803 | 318 × 86 |

### Nárazníky

- přední: výška do 575 mm, šířka 1700 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 29, '500': 69, '700': 152}
- zadní: výška do 620 mm, šířka 1725 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 7, '500': 28, '700': 88}

### Šířka karoserie podél délky (polovina, bez zrcátek, mm)
z200:756, z400:830, z600:858, z800:858, z1000:861, z1200:847, z1400:850, z1600:852, z1800:853, z2000:854, z2200:854, z2400:854, z2600:855, z2800:854, z3000:862, z3200:868, z3400:864, z3600:851, z3800:791, z4000:30

### Náklon bočnice (polovina šířky v rovině vrcholu střechy: výška → polovina šířky)
200:775, 300:788, 400:827, 500:855, 600:842, 700:835, 800:807, 900:724, 1000:688, 1100:650, 1200:590, 1300:497

### Konvexnost čel (z od nejvyššího bodu středu, mm)
{'front': {450: {0: 0, 300: 26, 500: 65, 700: 147}, 550: {0: 0, 300: 19, 500: 85, 700: 176}}, 'rear': {450: {0: 0, 300: 8, 500: 30, 700: 92}, 550: {0: 0, 300: 7, 500: 29, 700: 89}}}

## B. Listy dílů (`design/blueprints/civka_parts/`)

| list | díl | ks | rozměr (š × v, mm) | poznámka |
|---|---|---|---|---|
| 04_kapota | Kapota | 1× | 871 × 1526 | rozvinutý půdorys po ploše: délka 871 mm, šířka 1324→1526 mm (max 1526), sklon 11.0°, vzepětí 8.2/30.1 mm (±300/±500);  |
| 05_celni_sklo_plocha | Čelní sklo (plocha po ose) | 1× | 849 × 1490 | rozvinutý půdorys po ploše: délka 849 mm, šířka 1489→1142 mm (max 1489), sklon 26.8°, vzepětí 15.5/48.5 mm (±300/±500);  |
| 06_strecha | Střecha | 1× | 1505 × 1152 | rozvinutý půdorys po ploše: délka 1505 mm, šířka 1152→1040 mm (max 1152), sklon 0.4°, vzepětí 7.5/25.5 mm (±300/±500);  |
| 07_zadni_sklo_plocha | Zadní sklo (plocha po ose) | 1× | 417 × 1022 | rozvinutý půdorys po ploše: délka 417 mm, šířka 1021→1009 mm (max 1021), sklon -49.8°, vzepětí 24.4/80.7 mm (±300/±500);  |
| 40_svetlo_predni | Přední světlo (pár L+P, souměrně) | 2× | 1398 × 87 | jedno: 312 × 87 mm, x -699…-387 od osy, výška 564–651 mm (z textury) |
| 42_svetlo_zadni | Zadní světlo (pár L+P, souměrně) | 2× | 320 × 86 | jedno: 318 × 86 mm, x -160…158 od osy, výška 717–803 mm (z textury) |
| 50_kolo | Kolo (pneu + disk) | 4× | 672 × 672 | pneu r 336 mm, šířka 277 mm, disk r 222 mm, náboj r 67 mm; osy od předku: z 834/v 336, z 837/v 336, z 3226/v 333, z 3228/v 334 |
| 60_naraznik_predni | Přední nárazník | 1× | 1700 × 425 | výška 150–575 mm, vypouklost v půdorysu (výška 500): ±300 mm: 29, ±500 mm: 69, ±700 mm: 152 |
| 61_naraznik_zadni | Zadní nárazník | 1× | 1725 × 450 | výška 150–620 mm, vypouklost v půdorysu (výška 500): ±300 mm: 7, ±500 mm: 28, ±700 mm: 88 |
## G. План детализации решёток и мелких деталей (заранее, как у Golfík)

Golfík: решётки/габариты вносит другая сессия (не дублировать). Для этой машины заранее подготовлен список; **числа вписать в таблицу ниже по мере замера** (по тому же методу: `tools/blueprint.html?id=civka&solo=front|rear|side` + `&col=` для текстуры, `tools/parts.html` для листа).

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
Листы: `design/blueprints/civka_parts/80…87_*.png`. Пары симметричны относительно x=0 (кроме 84, 85, 87).

| деталь | размеры (мм) | положение | лист |
|---|---|---|---|
| нижняя решётка | ≈ 859 × 168, 3 горизонтальные ламели, 5 вертикальных перегородок | x −434…+425, y 259–427; перегородки ≈ x −300/−150/−10/+130/+270 | 80 |
| гнездо номера спереди | 333 × 180, вырез заходит выше решётки | x −168…+165, y 348–528 | 80 |
| фары (пара) | ≈ 353 × 142 | x 427…780, y 522–664 | 81 |
| боковые забор воздуха/ПТФ | ≈ 274 × 115, 3–4 ламели | x 440…714, y 312–427 | 82 |
| зеркала | 194 × 132 | x 745…939, y 843–975 (ширина с зеркалами 1878); в профиле z 1473–1709 | 83 |
| задние круглые пары (2+2) | Ø≈ 80 | x −474/−396/+400/+477, y 269 | 84 |
| задняя ниша (ручка/номер) | 315 × 85 | x −156…+159, y 717–802 | 85 |
| задний стеклоочиститель | 457 × 39 | x −415…+42, y 936–975 | 85 |
| спойлер на крыше | ширина ≈ 1083, длина ≈ 230 | y 1195–1300, z 351–582 от зада | 86 |
| ручка двери | 153 × 35 | z 2345–2498 от переда, y ≈ 735 | 87 |
| задний фонарь (профиль) | 270 × 118 | z 87–358 от зада, y 676–794 | 87 |
| боковой выдув спереди | 60 × 100 | z 106–165, y 323–429 | 87 |
| колёса | r ≈ 318–336; центры: перед z ≈ 830, зад z ≈ 3241; база по модели ≈ 2400 (прототип 2620) | ось y ≈ 320 | – |
| ширина кузова | ≈ 1716 по фасаду (прототип 1700); с зеркалами 1878 | | – |

<!-- G-AUTO -->
### Автозамер деталей (g_fill.py; ±15 мм; из текстуры + карты глубины)

**Элементы, видимые спереди** (не окрашенные в цвет кузова; пара = левая+правая, симметрия проверена по оси x):

| # | x от–до | высота от–до | ширина × высота | пара | база между (внутр. края) | отступ от земли |
|---|---|---|---|---|---|---|
| 1 | 696…790 | 547–664 | 94 × 117 | да | 1392 | 547 |
| 2 | 392…696 | 588–661 | 304 × 73 | да | 784 | 588 |
| 3 | 386…693 | 563–585 | 307 × 22 | – |  | 563 |
| 4 | -167…164 | 360–528 | 331 × 168 | – |  | 360 |

**Элементы, видимые сзади** (не окрашенные в цвет кузова; пара = левая+правая, симметрия проверена по оси x):

| # | x от–до | высота от–до | ширина × высота | пара | база между (внутр. края) | отступ от земли |
|---|---|---|---|---|---|---|
| 1 | -160…158 | 717–803 | 318 × 86 | – |  | 717 |
| 2 | 678…786 | 686–802 | 108 × 116 | да | 1356 | 686 |
| 3 | 444…522 | 729–796 | 78 × 67 | – |  | 729 |

**Карта глубины фасада** (мм от крайней точки носа/кормы вглубь; ноль = самая выступающая точка; чем больше число — тем глубже; строка = высота, столбец = смещение от оси): передняя часть

| výška od země mm | x=0 | x=200 | x=400 | x=600 | x=800 |
|---|---|---|---|---|---|
| 250 | 18 | 28 | 57 | 123 | 343 |
| 300 | 123 | 130 | 61 | 131 | 372 |
| 350 | 1 | 124 | 59 | 174 | 349 |
| 400 | 0 | 118 | 141 | 168 | 331 |
| 450 | 0 | 18 | 43 | 103 | 335 |
| 500 | 0 | 21 | 46 | 107 | 358 |
| 550 | 87 | 96 | 152 | 213 | 493 |
| 600 | 140 | 148 | 173 | 230 | 542 |
| 650 | 201 | 208 | 235 | 274 | 607 |
| 700 | 285 | 297 | 342 | 377 | 746 |
| 750 | 412 | 428 | 482 | 544 | 1212 |
| 800 | 600 | 620 | 679 | 801 | – |
| 850 | 882 | 907 | 981 | 1143 | 1560 |
| 900 | 1175 | 1236 | 1243 | 1372 | 1527 |
| 950 | 1317 | 1332 | 1374 | 1458 | 1557 |

задняя часть:

| výška od země mm | x=0 | x=200 | x=400 | x=600 | x=800 |
|---|---|---|---|---|---|
| 250 | 534 | 632 | 176 | 1083 | 453 |
| 300 | 95 | 101 | 70 | 141 | 370 |
| 350 | 68 | 73 | 84 | 112 | 346 |
| 400 | 19 | 25 | 42 | 78 | 292 |
| 450 | 2 | 6 | 20 | 56 | 263 |
| 500 | 1 | 4 | 16 | 52 | 256 |
| 550 | 2 | 5 | 18 | 54 | 262 |
| 600 | 71 | 77 | 94 | 132 | 389 |
| 650 | 68 | 74 | 89 | 132 | 434 |
| 700 | 64 | 69 | 84 | 130 | 508 |
| 750 | 52 | 66 | 83 | 131 | 659 |
| 800 | 59 | 68 | 92 | 147 | – |
| 850 | 71 | 78 | 103 | 166 | 2339 |
| 900 | 100 | 117 | 148 | 220 | 2352 |
| 950 | 158 | 172 | 208 | 277 | 2352 |

Разница значений между соседними строками/столбцами = выпуклость/утопленность решёток, бампера, капота (по ней видно «заглубление верхней решётки относительно бампера»).

## Открытые вопросы
- [x] Интерьер: стиль приборки **old** (Figma-арт `public/art/cockpit/old.webp`) – чертёж `design/cars/interior/palubka_old.png`, зоны в мм в `design/cars/interior/README.md`; 3D-узлы салона – `koncept_z_platform.md`.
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

Platforma Koncept Z: hra staví toto auto na modelu Koncept Z a škáluje ho (`R3.ZB.civka`): **w = 0.95**, **sx = 0.86**, **sy = 1.17**, třída `hatch`. Přepočet: 1 u (jednotka kitu) = **87.0 mm** podélně, **118.3 mm** svisle, **96.1 mm** příčně (délka auta 4000 mm / 46; výška × sy/sx; šířka × w/sx).

Základní výbava (stock): kit = ['lip', 'duck'], přední světla `oval`, zadní světla `round`.

| modernizace | list | rozměr na tomto autě (d × v × š, mm) | poznámka |
|---|---|---|---|
| Křídlo GT (wing) | `design/upgrades/wing.png` | 459 × 463 × 1399 | profil: Bézier, tětiva 4.6 u (×0.85 skupina), rozpětí 19.6 u (×0.72·w), úhel -0.1 rad, druhý prvek -0.32 rad;  |
| Ducktail (zadní lipa) (stock) | `design/upgrades/duck.png` | 177 × 95 × 1537 | plochý box 2×0.45×16 u, sklon -0.18 rad |
| Prahy (boční lišty) | `design/upgrades/skirts.png` | 1565 × 71 × 2248 | 2× carbon 18×0.6×0.5 u |
| Sání na kapotě (scoop) | `design/upgrades/scoop.png` | 455 × 166 × 576 | lakovaný box 5×1.1×6 u, sklon -0.06; carbon čelo 0.4×0.8×5 |
| Zástěrky (blatníky) | `design/upgrades/flaps.png` | 35 × 426 × 2248 | 2× 0.4×3.6×3.4 u za zadními koly |
| Kompresor na kapotě (blower) | `design/upgrades/blower.png` | 565 × 686 × 519 | základna 6.5×1.4×5.4, blok 5.6×2.4×4.2, 5 žeber, chrom. sání r1.3/1.5 u v. 2.2, víčko r1.55 v. 0.4 |
| Boční výfuky (pipes) | `design/upgrades/pipes.png` | 1043 × 118 × 2325 | 2× válec r0.5 u, délka 12 u, chrom |
| Rally lišta se světly | `design/upgrades/rally.png` | 217 × 296 × 1249 | lišta 2×1×13 u + 4 světla 0.6×1.8×2.2 u (x .2, y 15.4, z ±1.5/±4.5), emisivní |
| Střešní nosiče (rails) | `design/upgrades/rails.png` | 1391 × 52 × 1124 | 2× 16×0.45×0.5 u |
| Žebřík na střeše | `design/upgrades/ladder.png` | 1278 × 35 × 1057 | 5 příček 0.3×0.3×11 u, rozteč 3.6 u |
| Pancíř (armor) | `design/upgrades/armor.png` | 4087 × 521 × 2367 | boční pláty 3× 7.4×3.4×0.45 u (x -9,-1,7; y 6.2; z ±12.1), nýty r0.18 u po 2.2 u, čelní/zadní pláty 0.5×2.6×20 |
| Přední rám / bull bar (grill=front) | `design/upgrades/grill_front.png` | 61 × 662 × 1921 | 2 vodorovné trubky r0.35 u délka 20 u (y 6.8 a 4, x 23.6), 4 svislé délka 5.6 u (z ±3, ±9.5, y 5.4), 2 šikmé d |
| Zadní mřížka (grill=both) | `design/upgrades/grill_rear.png` | 80 × 232 × 1441 | 6 lamel 0.25×0.25×15 u (y 12.9+0.3i, sklon 0.35 rad) + 4 svislé 0.25×2×0.25 u |
| Zadní světelná lišta (tl=bar) | `design/upgrades/tail_bar.png` | 17 × 21 × 1681 | emisivní 0.2×0.18×17.5 u, y 12.4 |
| Zadní světla split | `design/upgrades/tail_split.png` | 30 × 130 × 1595 | pouzdro 0.35×1.1×4.2 + svítivá část 0.4×0.35×3.8 u (y 11.6/11.75, z ±6.2 ·w), sklon ±0.08; brzdový bod 0.4×0.7 |
| Zadní světla kulatá (stock) | `design/upgrades/tail_round.png` | 26 × 225 × 1719 | 4× válec r0.95 u, délka 0.3, y 11.4, z ±5.4 a ±8 (·w) |
| Zadní světla svislá | `design/upgrades/tail_vertical.png` | 30 × 402 × 1796 | pouzdro 0.35×3.4×1.5 u + svítivá 0.4×3×0.9 u (y 10.8, z ±8.6·w) |
| Koncovky výfuku + difuzor | `design/upgrades/exhaust.png` | 78 × 99 × 1014 | koncovky r0.42 u délka 0.9 u (měřítko 0.7) y 4.35, x -22.6, z ±5.4 (nebo ±4.6/±6.2 s křídlem); difuzor = parts |
| SPZ (přední/zadní) | `design/upgrades/plate.png` | 4034 × 408 × 499 | deska 5.2×1.15 u; zadní x -23.15 y 5.6, přední x 23.2 y 3.3 |
| Sání plástve (intake_honeycomb) | `design/upgrades/intake.png` | 17 × 183 × 1863 | 3 sací otvory: střed (z 0, š 8, v 1.3, y 3.7), boky (z ±8.2, š 3, v 1.2, y 4, otočení 0.35 rad); parts/intake_ |

Další volby tuning-menu (`SAVE.tune[id]`): `wing`, `low` (snížení 0.8·zs), `tint`, `armor` (pancíř, šířka ×1.04), `nos`, `eng`, `gbx`, `turbo`, `aero`, `zkit`, `grill` (none/front/both), `rims` (stock/five/mesh/deep/turbine/split/te/multi – `public/models/parts/rim_*.glb`, jednotkový poloměr 0.95 u), `hl` (stock/led/angel/eye/slim), `tl`, `cal` (barva třmenů), `roof`/`hood`/`mir` (barva dílu), `pat`/`graf` (polepy), `spz` (SPZ text), `sw` (volant).

