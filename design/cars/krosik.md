# ТЗ: Krosík (`krosik`)

> Живой документ. Любое новое число или изменение — дописывать сюда и добавлять строку в «История». Листы деталей: `design/blueprints/krosik_parts/`, общий лист `design/blueprints/krosik.png`, замер: `tools/blueprint.html?id=krosik&an=1` (глубина) и `&col=side|front|rear` (текстура), листы: `tools/parts.html`.
> **Чистый чертёж:** `design/blueprints/krosik_clean.png` (контуры из GLB + замкнутые детали, сетка 50/100 мм) и 3D-таблица деталей `design/cars/krosik_parts.json` (x/y/глубина, контуры в мм, флаг `confirmed`). Генератор: `tools/clean/clean_sheet.py`.

**Прототип:** crossover (orientačně). Размеры прототипа **orientační** (ověřit).

## A. Automaticky změřeno z modelu `public/models/cars/ai/krosik.glb` (hloubkové mapy + textura, ±10–20 mm)

Souřadnice: **z = vzdálenost od předního konce (mm), výška od země, x od osy auta** (u bokorysu v listech je předek vpravo).

| veličina | model | prototyp (crossover (orientačně)) |
|---|---|---|
| délka | 4300 | 4300 |
| šířka se zrcátky | 1989 | 1800 (bez zrcátek) |
| šířka karoserie bez zrcátek (max, y<850) | 1810 | 1800 |
| výška | 1620 | 1600 |
| rozvor | 2650 (prototyp); model: osy kol viz níže | 2650 |
| kolej | – | – |
| pneu / disky | viz kolo | 215/60 R16 / 6.5J ×16, 5×114.3 |

**Kolo (model):** poloměr pneu 364 mm, šířka 264 mm, poloměr disku None mm; osy (z od předku, výška): [[874, 364], [874, 365], [3400, 364], [3399, 365]]

### Úhly a rozdělení horní linie (osa auta)

| díl | z od–do | výška od–do | délka po ploše | úhel | šířka (začátek → konec, max) | vzepětí ±300 / ±500 |
|---|---|---|---|---|---|---|
| Kapota | 200–1150 | 966→1117 | 953 | 9.5° | 1147 → 1561 (max 1649) | 0.1 / -2.4 |
| Čelní sklo (plocha po ose) | 1150–1850 | 1149→1512 | 746 | 29.2° | 1533 → 1211 (max 1533) | 17.5 / 51.7 |
| Střecha | 1850–3850 | 1528→1500 | 1955 | -0.8° | 1246 → 1097 (max 1246) | 8.5 / 5.1 |
| Zadní sklo (plocha po ose) | 3850–4150 | 1492→1236 | 437 | -40.4° | 1008 → 745 (max 1175) | 22.1 / 73.8 |

Vrchol střechy: z=3400, výška 1620. Čelní sklo začíná z=1150, končí z=1850; zadní sklo z=3850–4150.

### Boční okna (z textury, obrys v listech `7x_okno_boc`)

| okno | z od–do | výška od–do | šířka × výška |
|---|---|---|---|
| 1 | 1208–4117 | 1029–1618 | 2909 × 589 |

### Čelní / zadní sklo, světla, zrcátka (pohled zepředu/zezadu; x od osy)

| prvek | x od–do | výška od–do | šířka × výška |
|---|---|---|---|
| čelní sklo | -755…747 | 1093–1620 | 1502 × 527 |
| zadní sklo | -731…731 | 1178–1620 | 1462 × 442 |
| přední světlo (jedno) | -830…-696 | 451–707 | 134 × 256 |
| zadní světlo (jedno) | -249…240 | 846–993 | 489 × 147 |

### Nárazníky

- přední: výška do 620 mm, šířka 1750 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 37, '500': 40, '700': 202}
- zadní: výška do 350 mm, šířka 1750 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 10, '500': 42, '700': 134}

### Šířka karoserie podél délky (polovina, bez zrcátek, mm)
z200:755, z400:864, z600:897, z800:905, z1000:905, z1200:895, z1400:876, z1600:882, z1800:885, z2000:885, z2200:889, z2400:886, z2600:885, z2800:877, z3000:882, z3200:897, z3400:897, z3600:888, z3800:859, z4000:803, z4200:647

### Náklon bočnice (polovina šířky v rovině vrcholu střechy: výška → polovina šířky)
100:872, 200:782, 300:849, 400:858, 500:782, 600:846, 700:872, 800:897, 900:880, 1000:829, 1100:796, 1200:714, 1300:682, 1400:626, 1500:565, 1600:18

### Konvexnost čel (z od nejvyššího bodu středu, mm)
{'front': {450: {0: 0, 300: 27, 500: 65, 700: 158}, 550: {0: 0, 300: 28, 500: 47, 700: 222}}, 'rear': {450: {0: 0, 300: 10, 500: 66, 700: 134}, 550: {0: 0, 300: 11, 500: 45, 700: 143}}}

## B. Listy dílů (`design/blueprints/krosik_parts/`)

| list | díl | ks | rozměr (š × v, mm) | poznámka |
|---|---|---|---|---|
| 04_kapota | Kapota | 1× | 953 × 1648 | rozvinutý půdorys po ploše: délka 953 mm, šířka 1147→1561 mm (max 1649), sklon 9.5°, vzepětí 0.1/-2.4 mm (±300/±500);  |
| 05_celni_sklo_plocha | Čelní sklo (plocha po ose) | 1× | 746 × 1534 | rozvinutý půdorys po ploše: délka 746 mm, šířka 1533→1211 mm (max 1533), sklon 29.2°, vzepětí 17.5/51.7 mm (±300/±500);  |
| 06_strecha | Střecha | 1× | 1955 × 1246 | rozvinutý půdorys po ploše: délka 1955 mm, šířka 1246→1097 mm (max 1246), sklon -0.8°, vzepětí 8.5/5.1 mm (±300/±500);  |
| 07_zadni_sklo_plocha | Zadní sklo (plocha po ose) | 1× | 437 × 1176 | rozvinutý půdorys po ploše: délka 437 mm, šířka 1008→745 mm (max 1175), sklon -40.4°, vzepětí 22.1/73.8 mm (±300/±500);  |
| 30_celni_sklo | Čelní sklo (pohled zepředu) | 1× | 1502 × 527 | průmět: šířka 1502 mm (dole/nahoře viz obrys), výška 1093–1620 mm |
| 31_zadni_sklo | Zadní sklo (pohled zezadu) | 1× | 1462 × 442 | průmět: šířka 1462 mm (dole/nahoře viz obrys), výška 1178–1620 mm |
| 40_svetlo_predni | Přední světlo (pár L+P, souměrně) | 2× | 1660 × 256 | jedno: 134 × 256 mm, x -830…-696 od osy, výška 451–707 mm (z textury) |
| 42_svetlo_zadni | Zadní světlo (pár L+P, souměrně) | 2× | 498 × 147 | jedno: 489 × 147 mm, x -249…240 od osy, výška 846–993 mm (z textury) |
| 50_kolo | Kolo (pneu + disk) | 4× | 728 × 728 | pneu r 364 mm, šířka 264 mm, disk r 262 mm, náboj r 73 mm; osy od předku: z 874/v 364, z 874/v 365, z 3400/v 364, z 3399/v 365 |
| 60_naraznik_predni | Přední nárazník | 1× | 1750 × 450 | výška 150–620 mm, vypouklost v půdorysu (výška 500): ±300 mm: 37, ±500 mm: 40, ±700 mm: 202 |
| 61_naraznik_zadni | Zadní nárazník | 1× | 1750 × 200 | výška 150–350 mm, vypouklost v půdorysu (výška 500): ±300 mm: 10, ±500 mm: 42, ±700 mm: 134 |
| 71_okno_boc | Boční okno 1 (z textury) | 2× | 2909 × 589 | poloha od předku: z 1208–4117 mm, výška 1029–1618 mm; obrys z textury modelu |
| 74_dvere | Dveře 1 (odvozeno z okna) | 2× | 2909 × 1288 | obrys okna + spodní hrana 330 mm (práh); hrany dveří odvozené, švy v textuře nejsou |
## G. План детализации решёток и мелких деталей (заранее, как у Golfík)

Golfík: решётки/габариты вносит другая сессия (не дублировать). Для этой машины заранее подготовлен список; **числа вписать в таблицу ниже по мере замера** (по тому же методу: `tools/blueprint.html?id=krosik&solo=front|rear|side` + `&col=` для текстуры, `tools/parts.html` для листа).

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
Листы: `design/blueprints/krosik_parts/80…87_*.png`. Пары симметричны относительно x=0 (кроме 86, 87).

| деталь | размеры (мм) | положение | лист |
|---|---|---|---|
| нижняя трапециевидная решётка | низ ≈1148, верх ≈853, высота 219; ≈4 горизонтальные ламели | y 367–586; ламели y ≈400/430/460/490 | 80 |
| гнездо номера спереди | 457 × 242, выступает над решёткой | x −231…+226, y 367–609 | 80 |
| фары (тонкие, сужаются к оси) | ≈ 408 × 120 | x 405…813, y 850–990 | 81 |
| вертикальные огни/ПТФ в бампере | ≈ 105 × 246, клиновидные | x 695…800, y 458–704 | 82 |
| зеркала | 200 × 156 | x 797…997, y 1054–1210 (ширина с зеркалами 1989); в профиле z 1407–1660 | 83 |
| гнездо номера сзади | 464 × 118 | x −234…+230, y 846–964 | 84 |
| нижние катафоты/ПТФ сзади | 177 × 75 | x 503…680 (справа 539…675), y 390–465 | 84 |
| задние фонари (боковая часть) | ≈ 250 × 38 | x 525…775, y 940–978 | 85 |
| спойлер на крыше | 1058 × 83; длина в профиле ≈646 | x −526…+532, y 1394–1477; z 373–1019 от зада | 86 |
| антенна «акулий плавник» | 40 × 27 | y 1593–1620 | 86 |
| задний стеклоочиститель | 488 × 36 | x −9…+479, y 1190–1226 | 86 |
| ручки дверей | перед. 272 × 81; зад. 248 × 50 | перед. z 2035–2307, y 892–973; зад. z 3009–3257, y 999–1049 | 87 |
| боковой вертикальный воздухозаборник спереди | 56 × 254 | z 241–297, y 461–715 | 87 |
| переднее освещение (профиль) | 532 × 139 | z 89–621, y 842–981 | 87 |
| колёса | r ≈362; центры: перед z ≈875, зад z ≈3392; база по модели ≈2517 (прототип 2650) | ось y ≈368 | – |
| дорожный просвет | низ кузова y ≈279 | | – |

<!-- G-AUTO -->
### Автозамер деталей (g_fill.py; ±15 мм; из текстуры + карты глубины)

**Элементы, видимые спереди** (не окрашенные в цвет кузова; пара = левая+правая, симметрия проверена по оси x):

| # | x от–до | высота от–до | ширина × высота | пара | база между (внутр. края) | отступ от земли |
|---|---|---|---|---|---|---|
| 1 | -994…993 | 1036–1620 | 1987 × 584 | – |  | 1036 |
| 2 | -827…826 | 778–967 | 1653 × 189 | – |  | 778 |
| 3 | -905…903 | 1–855 | 1808 × 854 | – |  | 1 |
| 4 | 690…815 | 449–703 | 125 × 254 | да | 1380 | 449 |

**Элементы, видимые сзади** (не окрашенные в цвет кузова; пара = левая+правая, симметрия проверена по оси x):

| # | x от–до | высота от–до | ширина × высота | пара | база между (внутр. края) | отступ от земли |
|---|---|---|---|---|---|---|
| 1 | -743…742 | 1155–1620 | 1485 × 465 | – |  | 1155 |
| 2 | 797…993 | 1051–1208 | 196 × 157 | да | 1594 | 1051 |
| 3 | -797…797 | 952–1133 | 1594 × 181 | – |  | 952 |
| 4 | -249…240 | 846–993 | 489 × 147 | – |  | 846 |
| 5 | -904…904 | 1–862 | 1808 × 861 | – |  | 1 |

**Карта глубины фасада** (мм от крайней точки носа/кормы вглубь; ноль = самая выступающая точка; чем больше число — тем глубже; строка = высота, столбец = смещение от оси): передняя часть

| výška od země mm | x=0 | x=200 | x=400 | x=600 | x=800 |
|---|---|---|---|---|---|
| 250 | 195 | 195 | 199 | 255 | 530 |
| 300 | 56 | 57 | 73 | 122 | 290 |
| 350 | 11 | 13 | 26 | 80 | 244 |
| 400 | 31 | 55 | 58 | 96 | 269 |
| 450 | 30 | 53 | 68 | 105 | 288 |
| 500 | 9 | 9 | 50 | 113 | 291 |
| 550 | 10 | 10 | 61 | 136 | 283 |
| 600 | 10 | 11 | 26 | 144 | 274 |
| 650 | 1 | 3 | 19 | 133 | 265 |
| 700 | 0 | 2 | 16 | 122 | 257 |
| 750 | 32 | 35 | 49 | 152 | 287 |
| 800 | 73 | 103 | 131 | 196 | 362 |
| 850 | 77 | 124 | 116 | 231 | 443 |
| 900 | 119 | 124 | 146 | 291 | 403 |
| 950 | 206 | 211 | 222 | 320 | 525 |

задняя часть:

| výška od země mm | x=0 | x=200 | x=400 | x=600 | x=800 |
|---|---|---|---|---|---|
| 250 | 2669 | 2669 | 2669 | 1302 | 572 |
| 300 | 917 | 918 | 922 | 504 | 559 |
| 350 | 228 | 227 | 227 | 220 | 409 |
| 400 | 49 | 52 | 67 | 126 | 361 |
| 450 | 19 | 23 | 41 | 139 | 328 |
| 500 | 5 | 9 | 26 | 84 | 326 |
| 550 | 6 | 11 | 30 | 89 | 317 |
| 600 | 3 | 7 | 27 | 84 | 314 |
| 650 | 2 | 6 | 26 | 83 | 311 |
| 700 | 2 | 6 | 26 | 82 | 323 |
| 750 | 69 | 79 | 85 | 109 | 380 |
| 800 | 69 | 74 | 92 | 134 | 387 |
| 850 | 74 | 75 | 103 | 143 | 397 |
| 900 | 86 | 88 | 114 | 152 | 431 |
| 950 | 98 | 99 | 114 | 171 | 512 |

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

Platforma Koncept Z: hra staví toto auto na modelu Koncept Z a škáluje ho (`R3.ZB.krosik`): **w = 1**, **sx = 1**, **sy = 1.2**, třída `hatch`. Přepočet: 1 u (jednotka kitu) = **93.5 mm** podélně, **112.2 mm** svisle, **93.5 mm** příčně (délka auta 4300 mm / 46; výška × sy/sx; šířka × w/sx).

Základní výbava (stock): kit = –, přední světla `slim`, zadní světla `slim`.

| modernizace | list | rozměr na tomto autě (d × v × š, mm) | poznámka |
|---|---|---|---|
| Křídlo GT (wing) | `design/upgrades/wing.png` | 494 × 439 × 1361 | profil: Bézier, tětiva 4.6 u (×0.85 skupina), rozpětí 19.6 u (×0.72·w), úhel -0.1 rad, druhý prvek -0.32 rad;  |
| Ducktail (zadní lipa) | `design/upgrades/duck.png` | 191 × 90 × 1496 | plochý box 2×0.45×16 u, sklon -0.18 rad |
| Prahy (boční lišty) | `design/upgrades/skirts.png` | 1683 × 67 × 2187 | 2× carbon 18×0.6×0.5 u |
| Sání na kapotě (scoop) | `design/upgrades/scoop.png` | 489 × 157 × 561 | lakovaný box 5×1.1×6 u, sklon -0.06; carbon čelo 0.4×0.8×5 |
| Zástěrky (blatníky) | `design/upgrades/flaps.png` | 37 × 404 × 2187 | 2× 0.4×3.6×3.4 u za zadními koly |
| Kompresor na kapotě (blower) | `design/upgrades/blower.png` | 608 × 651 × 505 | základna 6.5×1.4×5.4, blok 5.6×2.4×4.2, 5 žeber, chrom. sání r1.3/1.5 u v. 2.2, víčko r1.55 v. 0.4 |
| Boční výfuky (pipes) | `design/upgrades/pipes.png` | 1122 × 112 × 2262 | 2× válec r0.5 u, délka 12 u, chrom |
| Rally lišta se světly | `design/upgrades/rally.png` | 234 × 280 × 1215 | lišta 2×1×13 u + 4 světla 0.6×1.8×2.2 u (x .2, y 15.4, z ±1.5/±4.5), emisivní |
| Střešní nosiče (rails) | `design/upgrades/rails.png` | 1496 × 49 × 1094 | 2× 16×0.45×0.5 u |
| Žebřík na střeše | `design/upgrades/ladder.png` | 1374 × 34 × 1028 | 5 příček 0.3×0.3×11 u, rozteč 3.6 u |
| Pancíř (armor) | `design/upgrades/armor.png` | 4393 × 494 × 2303 | boční pláty 3× 7.4×3.4×0.45 u (x -9,-1,7; y 6.2; z ±12.1), nýty r0.18 u po 2.2 u, čelní/zadní pláty 0.5×2.6×20 |
| Přední rám / bull bar (grill=front) | `design/upgrades/grill_front.png` | 65 × 628 × 1870 | 2 vodorovné trubky r0.35 u délka 20 u (y 6.8 a 4, x 23.6), 4 svislé délka 5.6 u (z ±3, ±9.5, y 5.4), 2 šikmé d |
| Zadní mřížka (grill=both) | `design/upgrades/grill_rear.png` | 86 × 220 × 1402 | 6 lamel 0.25×0.25×15 u (y 12.9+0.3i, sklon 0.35 rad) + 4 svislé 0.25×2×0.25 u |
| Zadní světelná lišta (tl=bar) | `design/upgrades/tail_bar.png` | 19 × 20 × 1636 | emisivní 0.2×0.18×17.5 u, y 12.4 |
| Zadní světla split | `design/upgrades/tail_split.png` | 33 × 123 × 1552 | pouzdro 0.35×1.1×4.2 + svítivá část 0.4×0.35×3.8 u (y 11.6/11.75, z ±6.2 ·w), sklon ±0.08; brzdový bod 0.4×0.7 |
| Zadní světla kulatá | `design/upgrades/tail_round.png` | 28 × 213 × 1673 | 4× válec r0.95 u, délka 0.3, y 11.4, z ±5.4 a ±8 (·w) |
| Zadní světla svislá | `design/upgrades/tail_vertical.png` | 33 × 381 × 1748 | pouzdro 0.35×3.4×1.5 u + svítivá 0.4×3×0.9 u (y 10.8, z ±8.6·w) |
| Koncovky výfuku + difuzor | `design/upgrades/exhaust.png` | 84 × 94 × 987 | koncovky r0.42 u délka 0.9 u (měřítko 0.7) y 4.35, x -22.6, z ±5.4 (nebo ±4.6/±6.2 s křídlem); difuzor = parts |
| SPZ (přední/zadní) | `design/upgrades/plate.png` | 4336 × 387 × 486 | deska 5.2×1.15 u; zadní x -23.15 y 5.6, přední x 23.2 y 3.3 |
| Sání plástve (intake_honeycomb) | `design/upgrades/intake.png` | 19 × 174 × 1813 | 3 sací otvory: střed (z 0, š 8, v 1.3, y 3.7), boky (z ±8.2, š 3, v 1.2, y 4, otočení 0.35 rad); parts/intake_ |

Další volby tuning-menu (`SAVE.tune[id]`): `wing`, `low` (snížení 0.8·zs), `tint`, `armor` (pancíř, šířka ×1.04), `nos`, `eng`, `gbx`, `turbo`, `aero`, `zkit`, `grill` (none/front/both), `rims` (stock/five/mesh/deep/turbine/split/te/multi – `public/models/parts/rim_*.glb`, jednotkový poloměr 0.95 u), `hl` (stock/led/angel/eye/slim), `tl`, `cal` (barva třmenů), `roof`/`hood`/`mir` (barva dílu), `pat`/`graf` (polepy), `spz` (SPZ text), `sw` (volant).

