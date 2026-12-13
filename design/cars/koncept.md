# ТЗ: Koncept Z (auto) (`koncept`)

> Живой документ. Любое новое число или изменение — дописывать сюда и добавлять строку в «История». Листы деталей: `design/blueprints/koncept_parts/`, общий лист `design/blueprints/koncept.png`, замер: `tools/blueprint.html?id=koncept&an=1` (глубина) и `&col=side|front|rear` (текстура), листы: `tools/parts.html`.
> **Чистый чертёж:** `design/blueprints/koncept_clean.png` и 3D-таблица `design/cars/koncept_parts.json`; генератор `tools/clean/clean_sheet.py`.

**Прототип:** Khronos CarConcept (CC-BY 4.0), 4650×2130×1128 mm. Размеры прототипа **orientační** (ověřit).

## A. Automaticky změřeno z modelu `public/models/cars/ai/koncept.glb` (hloubkové mapy + textura, ±10–20 mm)

Souřadnice: **z = vzdálenost od předního konce (mm), výška od země, x od osy auta** (u bokorysu v listech je předek vpravo).

| veličina | model | prototyp (Khronos CarConcept (CC-BY 4.0), 4650×2130×1128 mm) |
|---|---|---|
| délka | 4650 | 4650 |
| šířka se zrcátky | 2150 | 2130 (bez zrcátek) |
| šířka karoserie bez zrcátek (max, y<850) | 2148 | 2130 |
| výška | 1257 | 1128 |
| rozvor | 2744 (prototyp); model: osy kol viz níže | 2744 |
| kolej | – | – |
| pneu / disky | viz kolo | viz platforma / viz platforma |

**Kolo (model):** poloměr pneu 395 mm, šířka 385 mm, poloměr disku None mm; osy (z od předku, výška): [[992, 400], [985, 399], [3743, 420], [3748, 423]]

### Úhly a rozdělení horní linie (osa auta)

| díl | z od–do | výška od–do | délka po ploše | úhel | šířka (začátek → konec, max) | vzepětí ±300 / ±500 |
|---|---|---|---|---|---|---|
| Kapota | 150–1250 | 594→908 | 1167 | 15.9° | 1096 → 1901 (max 2069) | 6.5 / 28.4 |
| Čelní sklo (plocha po ose) | 1250–1900 | 926→1154 | 642 | 20.8° | 1891 → 1293 (max 1891) | 14.8 / 42.4 |
| Střecha | 1900–3350 | 1169→1168 | 1416 | -0.0° | 1239 → 1190 (max 1279) | 15.1 / 50.9 |
| Zadní horní plocha (víko / zadní část) | 3450–4570 | 1123→920 | 1077 | -10.9° | 1281 → 1076 (max 1779) | 0.8 / 2.0 |

Vrchol střechy: z=2500, výška 1256. Čelní sklo začíná z=1250, končí z=1900; zadní sklo z=3350–3450.

### Boční okna (z textury, obrys v listech `7x_okno_boc`)

| okno | z od–do | výška od–do | šířka × výška |
|---|---|---|---|
| 1 | 2211–3899 | 936–1257 | 1688 × 321 |

### Čelní / zadní sklo, světla, zrcátka (pohled zepředu/zezadu; x od osy)

| prvek | x od–do | výška od–do | šířka × výška |
|---|---|---|---|
| čelní sklo | -401…732 | 847–1061 | 1133 × 214 |
| zadní sklo | -706…703 | 915–1256 | 1409 × 341 |
| přední světlo (jedno) | 515…945 | 565–657 | 430 × 92 |
| zadní světlo (jedno) | -790…-596 | 911–1000 | 194 × 89 |

### Nárazníky

- přední: výška do 575 mm, šířka 2100 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 36, '500': 83, '700': 184}
- zadní: výška do 620 mm, šířka 2100 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 8, '500': 62, '700': 218}

### Šířka karoserie podél délky (polovina, bez zrcátek, mm)
z200:848, z400:973, z600:1030, z800:1042, z1000:1042, z1200:1042, z1400:1023, z1600:987, z1800:982, z2000:981, z2200:986, z2400:978, z2600:967, z2800:1000, z3000:1023, z3200:1047, z3400:1067, z3600:1073, z3800:1074, z4000:1072, z4200:1036, z4400:892, z4600:584

### Náklon bočnice (polovina šířky v rovině vrcholu střechy: výška → polovina šířky)
200:903, 300:976, 400:914, 500:900, 600:905, 700:915, 800:909, 900:793, 1000:693, 1100:618, 1200:506

### Konvexnost čel (z od nejvyššího bodu středu, mm)
{'front': {450: {0: 0, 300: 32, 500: 80, 700: 208}, 550: {0: 0, 300: 19, 500: 80, 700: 137}}, 'rear': {450: {0: 0, 300: 2, 500: 4, 700: 196}, 550: {0: 0, 300: 6, 500: 52, 700: 162}}}

## B. Listy dílů (`design/blueprints/koncept_parts/`)

| list | díl | ks | rozměr (š × v, mm) | poznámka |
|---|---|---|---|---|
| 04_kapota | Kapota | 1× | 1167 × 2070 | rozvinutý půdorys po ploše: délka 1167 mm, šířka 1096→1901 mm (max 2069), sklon 15.9°, vzepětí 6.5/28.4 mm (±300/±500);  |
| 05_celni_sklo_plocha | Čelní sklo (plocha po ose) | 1× | 642 × 1892 | rozvinutý půdorys po ploše: délka 642 mm, šířka 1891→1293 mm (max 1891), sklon 20.8°, vzepětí 14.8/42.4 mm (±300/±500);  |
| 06_strecha | Střecha | 1× | 1416 × 1280 | rozvinutý půdorys po ploše: délka 1416 mm, šířka 1239→1190 mm (max 1279), sklon -0.0°, vzepětí 15.1/50.9 mm (±300/±500);  |
| 08_zadni_plocha | Zadní horní plocha (víko / zadní část) | 1× | 1077 × 1778 | rozvinutý půdorys po ploše: délka 1077 mm, šířka 1281→1076 mm (max 1779), sklon -10.9°, vzepětí 0.8/2.0 mm (±300/±500);  |
| 30_celni_sklo | Čelní sklo (pohled zepředu) | 1× | 1133 × 214 | průmět: šířka 1133 mm (dole/nahoře viz obrys), výška 847–1061 mm |
| 31_zadni_sklo | Zadní sklo (pohled zezadu) | 1× | 1409 × 341 | průmět: šířka 1409 mm (dole/nahoře viz obrys), výška 915–1256 mm |
| 40_svetlo_predni | Přední světlo (pár L+P, souměrně) | 2× | 1890 × 92 | jedno: 430 × 92 mm, x 515…945 od osy, výška 565–657 mm (z textury) |
| 42_svetlo_zadni | Zadní světlo (pár L+P, souměrně) | 2× | 1580 × 89 | jedno: 194 × 89 mm, x -790…-596 od osy, výška 911–1000 mm (z textury) |
| 50_kolo | Kolo (pneu + disk) | 4× | 790 × 790 | pneu r 395 mm, šířka 385 mm, disk r 285 mm, náboj r 79 mm; osy od předku: z 992/v 400, z 985/v 399, z 3743/v 420, z 3748/v 423 |
| 60_naraznik_predni | Přední nárazník | 1× | 2100 × 400 | výška 150–575 mm, vypouklost v půdorysu (výška 500): ±300 mm: 36, ±500 mm: 83, ±700 mm: 184 |
| 61_naraznik_zadni | Zadní nárazník | 1× | 2100 × 425 | výška 150–620 mm, vypouklost v půdorysu (výška 500): ±300 mm: 8, ±500 mm: 62, ±700 mm: 218 |
| 71_okno_boc | Boční okno 1 (z textury) | 2× | 1688 × 321 | poloha od předku: z 2211–3899 mm, výška 936–1257 mm; obrys z textury modelu |
| 74_dvere | Dveře 1 (odvozeno z okna) | 2× | 1688 × 927 | obrys okna + spodní hrana 330 mm (práh); hrany dveří odvozené, švy v textuře nejsou |
## G. План детализации решёток и мелких деталей (заранее, как у Golfík)

Golfík: решётки/габариты вносит другая сессия (не дублировать). Для этой машины заранее подготовлен список; **числа вписать в таблицу ниже по мере замера** (по тому же методу: `tools/blueprint.html?id=koncept&solo=front|rear|side` + `&col=` для текстуры, `tools/parts.html` для листа).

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
Листы: `design/blueprints/koncept_parts/80…86_*.png`. Пары симметричны относительно x=0 (кроме 86).

| деталь | размеры (мм) | положение | лист |
|---|---|---|---|
| передняя решётка | 887 × 126, 4 горизонтальные ламели | x −445…+442, y 213–339; ламели y ≈ 223/254/282/312 | 80 |
| фары (тонкие скошенные полосы) | ≈ 507 × 100 | x 425…932, y 548–650 | 81 |
| боковые воздухозаборники спереди (с рёбрами) | ≈ 215 × 241 | x 742…957, y 225–466 | 82 |
| задние фонари (полосы) | ≈ 405 × 95 | x 432…837, y 738–833 | 83 |
| заднее вентиляционное окно | ≈ 734 × 120, 3–4 ламели | x −387…+347, y 1020–1140 | 84 |
| диффузор (планка) | 1444 × 13 | y 130–143, x −723…+721 | 85 |
| боковая «лопасть» (воздухозаборник) | ≈ 370 × 452, диагональ | z 2686–3056 от переда, y 359–811 | 86 |
| боковые ламели | ≈ 704 × 20 | z 1946–2650, y ≈ 290–310 | – |
| боковой свет спереди | ≈ 329 × 95 | z 123–452, y 565–660 | – |
| боковой свет сзади | ≈ 219 × 164 | z 55–274 от зада, y 729–893 | – |
| колёса | r ≈ 395; центры: перед z ≈ 993, зад z ≈ 3750; база по модели ≈ 2757 (прототип 2744) | оси y 400–423 | – |
| ширина по фасаду | 2150 (зеркал нет) | | – |

<!-- G-AUTO -->
### Автозамер деталей (g_fill.py; ±15 мм; из текстуры + карты глубины)

**Элементы, видимые спереди** (не окрашенные в цвет кузова; пара = левая+правая, симметрия проверена по оси x):

| # | x от–до | высота от–до | ширина × высота | пара | база между (внутр. края) | отступ от земли |
|---|---|---|---|---|---|---|
| 1 | -754…-717 | 965–994 | 37 × 29 | – |  | 965 |
| 2 | 583…753 | 820–885 | 170 × 65 | – |  | 820 |
| 3 | -671…-462 | 806–884 | 209 × 78 | – |  | 806 |
| 4 | 515…945 | 565–657 | 430 × 92 | да | 1030 | 565 |
| 6 | -983…-925 | 251–528 | 58 × 277 | – |  | 251 |
| 8 | -1009…-488 | 153–357 | 521 × 204 | – |  | 153 |
| 9 | -772…995 | 146–352 | 1767 × 206 | – |  | 146 |

**Элементы, видимые сзади** (не окрашенные в цвет кузова; пара = левая+правая, симметрия проверена по оси x):

| # | x от–до | высота от–до | ширина × высота | пара | база между (внутр. края) | отступ от земли |
|---|---|---|---|---|---|---|
| 1 | -973…977 | 287–1077 | 1950 × 790 | – |  | 287 |
| 2 | 579…748 | 929–1008 | 169 × 79 | да | 1158 | 929 |
| 4 | -348…-283 | 615–638 | 65 × 23 | – |  | 615 |
| 5 | -991…969 | 186–509 | 1960 × 323 | – |  | 186 |
| 7 | 836…874 | 179–214 | 38 × 35 | да | 1672 | 179 |
| 8 | 746…811 | 188–209 | 65 × 21 | – |  | 188 |

**Карта глубины фасада** (мм от крайней точки носа/кормы вглубь; ноль = самая выступающая точка; чем больше число — тем глубже; строка = высота, столбец = смещение от оси): передняя часть

| výška od země mm | x=0 | x=200 | x=400 | x=600 | x=800 |
|---|---|---|---|---|---|
| 250 | 171 | 174 | 152 | 81 | 255 |
| 300 | 172 | 175 | 142 | 118 | 321 |
| 350 | 65 | 73 | 91 | 167 | 367 |
| 400 | 10 | 12 | 73 | 165 | 360 |
| 450 | 8 | 12 | 81 | 148 | 313 |
| 500 | 10 | 41 | 97 | 142 | 271 |
| 550 | 73 | 85 | 114 | 186 | 254 |
| 600 | 164 | 170 | 186 | 216 | 308 |
| 650 | 276 | 284 | 307 | 301 | 365 |
| 700 | 390 | 398 | 432 | 410 | 468 |
| 750 | 512 | 523 | 557 | 545 | 578 |
| 800 | 688 | 696 | 741 | 753 | 718 |
| 850 | 916 | 923 | 959 | 1042 | 890 |
| 900 | 1230 | 1241 | 1293 | 1388 | 2966 |
| 950 | 1366 | 1378 | 1427 | 1523 | 3417 |

задняя часть:

| výška od země mm | x=0 | x=200 | x=400 | x=600 | x=800 |
|---|---|---|---|---|---|
| 250 | 117 | 118 | 158 | 225 | 176 |
| 300 | 213 | 93 | 126 | 117 | 239 |
| 350 | 192 | 129 | 105 | 55 | 331 |
| 400 | 137 | 85 | 86 | 90 | 325 |
| 450 | 41 | 36 | 44 | 152 | 307 |
| 500 | 12 | 17 | 29 | 173 | 292 |
| 550 | 55 | 57 | 67 | 165 | 277 |
| 600 | 58 | 54 | 58 | 149 | 262 |
| 650 | 8 | 8 | 36 | 133 | 248 |
| 700 | 4 | 7 | 34 | 124 | 241 |
| 750 | 18 | 23 | 48 | 153 | 281 |
| 800 | 44 | 47 | 58 | 160 | 255 |
| 850 | 71 | 74 | 86 | 166 | 220 |
| 900 | 34 | 38 | 53 | 134 | 327 |
| 950 | 259 | 275 | 283 | 490 | 776 |

Разница значений между соседними строками/столбцами = выпуклость/утопленность решёток, бампера, капота (по ней видно «заглубление верхней решётки относительно бампера»).

## Открытые вопросы
- [x] Интерьер: стиль приборки **future** (Figma-арт `public/art/cockpit/future.webp`) – чертёж `design/cars/interior/palubka_future.png`, зоны в мм в `design/cars/interior/README.md`; 3D-узлы салона – `koncept_z_platform.md`.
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

Platforma Koncept Z: hra staví toto auto na modelu Koncept Z a škáluje ho (`R3.ZB.koncept`): **w = 1**, **sx = 1**, **sy = 1.09**, třída `sport`. Přepočet: 1 u (jednotka kitu) = **101.1 mm** podélně, **110.2 mm** svisle, **101.1 mm** příčně (délka auta 4650 mm / 46; výška × sy/sx; šířka × w/sx).

Základní výbava (stock): kit = –, přední světla `led`, zadní světla `bar`.

| modernizace | list | rozměr na tomto autě (d × v × š, mm) | poznámka |
|---|---|---|---|
| Křídlo GT (wing) | `design/upgrades/wing.png` | 534 × 431 × 1472 | profil: Bézier, tětiva 4.6 u (×0.85 skupina), rozpětí 19.6 u (×0.72·w), úhel -0.1 rad, druhý prvek -0.32 rad;  |
| Ducktail (zadní lipa) | `design/upgrades/duck.png` | 206 × 88 × 1617 | plochý box 2×0.45×16 u, sklon -0.18 rad |
| Prahy (boční lišty) | `design/upgrades/skirts.png` | 1820 × 66 × 2365 | 2× carbon 18×0.6×0.5 u |
| Sání na kapotě (scoop) | `design/upgrades/scoop.png` | 529 × 154 × 607 | lakovaný box 5×1.1×6 u, sklon -0.06; carbon čelo 0.4×0.8×5 |
| Zástěrky (blatníky) | `design/upgrades/flaps.png` | 40 × 397 × 2365 | 2× 0.4×3.6×3.4 u za zadními koly |
| Kompresor na kapotě (blower) | `design/upgrades/blower.png` | 657 × 639 × 546 | základna 6.5×1.4×5.4, blok 5.6×2.4×4.2, 5 žeber, chrom. sání r1.3/1.5 u v. 2.2, víčko r1.55 v. 0.4 |
| Boční výfuky (pipes) | `design/upgrades/pipes.png` | 1213 × 110 × 2446 | 2× válec r0.5 u, délka 12 u, chrom |
| Rally lišta se světly | `design/upgrades/rally.png` | 253 × 275 × 1314 | lišta 2×1×13 u + 4 světla 0.6×1.8×2.2 u (x .2, y 15.4, z ±1.5/±4.5), emisivní |
| Střešní nosiče (rails) | `design/upgrades/rails.png` | 1617 × 48 × 1183 | 2× 16×0.45×0.5 u |
| Žebřík na střeše | `design/upgrades/ladder.png` | 1486 × 33 × 1112 | 5 příček 0.3×0.3×11 u, rozteč 3.6 u |
| Pancíř (armor) | `design/upgrades/armor.png` | 4751 × 485 × 2491 | boční pláty 3× 7.4×3.4×0.45 u (x -9,-1,7; y 6.2; z ±12.1), nýty r0.18 u po 2.2 u, čelní/zadní pláty 0.5×2.6×20 |
| Přední rám / bull bar (grill=front) | `design/upgrades/grill_front.png` | 71 × 617 × 2022 | 2 vodorovné trubky r0.35 u délka 20 u (y 6.8 a 4, x 23.6), 4 svislé délka 5.6 u (z ±3, ±9.5, y 5.4), 2 šikmé d |
| Zadní mřížka (grill=both) | `design/upgrades/grill_rear.png` | 93 × 216 × 1516 | 6 lamel 0.25×0.25×15 u (y 12.9+0.3i, sklon 0.35 rad) + 4 svislé 0.25×2×0.25 u |
| Zadní světelná lišta (tl=bar) (stock) | `design/upgrades/tail_bar.png` | 20 × 20 × 1769 | emisivní 0.2×0.18×17.5 u, y 12.4 |
| Zadní světla split | `design/upgrades/tail_split.png` | 35 × 121 × 1678 | pouzdro 0.35×1.1×4.2 + svítivá část 0.4×0.35×3.8 u (y 11.6/11.75, z ±6.2 ·w), sklon ±0.08; brzdový bod 0.4×0.7 |
| Zadní světla kulatá | `design/upgrades/tail_round.png` | 30 × 209 × 1809 | 4× válec r0.95 u, délka 0.3, y 11.4, z ±5.4 a ±8 (·w) |
| Zadní světla svislá | `design/upgrades/tail_vertical.png` | 35 × 375 × 1890 | pouzdro 0.35×3.4×1.5 u + svítivá 0.4×3×0.9 u (y 10.8, z ±8.6·w) |
| Koncovky výfuku + difuzor | `design/upgrades/exhaust.png` | 91 × 93 × 1067 | koncovky r0.42 u délka 0.9 u (měřítko 0.7) y 4.35, x -22.6, z ±5.4 (nebo ±4.6/±6.2 s křídlem); difuzor = parts |
| SPZ (přední/zadní) | `design/upgrades/plate.png` | 4689 × 380 × 526 | deska 5.2×1.15 u; zadní x -23.15 y 5.6, přední x 23.2 y 3.3 |
| Sání plástve (intake_honeycomb) | `design/upgrades/intake.png` | 20 × 171 × 1961 | 3 sací otvory: střed (z 0, š 8, v 1.3, y 3.7), boky (z ±8.2, š 3, v 1.2, y 4, otočení 0.35 rad); parts/intake_ |

Další volby tuning-menu (`SAVE.tune[id]`): `wing`, `low` (snížení 0.8·zs), `tint`, `armor` (pancíř, šířka ×1.04), `nos`, `eng`, `gbx`, `turbo`, `aero`, `zkit`, `grill` (none/front/both), `rims` (stock/five/mesh/deep/turbine/split/te/multi – `public/models/parts/rim_*.glb`, jednotkový poloměr 0.95 u), `hl` (stock/led/angel/eye/slim), `tl`, `cal` (barva třmenů), `roof`/`hood`/`mir` (barva dílu), `pat`/`graf` (polepy), `spz` (SPZ text), `sw` (volant).

## J. Nový model od nuly (14.12.2026)

### J0. Pravítko: vrcholy starého koncept.glb (`blender/cars/ruler_measure.py`)
Starý model jen jako pravítko (délka 4650 mm). Kola: přední osa f 992, z 400, R 396; zadní f 3743, z 420, R 420; rozchod ~1700.

| f | top z (osa) | max ½ šířka | ½ š @z300 | @500 | @700 | @900 | @1050 | min z |
|---|---|---|---|---|---|---|---|---|
| 0 | 548 | 695 | 537 | 504 | – | – | – | 149 |
| 150 | 623 | 867 | 752 | 744 | – | – | – | 139 |
| 300 | 680 | 970 | 969 | 966 | 657 | – | – | 136 |
| 450 | 750 | 1010 | 1010 | 1003 | 957 | – | – | 130 |
| 600 | 793 | 1033 | 1027 | 1032 | 1018 | – | – | 129 |
| 750 | 830 | 1034 | – | – | 1034 | – | – | 129 |
| 900 | 851 | 1035 | – | – | – | 863 | – | 130 |
| 1050 | 876 | 1035 | – | – | – | 946 | – | 131 |
| 1200 | 890 | 1035 | – | – | 1034 | 941 | – | 131 |
| 1350 | 971 | 1034 | 1022 | 1031 | 1034 | 931 | – | 132 |
| 1500 | 1016 | 1013 | 1009 | 1010 | 1000 | 914 | 294 | 133 |
| 1650 | 1084 | 990 | 990 | 962 | 974 | 852 | 667 | 134 |
| 1800 | 1145 | 992 | 992 | 953 | 960 | 851 | 702 | 136 |
| 1950 | 1184 | 979 | 979 | 952 | 956 | 837 | 697 | 138 |
| 2100 | 1222 | 989 | 989 | 942 | 942 | 837 | 698 | 138 |
| 2250 | 1243 | 996 | 996 | 929 | – | 836 | 692 | 139 |
| 2400 | 1256 | 979 | 979 | – | 930 | 834 | 682 | 139 |
| 2550 | 1257 | 994 | 994 | 910 | 919 | 831 | 680 | 139 |
| 2700 | 1253 | 993 | 993 | 890 | 912 | 828 | 664 | 140 |
| 2850 | 1247 | 1011 | 1011 | 997 | 897 | 843 | 660 | 140 |
| 3000 | 1237 | 1028 | 1028 | 1020 | 998 | 862 | 646 | 141 |
| 3150 | 1220 | 1049 | 1045 | 1049 | 1029 | 895 | 670 | 141 |
| 3300 | 1182 | 1065 | 1062 | 1065 | 1052 | 911 | 705 | 142 |
| 3450 | 1163 | 1065 | – | – | 1063 | 970 | 705 | 142 |
| 3600 | 1121 | 1064 | – | – | – | 975 | 660 | 145 |
| 3750 | 1084 | 1064 | – | – | – | 988 | 627 | 147 |
| 3900 | 1054 | 1062 | – | – | – | 998 | 540 | 149 |
| 4050 | 1011 | 1056 | – | – | 1056 | 970 | 455 | 151 |
| 4200 | 983 | 1053 | 1041 | 1051 | 1027 | 935 | – | 156 |
| 4350 | 963 | 1000 | 879 | 1000 | 983 | 901 | – | 173 |
| 4500 | 929 | 870 | 834 | 660 | 777 | 831 | – | 193 |
| 4650 | 913 | 656 | 656 | 511 | 486 | 470 | – | 283 |

### J1. Nový návrh (generátor `blender/cars/koncept_loft.py`, tabulky WPLAN / ZT / TOPW / TOPZ / BELT / ZMAXW)
- 4650 × 2130 × 1180 mm, střední motor; střecha 1176 @ f 2250, čelní sklo f 1300–1950, boční okno f 1700–3150.
- Kola: přední f 990, z 360, pneu R 358 (oblouk 382); zadní f 3745, z 378, R 376 (oblouk 400); rozchod 1710 / 1700.
- Půdorys: přední blatníky ½ 1042, kabina 942, zadní boky 1070 (coke bottle).
- Nos: čepička 560 mm, profil NOSEP (špička z 220–300); záď: čepička 350 mm, profil TAILP.
