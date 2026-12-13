# ТЗ: Toyda Supka (`supka`)

> Живой документ. Любое новое число или изменение — дописывать сюда и добавлять строку в «История». Листы деталей: `design/blueprints/supka_parts/`, замер: `tools/blueprint.html?id=supka&an=1` (глубина) и `&col=side|front|rear` (текстура), генерация листов: `tools/parts.html`.
> **Чистый чертёж:** `design/blueprints/supka_clean.png` (контуры из GLB + замкнутые детали, сетка 50/100 мм) и 3D-таблица деталей `design/cars/supka_parts.json` (x/y/глубина, контуры в мм, флаг `confirmed`). Генератор: `tools/clean/clean_sheet.py`.

**Прототип:** Toyota Supra A80. Размеры в таблице «прототип» – orientační (ověřit).

## A. Automaticky změřeno z modelu `public/models/cars/ai/supka.glb` (hloubkové mapy + textura, ±10–20 mm)

Souřadnice: **z = vzdálenost od předního konce (mm), výška od země, x od osy auta** (u bokorysu v listech je předek vpravo).

| veličina | model | prototyp (Toyota Supra A80) |
|---|---|---|
| délka | 4520 | 4520 |
| šířka se zrcátky | 2076 | 1810 (bez zrcátek) |
| šířka karoserie bez zrcátek (max, y<850) | 1886 | 1810 |
| výška | 1352 | 1265 |
| rozvor | 2550 (prototyp); model: osy kol viz níže | 2550 |
| kolej | – | 1520 / 1535 |
| pneu / disky | viz kolo | 235/45 ZR17 / 255/40 ZR17 / 8J ×17 / 10J ×17, 5×114.3 |

**Kolo (model):** poloměr pneu 384 mm, šířka 359 mm, poloměr disku None mm; osy (z od předku, výška): [[1002, 384], [1005, 383], [3498, 385], [3495, 385]]

### Úhly a rozdělení horní linie (osa auta)

| díl | z od–do | výška od–do | délka po ploše | úhel | šířka (začátek → konec, max) | vzepětí ±300 / ±500 |
|---|---|---|---|---|---|---|
| Kapota | 150–1550 | 680→968 | 1405 | 12.0° | 1192 → 1570 (max 1707) | 10.8 / 28.7 |
| Čelní sklo (plocha po ose) | 1550–2250 | 996→1302 | 674 | 27.1° | 1271 → 1205 (max 1271) | 19.9 / 55.7 |
| Střecha | 2250–3350 | 1315→1260 | 1061 | -3.0° | 1152 → 1108 (max 1188) | 9.9 / 38.0 |
| Zadní sklo (plocha po ose) | 3350–3950 | 1248→1065 | 627 | -17.0° | 1171 → 1181 (max 1216) | 17.7 / 53.8 |
| Zadní horní plocha (víko / zadní část) | 3950–4350 | 1055→1293 | 549 | 34.3° | 1321 → 1165 (max 1321) | 6.8 / -220.1 |

Vrchol střechy: z=2650, výška 1352. Čelní sklo začíná z=1550, končí z=2250; zadní sklo z=3350–3950.

### Boční okna (z textury, obrys v listech `7x_okno_boc`)

| okno | z od–do | výška od–do | šířka × výška |
|---|---|---|---|
| 1 | 1948–3327 | 917–1275 | 1379 × 358 |

### Čelní / zadní sklo, světla, zrcátka (pohled zepředu/zezadu; x od osy)

| prvek | x od–do | výška od–do | šířka × výška |
|---|---|---|---|
| čelní sklo | -764…763 | 918–1296 | 1527 × 378 |
| zadní sklo | -538…539 | 1046–1243 | 1077 × 197 |
| spodní otvor / mlhovka (jedno) | -681…-494 | 214–261 | 187 × 47 |
| zadní světlo (jedno) | -275…279 | 516–704 | 554 × 188 |

### Nárazníky

- přední: výška do 625 mm, šířka 1850 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 26, '500': 54, '700': 180}
- zadní: výška do 620 mm, šířka 1825 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 4, '500': 16, '700': 108}

### Šířka karoserie podél délky (polovina, bez zrcátek, mm)
z200:737, z400:853, z600:915, z800:935, z1000:939, z1200:939, z1400:928, z1600:919, z1800:918, z2000:918, z2200:918, z2400:918, z2600:918, z2800:929, z3000:927, z3200:938, z3400:943, z3600:941, z3800:928, z4000:884, z4200:827, z4400:710

### Náklon bočnice (polovina šířky v rovině vrcholu střechy: výška → polovina šířky)
200:844, 300:894, 400:875, 500:915, 600:918, 700:918, 800:923, 900:821, 1000:748, 1100:694, 1200:630, 1300:554

### Konvexnost čel (z od nejvyššího bodu středu, mm)
{'front': {450: {0: 0, 300: 138, 500: 349, 700: 299}, 550: {0: 0, 300: 33, 500: 66, 700: 169}}, 'rear': {450: {0: 0, 300: 5, 500: 25, 700: 122}, 550: {0: 0, 300: 31, 500: 9, 700: 79}}}

## B. Listy dílů (`design/blueprints/supka_parts/`)

| list | díl | ks | rozměr (š × v, mm) | poznámka |
|---|---|---|---|---|
| 04_kapota | Kapota | 1× | 1405 × 1708 | rozvinutý půdorys po ploše: délka 1405 mm, šířka 1192→1570 mm (max 1707), sklon 12.0°, vzepětí 10.8/28.7 mm (±300/±500);  |
| 05_celni_sklo_plocha | Čelní sklo (plocha po ose) | 1× | 674 × 1272 | rozvinutý půdorys po ploše: délka 674 mm, šířka 1271→1205 mm (max 1271), sklon 27.1°, vzepětí 19.9/55.7 mm (±300/±500);  |
| 06_strecha | Střecha | 1× | 1061 × 1188 | rozvinutý půdorys po ploše: délka 1061 mm, šířka 1152→1108 mm (max 1188), sklon -3.0°, vzepětí 9.9/38.0 mm (±300/±500);  |
| 07_zadni_sklo_plocha | Zadní sklo (plocha po ose) | 1× | 627 × 1216 | rozvinutý půdorys po ploše: délka 627 mm, šířka 1171→1181 mm (max 1216), sklon -17.0°, vzepětí 17.7/53.8 mm (±300/±500);  |
| 08_zadni_plocha | Zadní horní plocha (víko / zadní část) | 1× | 549 × 1322 | rozvinutý půdorys po ploše: délka 549 mm, šířka 1321→1165 mm (max 1321), sklon 34.3°, vzepětí 6.8/-220.1 mm (±300/±500);  |
| 30_celni_sklo | Čelní sklo (pohled zepředu) | 1× | 1527 × 378 | průmět: šířka 1527 mm (dole/nahoře viz obrys), výška 918–1296 mm |
| 31_zadni_sklo | Zadní sklo (pohled zezadu) | 1× | 1077 × 197 | průmět: šířka 1077 mm (dole/nahoře viz obrys), výška 1046–1243 mm |
| 41_mlhovka | Přední spodní otvor / mlhovka (pár L+P, souměrně) | 2× | 1362 × 47 | jedno: 187 × 47 mm, x -681…-494 od osy, výška 214–261 mm (z textury) |
| 42_svetlo_zadni | Zadní světlo (pár L+P, souměrně) | 2× | 558 × 188 | jedno: 554 × 188 mm, x -275…279 od osy, výška 516–704 mm (z textury) |
| 50_kolo | Kolo (pneu + disk) | 4× | 768 × 768 | pneu r 384 mm, šířka 359 mm, disk r 277 mm, náboj r 77 mm; osy od předku: z 1002/v 384, z 1005/v 383, z 3498/v 385, z 3495/v 385 |
| 60_naraznik_predni | Přední nárazník | 1× | 1850 × 475 | výška 150–625 mm, vypouklost v půdorysu (výška 500): ±300 mm: 26, ±500 mm: 54, ±700 mm: 180 |
| 61_naraznik_zadni | Zadní nárazník | 1× | 1825 × 450 | výška 150–620 mm, vypouklost v půdorysu (výška 500): ±300 mm: 4, ±500 mm: 16, ±700 mm: 108 |
| 71_okno_boc | Boční okno 1 (z textury) | 2× | 1379 × 358 | poloha od předku: z 1948–3327 mm, výška 917–1275 mm; obrys z textury modelu |
| 74_dvere | Dveře 1 (odvozeno z okna) | 2× | 1379 × 945 | obrys okna + spodní hrana 330 mm (práh); hrany dveří odvozené, švy v textuře nejsou |

## G. План детализации решёток и мелких деталей (заранее, как у Golfík)

Golfík: решётки/габариты вносит другая сессия (не дублировать). Для этой машины заранее подготовлен список; **числа вписать в таблицу ниже по мере замера** (по тому же методу: `tools/blueprint.html?id=supka&solo=front|rear|side` + `&col=` для текстуры, `tools/parts.html` для листа).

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
Листы: `design/blueprints/supka_parts/80…88_*.png`. Пары симметричны относительно x=0.

| деталь | размеры (мм) | положение | лист |
|---|---|---|---|
| фары (4 круглые, 2+2) | внешние Ø≈114, внутренние Ø≈126; общий корпус 429 × 157 | x ±648 и ±462, y 675; корпус x 361…790, y 604–761 | 80 |
| нижняя решётка | 966 × 185, 2 горизонтальные ламели | y 282–467, x −481…+485; ламели y≈370/389 | 81 |
| гнездо номера спереди | 379 × 242 | x −191…+188, y 311–553 | 81 |
| боковые воздухозаборники/ПТФ в бампере | 277 × 202 каждый | x 513…790, y 319–521 | 82 |
| малые нижние фонари/поворотники | ≈193 × 45 | x 487…680, y 218–263 | 83 |
| зеркала | 202 × 127 | x 837…1039, y 919–1046 (ширина с зеркалами 2076); в профиле z 1796–2070 | 84 |
| задние фонари (2+2 круглые) | Ø≈104 | x −563/−428/+425/+560, y 348 | 85 |
| гнездо номера сзади | 379 × 170 | x −197…+182, y 526–696 | 86 |
| ручка двери | 240 × 35 | z 2622–2862 от переда, y ≈783 | 87 |
| боковой воздухозаборник перед задним колесом | 573 × 200 | z 2409–2982, y 309–509 | 87 |
| задний спойлер (в модели) | длина 474, концевая шайба ≈330 высотой | z 104…578 от зада, верх y 1303 | 88 |
| колёса | r ≈357; центры: перед z ≈1005 от переда, зад z ≈3486; база по модели ≈2481 (прототип 2550) | ось y 357 | – |
| порог/клиренс | низ кузова y ≈181 | вдоль дверей | – |
| ширина по фасаду | кузов ≈1887 (прототип 1810); с зеркалами 2076 | | – |

<!-- G-AUTO -->
### Автозамер деталей (g_fill.py; ±15 мм; из текстуры + карты глубины)

**Элементы, видимые спереди** (не окрашенные в цвет кузова; пара = левая+правая, симметрия проверена по оси x):

| # | x от–до | высота от–до | ширина × высота | пара | база между (внутр. края) | отступ от земли |
|---|---|---|---|---|---|---|
| 1 | -768…800 | 911–1297 | 1568 × 386 | – |  | 911 |
| 2 | -803…-627 | 918–1223 | 176 × 305 | – |  | 918 |
| 3 | -753…-703 | 801–898 | 50 × 97 | – |  | 801 |
| 4 | -931…928 | 592–769 | 1859 × 177 | – |  | 592 |
| 5 | -479…478 | 300–552 | 957 × 252 | – |  | 300 |
| 6 | 542…779 | 329–539 | 237 × 210 | да | 1084 | 329 |
| 7 | -927…-629 | 3–514 | 298 × 511 | – |  | 3 |
| 8 | 836…883 | 433–466 | 47 × 33 | да | 1672 | 433 |
| 9 | 627…926 | 3–460 | 299 × 457 | – |  | 3 |
| 10 | -402…503 | 248–282 | 905 × 34 | – |  | 248 |
| 11 | 495…682 | 214–261 | 187 × 47 | да | 990 | 214 |

**Элементы, видимые сзади** (не окрашенные в цвет кузова; пара = левая+правая, симметрия проверена по оси x):

| # | x от–до | высота от–до | ширина × высота | пара | база между (внутр. края) | отступ от земли |
|---|---|---|---|---|---|---|
| 1 | 598…782 | 949–1264 | 184 × 315 | да | 1196 | 949 |
| 2 | -550…540 | 1043–1251 | 1090 × 208 | – |  | 1043 |
| 3 | 835…1024 | 919–1041 | 189 × 122 | да | 1670 | 919 |
| 4 | 774…836 | 792–897 | 62 × 105 | да | 1548 | 792 |
| 5 | 415…784 | 666–870 | 369 × 204 | да | 830 | 666 |
| 6 | -275…279 | 516–704 | 554 × 188 | – |  | 516 |
| 7 | -939…935 | 1–667 | 1874 × 666 | – |  | 1 |

**Карта глубины фасада** (мм от крайней точки носа/кормы вглубь; ноль = самая выступающая точка; чем больше число — тем глубже; строка = высота, столбец = смещение от оси): передняя часть

| výška od země mm | x=0 | x=200 | x=400 | x=600 | x=800 |
|---|---|---|---|---|---|
| 250 | 30 | 35 | 48 | 225 | 338 |
| 300 | 38 | 43 | 61 | 127 | 349 |
| 350 | 135 | 147 | 160 | 280 | 352 |
| 400 | 9 | 144 | 158 | 283 | 321 |
| 450 | 10 | 142 | 156 | 200 | 302 |
| 500 | 10 | 27 | 46 | 154 | 304 |
| 550 | 8 | 33 | 54 | 115 | 313 |
| 600 | 85 | 93 | 143 | 205 | 397 |
| 650 | 153 | 163 | 246 | 330 | 470 |
| 700 | 233 | 246 | 244 | 334 | 540 |
| 750 | 345 | 358 | 400 | 388 | 632 |
| 800 | 475 | 494 | 560 | 538 | 760 |
| 850 | 639 | 664 | 744 | 717 | 980 |
| 900 | 880 | 908 | 1030 | 1073 | 1729 |
| 950 | 1410 | 1493 | 1515 | 1680 | – |

задняя часть:

| výška od země mm | x=0 | x=200 | x=400 | x=600 | x=800 |
|---|---|---|---|---|---|
| 250 | 507 | 507 | 691 | 1459 | 481 |
| 300 | 324 | 326 | 422 | 627 | 370 |
| 350 | 50 | 52 | 198 | 56 | 335 |
| 400 | 8 | 11 | 16 | 60 | 300 |
| 450 | 4 | 5 | 15 | 64 | 336 |
| 500 | 17 | 17 | 20 | 68 | 316 |
| 550 | 38 | 48 | 16 | 64 | 298 |
| 600 | 47 | 54 | 12 | 59 | 288 |
| 650 | 55 | 62 | 12 | 60 | 284 |
| 700 | 70 | 68 | 16 | 64 | 294 |
| 750 | 12 | 17 | 33 | 84 | 319 |
| 800 | 69 | 75 | 95 | 150 | 414 |
| 850 | 87 | 92 | 111 | 170 | 448 |
| 900 | 104 | 110 | 131 | 190 | 583 |
| 950 | 129 | 135 | 156 | 230 | – |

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

Platforma Koncept Z: hra staví toto auto na modelu Koncept Z a škáluje ho (`R3.ZB.supka`): **w = 1.02**, **sx = 1**, **sy = 1.1**, třída `sport`. Přepočet: 1 u (jednotka kitu) = **98.3 mm** podélně, **108.1 mm** svisle, **100.2 mm** příčně (délka auta 4520 mm / 46; výška × sy/sx; šířka × w/sx).

Základní výbava (stock): kit = ['wing', 'skirts'], přední světla `popup`, zadní světla `round`.

| modernizace | list | rozměr na tomto autě (d × v × š, mm) | poznámka |
|---|---|---|---|
| Křídlo GT (wing) (stock) | `design/upgrades/wing.png` | 519 × 423 × 1459 | profil: Bézier, tětiva 4.6 u (×0.85 skupina), rozpětí 19.6 u (×0.72·w), úhel -0.1 rad, druhý prvek -0.32 rad;  |
| Ducktail (zadní lipa) | `design/upgrades/duck.png` | 200 × 86 × 1604 | plochý box 2×0.45×16 u, sklon -0.18 rad |
| Prahy (boční lišty) (stock) | `design/upgrades/skirts.png` | 1769 × 65 × 2345 | 2× carbon 18×0.6×0.5 u |
| Sání na kapotě (scoop) | `design/upgrades/scoop.png` | 514 × 151 × 601 | lakovaný box 5×1.1×6 u, sklon -0.06; carbon čelo 0.4×0.8×5 |
| Zástěrky (blatníky) | `design/upgrades/flaps.png` | 39 × 389 × 2345 | 2× 0.4×3.6×3.4 u za zadními koly |
| Kompresor na kapotě (blower) | `design/upgrades/blower.png` | 639 × 627 × 541 | základna 6.5×1.4×5.4, blok 5.6×2.4×4.2, 5 žeber, chrom. sání r1.3/1.5 u v. 2.2, víčko r1.55 v. 0.4 |
| Boční výfuky (pipes) | `design/upgrades/pipes.png` | 1179 × 108 × 2425 | 2× válec r0.5 u, délka 12 u, chrom |
| Rally lišta se světly | `design/upgrades/rally.png` | 246 × 270 × 1303 | lišta 2×1×13 u + 4 světla 0.6×1.8×2.2 u (x .2, y 15.4, z ±1.5/±4.5), emisivní |
| Střešní nosiče (rails) | `design/upgrades/rails.png` | 1572 × 48 × 1173 | 2× 16×0.45×0.5 u |
| Žebřík na střeše | `design/upgrades/ladder.png` | 1444 × 32 × 1102 | 5 příček 0.3×0.3×11 u, rozteč 3.6 u |
| Pancíř (armor) | `design/upgrades/armor.png` | 4618 × 476 × 2470 | boční pláty 3× 7.4×3.4×0.45 u (x -9,-1,7; y 6.2; z ±12.1), nýty r0.18 u po 2.2 u, čelní/zadní pláty 0.5×2.6×20 |
| Přední rám / bull bar (grill=front) | `design/upgrades/grill_front.png` | 69 × 605 × 2005 | 2 vodorovné trubky r0.35 u délka 20 u (y 6.8 a 4, x 23.6), 4 svislé délka 5.6 u (z ±3, ±9.5, y 5.4), 2 šikmé d |
| Zadní mřížka (grill=both) | `design/upgrades/grill_rear.png` | 90 × 212 × 1503 | 6 lamel 0.25×0.25×15 u (y 12.9+0.3i, sklon 0.35 rad) + 4 svislé 0.25×2×0.25 u |
| Zadní světelná lišta (tl=bar) | `design/upgrades/tail_bar.png` | 20 × 19 × 1754 | emisivní 0.2×0.18×17.5 u, y 12.4 |
| Zadní světla split | `design/upgrades/tail_split.png` | 34 × 119 × 1664 | pouzdro 0.35×1.1×4.2 + svítivá část 0.4×0.35×3.8 u (y 11.6/11.75, z ±6.2 ·w), sklon ±0.08; brzdový bod 0.4×0.7 |
| Zadní světla kulatá (stock) | `design/upgrades/tail_round.png` | 29 × 205 × 1794 | 4× válec r0.95 u, délka 0.3, y 11.4, z ±5.4 a ±8 (·w) |
| Zadní světla svislá | `design/upgrades/tail_vertical.png` | 34 × 367 × 1874 | pouzdro 0.35×3.4×1.5 u + svítivá 0.4×3×0.9 u (y 10.8, z ±8.6·w) |
| Koncovky výfuku + difuzor | `design/upgrades/exhaust.png` | 88 × 91 × 1058 | koncovky r0.42 u délka 0.9 u (měřítko 0.7) y 4.35, x -22.6, z ±5.4 (nebo ±4.6/±6.2 s křídlem); difuzor = parts |
| SPZ (přední/zadní) | `design/upgrades/plate.png` | 4558 × 373 × 521 | deska 5.2×1.15 u; zadní x -23.15 y 5.6, přední x 23.2 y 3.3 |
| Sání plástve (intake_honeycomb) | `design/upgrades/intake.png` | 20 × 168 × 1944 | 3 sací otvory: střed (z 0, š 8, v 1.3, y 3.7), boky (z ±8.2, š 3, v 1.2, y 4, otočení 0.35 rad); parts/intake_ |

Další volby tuning-menu (`SAVE.tune[id]`): `wing`, `low` (snížení 0.8·zs), `tint`, `armor` (pancíř, šířka ×1.04), `nos`, `eng`, `gbx`, `turbo`, `aero`, `zkit`, `grill` (none/front/both), `rims` (stock/five/mesh/deep/turbine/split/te/multi – `public/models/parts/rim_*.glb`, jednotkový poloměr 0.95 u), `hl` (stock/led/angel/eye/slim), `tl`, `cal` (barva třmenů), `roof`/`hood`/`mir` (barva dílu), `pat`/`graf` (polepy), `spz` (SPZ text), `sw` (volant).


## REALISM-MANUAL v2 (замер по чек-листу реализма, 13.12.2026; линейка = старый GLB, ±15–20 мм)

Лист: `design/blueprints/supka_realism.png`; данные: `design/cars/realism/supka.json` (бок: x = z от носа, зад: x от оси, y от земли, мм).

| вид | элемент | координаты (мм) |
|---|---|---|
| бок | boční sklo z1794…3326 y919…1269 (zadní R≈150, přední spodní špičaté) | x 1794…3326, y 919…1269 (1532 × 350) |
| бок | dveře z1619…2932 (jeden díl, ~1313 dlouhé) | x 1619…2932, y 330…1050 (1313 × 720) |
| бок | boční kulatá světla Ø98 | центр (4133,842), Ø 98 |
| бок | zadní světlo zasahuje do boku | x 4000…4520, y 700…860 (520 × 160) |
| бок | zrcátko 198×111×~190 | x 1990…2220, y 927…1038 (230 × 111) |
| бок | disk Ø525 | центр (3484,384), Ø 524 |
| бок | pneu Ø689? | центр (3484,384), Ø 690 |
| бок | přední | центр (1007,384), Ø 524 |
| зад | kulaté zadní světlo Ø180 ×2 vlevo | центр (-696,764), Ø 180 |
| зад | SPZ výklenek 544×177 (deska 365×146) | x -267…277, y 519…696 (544 × 177) |
| зад | 4× výfuk Ø100 | центр (-565,353), Ø 100 |
| зад | zadní sklo 1078×175 (R≈30) | x -534…544, y 1053…1228 (1078 × 175) |
| зад | zrcátko 198×111 | x -1035…-837, y 927…1038 (198 × 111) |

- Dveře: jeden velký díl, přední švík z≈1619, zadní z≈2932; klika vpředu pod oknem (z≈2050…2300, y≈770).
- Zadní světla – 2 kulaté na každé straně Ø≈180, středy x ±509/±696, y≈764; na bocích kulaté prvky Ø≈98 (z≈387/532 od zádi, y≈842).
- Výfuk: 4 koncovky Ø≈100, páry x ±433/±565, y≈353.
- Kola: disk 5 paprsků Ø≈525, pneu Ø≈689 (cars.py wr=384 → Ø768: rozdíl ≈10 %, systematicky jako u dalších aut).
- Křídlo: z zádi 114…573 mm, y 1050…1302 (ověřeno proti spec 975…1303).