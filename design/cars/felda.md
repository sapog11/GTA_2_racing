# ТЗ: Škodovka Felda Turbo (`felda`)

> Живой документ. Любое новое число или изменение — дописывать сюда и добавлять строку в «История». Листы деталей: `design/blueprints/felda_parts/`, замер: `tools/blueprint.html?id=felda&an=1` (глубина) и `&col=side|front|rear` (текстура), генерация листов: `tools/parts.html`.
> **Чистый чертёж:** `design/blueprints/felda_clean.png` (контуры из GLB + замкнутые детали, сетка 50/100 мм) и 3D-таблица деталей `design/cars/felda_parts.json` (x/y/глубина, контуры в мм, флаг `confirmed`). Генератор: `tools/clean/clean_sheet.py`.

**Прототип:** Škoda Felicia. Размеры в таблице «прототип» – orientační (ověřit).

## A. Automaticky změřeno z modelu `public/models/cars/ai/felda.glb` (hloubkové mapy + textura, ±10–20 mm)

Souřadnice: **z = vzdálenost od předního konce (mm), výška od země, x od osy auta** (u bokorysu v listech je předek vpravo).

| veličina | model | prototyp (Škoda Felicia) |
|---|---|---|
| délka | 3855 | 3855 |
| šířka se zrcátky | 1927 | 1635 (bez zrcátek) |
| šířka karoserie bez zrcátek (max, y<850) | 1712 | 1635 |
| výška | 1497 | 1415 |
| rozvor | 2450 (prototyp); model: osy kol viz níže | 2450 |
| kolej | – | 1385 / 1400 |
| pneu / disky | viz kolo | 165/70 R13 … 185/60 R14 / 5J ×13/14, 4×100 |

**Kolo (model):** poloměr pneu 316 mm, šířka 205 mm, poloměr disku 194 mm; osy (z od předku, výška): [[757, 318], [759, 317], [3147, 335], [3145, 336]]

### Úhly a rozdělení horní linie (osa auta)

| díl | z od–do | výška od–do | délka po ploše | úhel | šířka (začátek → konec, max) | vzepětí ±300 / ±500 |
|---|---|---|---|---|---|---|
| Kapota | 250–950 | 872→1006 | 666 | 11.7° | 1492 → 1527 (max 1527) | 7.4 / 29.9 |
| Čelní sklo (plocha po ose) | 950–1700 | 1020→1433 | 786 | 32.4° | 1514 → 967 (max 1514) | 18.3 / 52.9 |
| Střecha | 1700–3150 | 1454→1472 | 1403 | 0.7° | 1173 → 1168 (max 1181) | 7.1 / 27.1 |
| Zadní sklo (plocha po ose) | 3150–3750 | 1464→981 | 787 | -38.8° | 1165 → 979 (max 1392) | 13.6 / 40.2 |

Vrchol střechy: z=2600, výška 1497. Čelní sklo začíná z=950, končí z=1700; zadní sklo z=3150–3750.

### Boční okna (z textury, obrys v listech `7x_okno_boc`)

| okno | z od–do | výška od–do | šířka × výška |
|---|---|---|---|
| 1 | 1248–2183 | 938–1412 | 935 × 474 |
| 2 | 2206–2977 | 968–1414 | 771 × 446 |
| 3 | 2873–3352 | 989–1427 | 479 × 438 |

### Čelní / zadní sklo, světla, zrcátka (pohled zepředu/zezadu; x od osy)

| prvek | x od–do | výška od–do | šířka × výška |
|---|---|---|---|
| čelní sklo | -716…710 | 1016–1442 | 1426 × 426 |
| zadní sklo | -671…672 | 1030–1437 | 1343 × 407 |
| přední světlo (jedno) | 386…668 | 647–771 | 282 × 124 |
| zadní světlo (jedno) | 673…794 | 730–978 | 121 × 248 |

### Nárazníky

- přední: výška do 725 mm, šířka 1675 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 12, '500': 33, '700': 82}
- zadní: výška do 620 mm, šířka 1675 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 4, '500': 17, '700': 45}

### Šířka karoserie podél délky (polovina, bez zrcátek, mm)
z200:786, z400:817, z600:827, z800:838, z1000:837, z1200:835, z1400:838, z1600:843, z1800:844, z2000:845, z2200:845, z2400:845, z2600:844, z2800:844, z3000:853, z3200:856, z3400:849, z3600:827, z3800:744

### Náklon bočnice (polovina šířky v rovině vrcholu střechy: výška → polovina šířky)
300:770, 400:794, 500:826, 600:842, 700:835, 800:838, 900:822, 1000:754, 1100:725, 1200:685, 1300:632, 1400:593

### Konvexnost čel (z od nejvyššího bodu středu, mm)
{'front': {450: {0: 0, 300: 22, 500: 46, 700: 98}, 550: {0: 0, 300: 12, 500: 35, 700: 80}}, 'rear': {450: {0: 0, 300: 4, 500: 17, 700: 46}, 550: {0: 0, 300: 4, 500: 16, 700: 41}}}

## B. Listy dílů (`design/blueprints/felda_parts/`)

| list | díl | ks | rozměr (š × v, mm) | poznámka |
|---|---|---|---|---|
| 04_kapota | Kapota | 1× | 666 × 1528 | rozvinutý půdorys po ploše: délka 666 mm, šířka 1492→1527 mm (max 1527), sklon 11.7°, vzepětí 7.4/29.9 mm (±300/±500);  |
| 05_celni_sklo_plocha | Čelní sklo (plocha po ose) | 1× | 786 × 1514 | rozvinutý půdorys po ploše: délka 786 mm, šířka 1514→967 mm (max 1514), sklon 32.4°, vzepětí 18.3/52.9 mm (±300/±500);  |
| 06_strecha | Střecha | 1× | 1403 × 1180 | rozvinutý půdorys po ploše: délka 1403 mm, šířka 1173→1168 mm (max 1181), sklon 0.7°, vzepětí 7.1/27.1 mm (±300/±500);  |
| 07_zadni_sklo_plocha | Zadní sklo (plocha po ose) | 1× | 787 × 1392 | rozvinutý půdorys po ploše: délka 787 mm, šířka 1165→979 mm (max 1392), sklon -38.8°, vzepětí 13.6/40.2 mm (±300/±500);  |
| 30_celni_sklo | Čelní sklo (pohled zepředu) | 1× | 1426 × 426 | průmět: šířka 1426 mm (dole/nahoře viz obrys), výška 1016–1442 mm |
| 31_zadni_sklo | Zadní sklo (pohled zezadu) | 1× | 1343 × 407 | průmět: šířka 1343 mm (dole/nahoře viz obrys), výška 1030–1437 mm |
| 40_svetlo_predni | Přední světlo (pár L+P, souměrně) | 2× | 1336 × 124 | jedno: 282 × 124 mm, x 386…668 od osy, výška 647–771 mm (z textury) |
| 42_svetlo_zadni | Zadní světlo (pár L+P, souměrně) | 2× | 1588 × 248 | jedno: 121 × 248 mm, x 673…794 od osy, výška 730–978 mm (z textury) |
| 50_kolo | Kolo (pneu + disk) | 4× | 632 × 632 | pneu r 316 mm, šířka 205 mm, disk r 194 mm, náboj r 63 mm; osy od předku: z 757/v 318, z 759/v 317, z 3147/v 335, z 3145/v 336 |
| 60_naraznik_predni | Přední nárazník | 1× | 1674 × 550 | výška 150–725 mm, vypouklost v půdorysu (výška 500): ±300 mm: 12, ±500 mm: 33, ±700 mm: 82 |
| 61_naraznik_zadni | Zadní nárazník | 1× | 1674 × 425 | výška 150–620 mm, vypouklost v půdorysu (výška 500): ±300 mm: 4, ±500 mm: 17, ±700 mm: 45 |
| 71_okno_boc | Boční okno 1 (z textury) | 2× | 935 × 474 | poloha od předku: z 1248–2183 mm, výška 938–1412 mm; obrys z textury modelu |
| 72_okno_boc | Boční okno 2 (z textury) | 2× | 771 × 446 | poloha od předku: z 2206–2977 mm, výška 968–1414 mm; obrys z textury modelu |
| 73_okno_boc | Boční okno 3 (z textury) | 2× | 479 × 438 | poloha od předku: z 2873–3352 mm, výška 989–1427 mm; obrys z textury modelu |
| 74_dvere | Dveře 1 (odvozeno z okna) | 2× | 935 × 1082 | obrys okna + spodní hrana 330 mm (práh); hrany dveří odvozené, švy v textuře nejsou |
| 75_dvere | Dveře 2 (odvozeno z okna) | 2× | 771 × 1084 | obrys okna + spodní hrana 330 mm (práh); hrany dveří odvozené, švy v textuře nejsou |

## G. План детализации решёток и мелких деталей (заранее, как у Golfík)

Golfík: решётки/габариты вносит другая сессия (не дублировать). Для этой машины заранее подготовлен список; **числа вписать в таблицу ниже по мере замера** (по тому же методу: `tools/blueprint.html?id=felda&solo=front|rear|side` + `&col=` для текстуры, `tools/parts.html` для листа).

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
Листы: `design/blueprints/felda_parts/80…87_*.png`. Пары симметричны относительно x=0 (кроме выхлопа).

| деталь | размеры (мм) | положение | лист |
|---|---|---|---|
| верхняя решётка | трапеция 813 (верх) / 731 (низ) × 150; 2 ряда щелей по ~34 мм | y 626–777; щели y 656–689 и 710–745; перегородки x −267/−123/0/+124/+260 | 80 |
| фары (пара) | 352 × 137 каждая (прямоугольные) | x 413…765, y 640–777; база между внутр. краями 826 | 81 |
| нижний забор воздуха | 882 × 95 | y 346–441, x −444…+438; перегородки x −288/−134/0/+131/+278 | 82 |
| гнездо номера спереди | 559 × 136 | x −281…+278, y 441–577 | 82 |
| выхлоп | 1 труба: кожух Ø184, трубка Ø90 | x −337 (вид сзади слева), y 302 | 83 |
| зеркала | 180 × 140 | x 784…964 от оси (ширина с зеркалами 1927), y 968–1108; в профиле z 1315–1487 | 84 |
| ручки дверей | перед. 175 × 45, зад. 173 × 45 | перед. z 1914–2089, y 798–889; зад. z 2832–3005, y 809–900 | 85 |
| задний фонарь | 160 × 307 (вертикальный) | z 3623–3782 от переда, y 673–980 | 86 |
| боковой указатель | 70 × 38 | z 1003–1073, y 732–770 | 87 |
| колёса | r 320; центры: перед z 760 от переда, зад z 3157; база по модели ≈2398 (прототип 2450) | ось y 320 | – |
| порог | y 230–377 | вдоль дверей | – |
| ширина по фасаду | кузов ≈1686 (прототип 1635); с зеркалами 1927 | | – |
| верх бампера сзади | y 650–670 (шов), низ 340–367 | | – |
| люк багажника (ручка) | 502 мм, y ≈710–860 | x ±250 | – |

<!-- G-AUTO -->
### Автозамер деталей (g_fill.py; ±15 мм; из текстуры + карты глубины)

**Элементы, видимые спереди** (не окрашенные в цвет кузова; пара = левая+правая, симметрия проверена по оси x):

| # | x от–до | высота от–до | ширина × высота | пара | база между (внутр. края) | отступ от земли |
|---|---|---|---|---|---|---|
| 1 | -660…-438 | 753–778 | 222 × 25 | – |  | 753 |
| 2 | 681…772 | 637–775 | 91 × 138 | да | 1362 | 637 |
| 3 | 386…668 | 647–771 | 282 × 124 | – |  | 647 |
| 4 | -670…-387 | 644–691 | 283 × 47 | – |  | 644 |

**Элементы, видимые сзади** (не окрашенные в цвет кузова; пара = левая+правая, симметрия проверена по оси x):

| # | x от–до | высота от–до | ширина × высота | пара | база между (внутр. края) | отступ от земли |
|---|---|---|---|---|---|---|
| 1 | 787…936 | 971–1101 | 149 × 130 | да | 1574 | 971 |
| 2 | 673…794 | 730–978 | 121 × 248 | да | 1346 | 730 |
| 3 | -28…27 | 934–966 | 55 × 32 | – |  | 934 |

**Карта глубины фасада** (мм от крайней точки носа/кормы вглубь; ноль = самая выступающая точка; чем больше число — тем глубже; строка = высота, столбец = смещение от оси): передняя часть

| výška od země mm | x=0 | x=200 | x=400 | x=600 | x=800 |
|---|---|---|---|---|---|
| 250 | 589 | 590 | 619 | 677 | 502 |
| 300 | 55 | 61 | 82 | 120 | 497 |
| 350 | 122 | 128 | 99 | 123 | 499 |
| 400 | 109 | 115 | 138 | 112 | 507 |
| 450 | 4 | 4 | 36 | 67 | 532 |
| 500 | 4 | 4 | 25 | 56 | 387 |
| 550 | 3 | 4 | 25 | 56 | 362 |
| 600 | 13 | 22 | 42 | 72 | 351 |
| 650 | 56 | 65 | 94 | 128 | 515 |
| 700 | 76 | 86 | 118 | 152 | 572 |
| 750 | 106 | 114 | 144 | 179 | 717 |
| 800 | 144 | 151 | 172 | 210 | 867 |
| 850 | 240 | 250 | 282 | 342 | 1087 |
| 900 | 385 | 399 | 437 | 543 | 1576 |
| 950 | 585 | 604 | 652 | 789 | – |

задняя часть:

| výška od země mm | x=0 | x=200 | x=400 | x=600 | x=800 |
|---|---|---|---|---|---|
| 250 | 644 | 2773 | 585 | 614 | 438 |
| 300 | 644 | 654 | 659 | 656 | 430 |
| 350 | 416 | 414 | 412 | 667 | 434 |
| 400 | 39 | 41 | 50 | 70 | 442 |
| 450 | 31 | 33 | 44 | 60 | 366 |
| 500 | 11 | 13 | 20 | 39 | 275 |
| 550 | 1 | 1 | 10 | 28 | 182 |
| 600 | 0 | 2 | 11 | 28 | 151 |
| 650 | 4 | 7 | 15 | 31 | 196 |
| 700 | 60 | 61 | 72 | 94 | 432 |
| 750 | 90 | 92 | 74 | 96 | 434 |
| 800 | 99 | 101 | 79 | 103 | 454 |
| 850 | 110 | 112 | 85 | 110 | 490 |
| 900 | 75 | 81 | 95 | 122 | 618 |
| 950 | 93 | 98 | 114 | 141 | – |

Разница значений между соседними строками/столбцами = выпуклость/утопленность решёток, бампера, капота (по ней видно «заглубление верхней решётки относительно бампера»).

## Открытые вопросы
- [x] Интерьер: стиль приборки **old** (Figma-арт `public/art/cockpit/old.webp`) – чертёж `design/cars/interior/palubka_old.png`, зоны в мм в `design/cars/interior/README.md`; 3D-узлы салона – `koncept_z_platform.md`.
- [ ] Швы дверей/капота/багажника – из текстуры не видны (после разбиения в Blender).
- [ ] Интерьер и задняя часть – не измерены (только прототип по таблице).
- [ ] Сверить лист «светлá» с видом в игре.

## История
| дата | что изменено |
|---|---|
| 2026-12-13 | Полный автозамер: размеры, углы, выпуклости, окна/фонари из текстуры, листы деталей |

<!-- UPGRADES -->
## F. Modernizace / tuning (design/upgrades/*.png, katalog `design/upgrades/kits.json`)

Platforma Koncept Z: hra staví toto auto na modelu Koncept Z a škáluje ho (`R3.ZB.felda`): **w = 0.95**, **sx = 0.85**, **sy = 1.15**, třída `hatch`. Přepočet: 1 u (jednotka kitu) = **83.8 mm** podélně, **113.4 mm** svisle, **93.7 mm** příčně (délka auta 3855 mm / 46; výška × sy/sx; šířka × w/sx).

Základní výbava (stock): kit = ['rally', 'flaps'], přední světla `stock`, zadní světla `vertical`.

| modernizace | list | rozměr na tomto autě (d × v × š, mm) | poznámka |
|---|---|---|---|
| Křídlo GT (wing) | `design/upgrades/wing.png` | 442 × 443 × 1364 | profil: Bézier, tětiva 4.6 u (×0.85 skupina), rozpětí 19.6 u (×0.72·w), úhel -0.1 rad, druhý prvek -0.32 rad;  |
| Ducktail (zadní lipa) | `design/upgrades/duck.png` | 171 × 91 × 1499 | plochý box 2×0.45×16 u, sklon -0.18 rad |
| Prahy (boční lišty) | `design/upgrades/skirts.png` | 1508 × 68 × 2192 | 2× carbon 18×0.6×0.5 u |
| Sání na kapotě (scoop) | `design/upgrades/scoop.png` | 438 × 159 × 562 | lakovaný box 5×1.1×6 u, sklon -0.06; carbon čelo 0.4×0.8×5 |
| Zástěrky (blatníky) (stock) | `design/upgrades/flaps.png` | 34 × 408 × 2192 | 2× 0.4×3.6×3.4 u za zadními koly |
| Kompresor na kapotě (blower) | `design/upgrades/blower.png` | 545 × 658 × 506 | základna 6.5×1.4×5.4, blok 5.6×2.4×4.2, 5 žeber, chrom. sání r1.3/1.5 u v. 2.2, víčko r1.55 v. 0.4 |
| Boční výfuky (pipes) | `design/upgrades/pipes.png` | 1006 × 113 × 2267 | 2× válec r0.5 u, délka 12 u, chrom |
| Rally lišta se světly (stock) | `design/upgrades/rally.png` | 210 × 283 × 1218 | lišta 2×1×13 u + 4 světla 0.6×1.8×2.2 u (x .2, y 15.4, z ±1.5/±4.5), emisivní |
| Střešní nosiče (rails) | `design/upgrades/rails.png` | 1341 × 50 × 1096 | 2× 16×0.45×0.5 u |
| Žebřík na střeše | `design/upgrades/ladder.png` | 1232 × 34 × 1030 | 5 příček 0.3×0.3×11 u, rozteč 3.6 u |
| Pancíř (armor) | `design/upgrades/armor.png` | 3939 × 499 × 2308 | boční pláty 3× 7.4×3.4×0.45 u (x -9,-1,7; y 6.2; z ±12.1), nýty r0.18 u po 2.2 u, čelní/zadní pláty 0.5×2.6×20 |
| Přední rám / bull bar (grill=front) | `design/upgrades/grill_front.png` | 59 × 635 × 1873 | 2 vodorovné trubky r0.35 u délka 20 u (y 6.8 a 4, x 23.6), 4 svislé délka 5.6 u (z ±3, ±9.5, y 5.4), 2 šikmé d |
| Zadní mřížka (grill=both) | `design/upgrades/grill_rear.png` | 77 × 222 × 1405 | 6 lamel 0.25×0.25×15 u (y 12.9+0.3i, sklon 0.35 rad) + 4 svislé 0.25×2×0.25 u |
| Zadní světelná lišta (tl=bar) | `design/upgrades/tail_bar.png` | 17 × 20 × 1639 | emisivní 0.2×0.18×17.5 u, y 12.4 |
| Zadní světla split | `design/upgrades/tail_split.png` | 29 × 125 × 1555 | pouzdro 0.35×1.1×4.2 + svítivá část 0.4×0.35×3.8 u (y 11.6/11.75, z ±6.2 ·w), sklon ±0.08; brzdový bod 0.4×0.7 |
| Zadní světla kulatá | `design/upgrades/tail_round.png` | 25 × 215 × 1677 | 4× válec r0.95 u, délka 0.3, y 11.4, z ±5.4 a ±8 (·w) |
| Zadní světla svislá (stock) | `design/upgrades/tail_vertical.png` | 29 × 386 × 1752 | pouzdro 0.35×3.4×1.5 u + svítivá 0.4×3×0.9 u (y 10.8, z ±8.6·w) |
| Koncovky výfuku + difuzor | `design/upgrades/exhaust.png` | 75 × 95 × 989 | koncovky r0.42 u délka 0.9 u (měřítko 0.7) y 4.35, x -22.6, z ±5.4 (nebo ±4.6/±6.2 s křídlem); difuzor = parts |
| SPZ (přední/zadní) | `design/upgrades/plate.png` | 3888 × 391 × 487 | deska 5.2×1.15 u; zadní x -23.15 y 5.6, přední x 23.2 y 3.3 |
| Sání plástve (intake_honeycomb) | `design/upgrades/intake.png` | 17 × 176 × 1817 | 3 sací otvory: střed (z 0, š 8, v 1.3, y 3.7), boky (z ±8.2, š 3, v 1.2, y 4, otočení 0.35 rad); parts/intake_ |

Další volby tuning-menu (`SAVE.tune[id]`): `wing`, `low` (snížení 0.8·zs), `tint`, `armor` (pancíř, šířka ×1.04), `nos`, `eng`, `gbx`, `turbo`, `aero`, `zkit`, `grill` (none/front/both), `rims` (stock/five/mesh/deep/turbine/split/te/multi – `public/models/parts/rim_*.glb`, jednotkový poloměr 0.95 u), `hl` (stock/led/angel/eye/slim), `tl`, `cal` (barva třmenů), `roof`/`hood`/`mir` (barva dílu), `pat`/`graf` (polepy), `spz` (SPZ text), `sw` (volant).


## REALISM-MANUAL v2 (замер по чек-листу реализма, 13.12.2026; линейка = старый GLB, ±15–20 мм)

Лист: `design/blueprints/felda_realism.png`; данные: `design/cars/realism/felda.json` (бок: x = z от носа, зад: x от оси, y от земли, мм).

| вид | элемент | координаты (мм) |
|---|---|---|
| бок | zasklení z1259…3349 y957…1414 (rohy R≈60) | x 1259…3349, y 957…1414 (2090 × 457) |
| бок | přední dveře okno | x 1259…2165, y 957…1414 (906 × 457) |
| бок | zadní dveře okno | x 2201…3060, y 957…1414 (859 × 457) |
| бок | zadní světlo ze strany ~150×243 | x 3590…3739, y 733…976 (149 × 243) |
| бок | zrcátko 177×133×~150 | x 1269…1483, y 972…1106 (214 × 134) |
| бок | kryt kola Ø382 | центр (3157,316), Ø 382 |
| бок | pneu Ø606 | центр (3157,316), Ø 606 |
| бок | přední | центр (761,316), Ø 382 |
| зад | zadní světlo 116×241 | x -795…-679, y 733…974 (116 × 241) |
| зад | SPZ nika 462×133 | x -231…231, y 723…856 (462 × 133) |
| зад | zadní sklo spodek 1350 / vršek 1130, výška 384, rohy R≈40 | полигон (-673,1036); (676,1036); (565,1420); (-565,1420) |

- Профиль: B-стойка (шов передней/задней двери) на z≈2165–2201, задняя дверь до z≈3060; углы окон R≈60 (передняя дверь), задне-нижний угол задней четверти скошен.
- Колёса: стальной диск с колпаком Ø≈382, 12 отверстий, 4 болта; шина Ø≈606 (cars.py wr=316 → Ø632: расхождение ≈4 %).
- Зеркало (ручной замер): 177×133 мм, глубина ≈150; авто-замер ошибочен (захватывал кузов).
- Выхлоп: не виден на виде сзади (чёрный низ) – нужен вид снизу, НЕ замерен.
- Фонари вертикальные, тонкие; заходят на боковину ≈150 мм.