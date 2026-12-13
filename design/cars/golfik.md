# ТЗ: Golfík IV GTI (`golfik`)

> Живой документ. Любое новое число или изменение — дописывать сюда и добавлять строку в «История». Листы деталей: `design/blueprints/golfik_parts/`, замер: `tools/blueprint.html?id=golfik&an=1` (глубина) и `&col=side|front|rear` (текстура), генерация листов: `tools/parts.html`.

**Прототип:** VW Golf IV (3dv.). Размеры в таблице «прототип» – orientační (ověřit).

## A. Automaticky změřeno z modelu `public/models/cars/ai/golfik.glb` (hloubkové mapy + textura, ±10–20 mm)

Souřadnice: **z = vzdálenost od předního konce (mm), výška od země, x od osy auta** (u bokorysu v listech je předek vpravo).

| veličina | model | prototyp (VW Golf IV (3dv.)) |
|---|---|---|
| délka | 4149 | 4149 |
| šířka se zrcátky | 1969 | 1735 (bez zrcátek) |
| šířka karoserie bez zrcátek (max, y<850) | 1752 | 1735 |
| výška | 1454 | 1440 |
| rozvor | 2511 (prototyp); model: osy kol viz níže | 2511 |
| kolej | – | 1513 / 1494 |
| pneu / disky | viz kolo | 205/55 R16 (GTI 225/45 R17) / 6.5–7.5J ×16/17, 5×100 |

**Kolo (model):** poloměr pneu 362 mm, šířka 337 mm, poloměr disku None mm; osy (z od předku, výška): [[893, 363], [896, 361], [3398, 362], [3403, 362]]

### Úhly a rozdělení horní linie (osa auta)

| díl | z od–do | výška od–do | délka po ploše | úhel | šířka (začátek → konec, max) | vzepětí ±300 / ±500 |
|---|---|---|---|---|---|---|
| Kapota | 250–1150 | 826→1012 | 889 | 12.4° | 1414 → 1406 (max 1523) | 6.6 / 25.3 |
| Čelní sklo (plocha po ose) | 1150–1950 | 1001→1382 | 799 | 28.6° | 1513 → 1223 (max 1513) | 15.4 / 46.5 |
| Střecha | 1950–3700 | 1398→1398 | 1756 | -0.0° | 1194 → 1032 (max 1194) | 9.6 / 28.7 |
| Zadní sklo (plocha po ose) | 3700–4050 | 1390→1021 | 453 | -55.9° | 554 → 881 (max 996) | 25.6 / 82.7 |

Vrchol střechy: z=2700, výška 1454. Čelní sklo začíná z=1150, končí z=1950; zadní sklo z=3700–4050.

### Boční okna (z textury, obrys v listech `7x_okno_boc`)

| okno | z od–do | výška od–do | šířka × výška |
|---|---|---|---|
| 1 | 1577–2643 | 888–1428 | 1066 × 540 |
| 2 | 2651–3521 | 919–1426 | 870 × 507 |

### Čelní / zadní sklo, světla, zrcátka (pohled zepředu/zezadu; x od osy)

| prvek | x od–do | výška od–do | šířka × výška |
|---|---|---|---|
| čelní sklo | -727…714 | 962–1411 | 1441 × 449 |
| zadní sklo | -620…619 | 969–1394 | 1239 × 425 |
| přední světlo (jedno) | -713…-618 | 613–737 | 95 × 124 |
| zadní světlo (jedno) | 403…785 | 714–930 | 382 × 216 |

### Nárazníky

- přední: výška do 625 mm, šířka 1725 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 13, '500': 50, '700': 126}
- zadní: výška do 575 mm, šířka 1725 mm, vypouklost v půdorysu (výška 500): {'0': 0, '300': 11, '500': 16, '700': 87}

### Šířka karoserie podél délky (polovina, bez zrcátek, mm)
z200:756, z400:801, z600:863, z800:870, z1000:870, z1200:863, z1400:854, z1600:858, z1800:862, z2000:866, z2200:866, z2400:866, z2600:865, z2800:862, z3000:847, z3200:876, z3400:876, z3600:868, z3800:817, z4000:747

### Náklon bočnice (polovina šířky v rovině vrcholu střechy: výška → polovina šířky)
300:825, 400:816, 500:841, 600:864, 700:852, 800:837, 900:794, 1000:749, 1100:716, 1200:669, 1300:607, 1400:550

### Konvexnost čel (z od nejvyššího bodu středu, mm)
{'front': {450: {0: 0, 300: 15, 500: 57, 700: 136}, 550: {0: 0, 300: 17, 500: 56, 700: 131}}, 'rear': {450: {0: 0, 300: 11, 500: 32, 700: 105}, 550: {0: 0, 300: 10, 500: 5, 700: 75}}}

## B. Listy dílů (`design/blueprints/golfik_parts/`)

| list | díl | ks | rozměr (š × v, mm) | poznámka |
|---|---|---|---|---|
| 04_kapota | Kapota | 1× | 889 × 1524 | rozvinutý půdorys po ploše: délka 889 mm, šířka 1414→1406 mm (max 1523), sklon 12.4°, vzepětí 6.6/25.3 mm (±300/±500);  |
| 05_celni_sklo_plocha | Čelní sklo (plocha po ose) | 1× | 799 × 1512 | rozvinutý půdorys po ploše: délka 799 mm, šířka 1513→1223 mm (max 1513), sklon 28.6°, vzepětí 15.4/46.5 mm (±300/±500);  |
| 06_strecha | Střecha | 1× | 1756 × 1194 | rozvinutý půdorys po ploše: délka 1756 mm, šířka 1194→1032 mm (max 1194), sklon -0.0°, vzepětí 9.6/28.7 mm (±300/±500);  |
| 07_zadni_sklo_plocha | Zadní sklo (plocha po ose) | 1× | 453 × 996 | rozvinutý půdorys po ploše: délka 453 mm, šířka 554→881 mm (max 996), sklon -55.9°, vzepětí 25.6/82.7 mm (±300/±500);  |
| 08_vicko_hatch | Víko kufru (hatchback) | 1× | 1650 × 655 | vnitřní obrys = zadní sklo (díl 05) |
| 09_naraznik_predni | Přední nárazník (souměrný) | 1× | 1752 × 400 | souměrné podle osy auta (čerchovaná); otvory: mřížka, spodní mřížka, 2× mlhovky |
| 10_naraznik_zadni | Zadní nárazník (souměrný) | 1× | 1752 × 372 | obrys souměrný; výřez výfuku (Ø≈90 mm) je jen vpravo, x≈1355–1525 mm |
| 13_maska | Maska chladiče (souměrná) | 1× | 778 × 106 |  |
| 14_spodni_mrizka | Spodní mřížka (souměrná) | 1× | 640 × 52 |  |
| 19_vyfuk | Koncovka výfuku (2 trubky) | 1× | 170 × 95 | kryt 170 × 95 mm, 2 trubky Ø 75 mm; osa x=1392 / 1470 mm od boku, výška osy 262 mm; vpravo (po směru jízdy) |
| 20_spz | Registrační značka (přední i zadní) | 2× | 520 × 110 | EU značka 520 × 110 mm; zadní: x 724–1244 mm, y 450–560 mm (vystředěno 984) |
| 21_spoiler_strecha | Střešní spoiler (zadní) | 1× | 1000 × 115 | půdorys 1000 × 115 mm, výška profilu 40 mm; umístění: zadní horní hrana střechy, x≈384 mm od zádi |
| 22_klika | Vnější klika dveří | 2× | 150 × 45 | 150 × 45 mm; poloha: x 1705 mm od zádi, výška 795 mm |
| 23_stirace | Stěrače (řidič / spolujezdec) | 2× | 580 × 62 | 580 mm a 470 mm – orientační podle prototypu |
| 24_volant | Volant | 1× | 370 × 370 | Ø 370 mm, věnec 30 mm, náboj Ø 90 mm, 3 paprsky; orientační podle prototypu |
| 25_palubni_deska | Palubní deska (pohled zepředu) | 1× | 1400 × 380 | 1400 × 380 mm; přístrojový štít 420 × 150, 3 větrací mřížky 90 × 45, středový panel 200 × 140, odkládací schránka 330 × 190; orientační |
| 26_sedadlo | Přední sedadlo (profil) | 2× | 665 × 840 | sedák 480 × 110 mm, opěradlo sklon ≈ 105° (výška 640 mm), opěrka hlavy 90 × 200 mm; šířka sedadla 500 mm; orientační |
| 27_zadni_lavice | Zadní lavice (3 místa) | 1× | 1300 × 720 | sedák 1300 × 100 × 450 hloubka; opěradlo 1300 × 520 mm; orientační podle prototypu |
| 28_stredova_konzole | Středová konzole (shora) | 1× | 200 × 720 | 200 × 720 mm, přehazovačka páka Ø 30, výška 180 mm; ruční brzda; orientační |
| 30_celni_sklo | Čelní sklo (pohled zepředu) | 1× | 1441 × 449 | průmět: šířka 1441 mm (dole/nahoře viz obrys), výška 962–1411 mm |
| 31_zadni_sklo | Zadní sklo (pohled zezadu) | 1× | 1239 × 425 | průmět: šířka 1239 mm (dole/nahoře viz obrys), výška 969–1394 mm |
| 40_svetlo_predni | Přední světlo (pár L+P, souměrně) | 2× | 1426 × 124 | jedno: 95 × 124 mm, x -713…-618 od osy, výška 613–737 mm (z textury) |
| 42_svetlo_zadni | Zadní světlo (pár L+P, souměrně) | 2× | 1570 × 216 | jedno: 382 × 216 mm, x 403…785 od osy, výška 714–930 mm (z textury) |
| 50_kolo | Kolo (pneu + disk) | 4× | 724 × 724 | pneu r 362 mm, šířka 337 mm, disk r 261 mm, náboj r 72 mm; osy od předku: z 893/v 363, z 896/v 361, z 3398/v 362, z 3403/v 362 |
| 60_naraznik_predni | Přední nárazník | 1× | 1725 × 450 | výška 150–625 mm, vypouklost v půdorysu (výška 500): ±300 mm: 13, ±500 mm: 50, ±700 mm: 126 |
| 61_naraznik_zadni | Zadní nárazník | 1× | 1725 × 400 | výška 150–575 mm, vypouklost v půdorysu (výška 500): ±300 mm: 11, ±500 mm: 16, ±700 mm: 87 |
| 71_okno_boc | Boční okno 1 (z textury) | 2× | 1066 × 540 | poloha od předku: z 1577–2643 mm, výška 888–1428 mm; obrys z textury modelu |
| 72_okno_boc | Boční okno 2 (z textury) | 2× | 870 × 507 | poloha od předku: z 2651–3521 mm, výška 919–1426 mm; obrys z textury modelu |
| 74_dvere | Dveře 1 (odvozeno z okna) | 2× | 1066 × 1098 | obrys okna + spodní hrana 330 mm (práh); hrany dveří odvozené, švy v textuře nejsou |
| 75_dvere | Dveře 2 (odvozeno z okna) | 2× | 870 × 1096 | obrys okna + spodní hrana 330 mm (práh); hrany dveří odvozené, švy v textuře nejsou |

## 5. Přední čelo – rozestupy (pohled zepředu, x od boku auta, y od země)
| prvek | x od–do | šířka | y od–do | výška |
|---|---|---|---|---|
| přední světlo L | 285–583 | 298 | 600–729 | 129 |
| přední světlo P | 1385–1683 | 298 | 600–729 | 129 |
| horní mřížka (maska) | 595–1373 | 778 | 607–713 | 106 |
| dolní mřížka | 610–1358 | 748 | 285–404 | 119 |
| mlhovka L | 295–585 | 290 | 289–404 | 115 |
| mlhovka P | 1383–1673 | 290 | 289–404 | 115 |
| spodní mřížka | 664–1304 | 640 | 207–259 | 52 |
| zrcátko L | 0–187 | 187 | 885–1054 | 169 |

Mezery: světlo–maska 12 mm; mlhovka–dolní mřížka 25 mm; maska ↔ dolní mřížka (svisle) 203 mm; dolní mřížka ↔ spodní mřížka (svisle) 145 mm; rozteč mlhovek 1088 mm (osy 440 / 1528); rozteč světel 1100 mm (osy 434 / 1534). Nárazník: výška 400 mm (153–553), šířka 1752 mm.


## D. Интерьер (по прототипу Golf IV, orientační)
volant Ø 370; palubní deska 1400 × 380; sedák 480 × 110 × hloubka; opěradlo ≈105°; zadní lavice 1300 × (100+520); středová konzole 200 × 720. Листы 24–28.

## E. Дополнительно (SPZ, výfuk, spoiler, klika, stěrače)
- SPZ 520 × 110 (zadní: x 724–1244, y 450–560)
- výfuk: kryt 170×95 (x 1355–1525, y 215–310), 2 trubky Ø75 (x 1392/1470, y 262)
- střešní spoiler 1000 × 115 × 40
- klika 150 × 45 (x 1705 od zádi, y 795)
- stěrače 580 / 470 (orientační)

## Открытые вопросы
- [x] Интерьер: стиль приборки **old** (Figma-арт `public/art/cockpit/old.webp`) – чертёж `design/cars/interior/palubka_old.png`, зоны в мм в `design/cars/interior/README.md`; 3D-узлы салона – `koncept_z_platform.md`.
Закрыто 2026-12-13:
- [x] Фонари: измерены по текстуре модели (раздел A), а не по прототипу.
- [x] Границы окон: берутся из текстуры (чёрные зоны); двери выведены из окна + нижняя кромка 330 мм (швы в текстуре отсутствуют).
- [x] Радиус шины: **решение – оставить модельный** (343 мм, диск ≈255); прототип 316 мм – только справочно.
- [x] Ширина: кузов без зеркал ≈1730–1752 мм (соответствует прототипу 1735), 1969 мм – со зеркалами.
Остаётся: сверить интерьер (раздел D) с реальным прототипом, если он понадобится; швы дверей/капота появятся только после разбиения в Blender.

## H. Blender-сборка по деталям (2026-12-13, сессия «Дела»)
Скрипты: `blender/cars/golfik/` (см. ниже). Единицы GLB как в старой модели (длина ≈1.0, +X вперёд), детали отдельными объектами.

**Кузов-основа:** снят со старой `golfik.glb` (ретопология куб-сферой 64×6, без полюсов), симметричен по оси, бугры сглажены (зоны: верх стоек A / перед крыши x_зад 1900–2400 z>1200; основание зеркал x_зад 2300–2800, z 780–1180).

**Изменения/уточнения данных:**
| элемент | было | стало (модель) |
|---|---|---|
| лобовое стекло (вид спереди) | асимметричный контур из текстуры (−727…714) | симметричный: ±714 @ z 982, ±620 @ 1243, ±522 @ 1411 |
| заднее стекло | асимметричный контур | симметричный: ±546 @ 977, ±619 @ 1030, ±543 @ 1277, ±494 @ 1336 |
| фары | прямоугольник 298×129 | тот же габарит (|x| 401–699, y 600–729), скругления: внутренние r22, внешние r58, низ поднимается к внешнему краю на 14 мм; ниша −6 мм; 2 рефлектора: |x| 614 (Ø104) и 479 (Ø88), ось y 665 |
| противотуманки | прямоугольник 290×115 | тот же габарит, скругления r35/r45, ниша −25 мм, линза Ø100 по оси |x| 544, y 346 |
| зеркало | 187×169 бокс | обтекаемый корпус: вылет 190 мм от борта, высота 168, глубина 92 (перед выпуклый 62 / зад плоский 30), к краю поднимается на 18 мм, «парус» треугольник у угла окна (x_зад 2520–2640, z 900–1050) |
| спойлер крыши | 1000×115×40 | 1000×115×40 (задняя кромка опущена на 12) |
| ручка двери | 150×45, x 1705 от зада, y 795 | так же (выступ 22 мм) |
| выхлоп | 2× Ø75 справа | 2× Ø74 (внутр. Ø62), вылет 70 мм, y 262 |
| ниши | — | стёкла −8…−10 мм с уплотнителем 4 мм; решётка −30, нижняя −35, щель −30; планки решёток 4+4 шт 12×9 мм |
| щели панелей | — | капот, бамперы, люк, двери, крыша: 3 мм, глубина 5 мм |
| колёса | FR/RR отдельные меши | FR/RR = зеркальные копии FL/RL; обрезки крыла на колёсах удалены (r > 373 мм) |
| стойка A | ступенчатая граница по текстуре | прямая: от угла лобового (|y| 714, z 982, x_зад 2990) до угла крыши (|y| 522, z 1411, x_зад 2230), ширина стойки 80 мм, цвет кузова |
| контуры стёкол | по текстуре впритык к стойкам | сдвинуты внутрь: боковые −28 мм, лобовое −32, заднее −30 (остаётся рамка кузова) |
| шины | обрезки старой шины | новая шина вращением профиля: Ø686 (R 343), диск R 262, ширина 220, скругление боковин; колёсные обрезки r > 268 мм удалены |
| фары/ПТФ внутри | хром-«глаза» | плоские отражатели Ø104/Ø88 с линзой Ø29/Ø25, стекло-рассеиватель матовое серое |
| краска по умолчанию в рендерах | — | красная (#9e0d10 эквив.), матовее (roughness 0.4) |

## I. Решётки (чертёж, вид спереди; x от оси, y от земли, глубина от лицевой плоскости бампера)
Все решётки повторяют изгиб бампера по ширине (смещение по глубине снимается с поверхности каждые 10 мм). За каждой стоит матово-чёрная подложка (на 1 мм перед дном ниши), чтобы не было видно старой поверхности. Рамки и планки тёмно-серые сатин (#1c1c1f), подложка почти чёрная (#020202), поэтому планки читаются.
| решётка | габарит | рамка | наполнение | глубина |
|---|---|---|---|---|
| верхняя (maska) | 778 × 106, x ±389, y 607–713 | кольцо 10 мм, глубина 22, лицо на −2 мм | 4 горизонтальные планки 12 мм (шаг 21,5), глубина 16, скруглены; 2 вертикальные стойки 10 мм на x ±130, глубина 14; без эмблемы | ниша −30 |
| нижняя (в бампере) | 748 × 119, x ±374, y 285–404 | кольцо 8 мм, глубина 20 | соты: ячейка 30 мм (под ключ), стенка 4 мм, глубина 14, ряды со сдвигом ½ | ниша −35 |
| нижняя щель (губа) | 640 × 52, x ±320, y 207–259 | кольцо 7 мм, глубина 18 | 2 планки 8 мм, глубина 12 | ниша −30 |
| противотуманки | 290 × 115, |x| 401–689, y 289–404 | ниша со скруглениями r35/r45 | линза Ø100 + ободок Ø100×4 | ниша −25 |

**Ручки дверей:** 150 × 45 мм, задний край двери: x_зад 1705 (центр), y 795, выступ 22 мм (исправлено: в первой сборке стояли у переднего края двери).

### Шаг 5 (2026-12-13): пропорции и фонари
| элемент | было | стало |
|---|---|---|
| перед | лицевая часть низкая («приплюснутый») | верх лицевой части поднят до +40 мм к носу (плавно от x_зад 3150, выше z 660); шов капота z 775 |
| фары | |x| 401–699, y 600–729 | y 600–765 (выше на 36), скругления r24/r62; рефлекторы Ø120/Ø100 на y 682 |
| верхняя решётка | y 607–713 | y 607–748, 4 планки 13 мм (шаг 30), стойки 10 мм |
| стойка A | 80 мм | 55 мм; рамка двери доходит до стойки без зубцов |
| лобовое стекло | контур −32 мм | −12 мм (больше стекла, меньше металла) |
| заднее боковое стекло | верх у крыши | верх опущен на 60 мм (z>1200) |
| задние фонари | плоский прямоугольник 382×216 | скругления r40 (внутр.)/r26 (внешн.), заподлицо; 2 круглых элемента Ø112 (|x| 690) и Ø100 (|x| 515) на y 838, тёмно-красные с ободком 10 мм; белая полоса заднего хода |x| 430–600, y 728–768 |

## История
| дата | что изменено |
|---|---|
| 2026-12-13 | Полный автозамер: размеры, углы, выпуклости, окна/фонари из текстуры, листы деталей |
| 2026-12-13 | Прямые стойки A (80 мм), стёкла сдвинуты внутрь, новые шины Ø686×220, плоские отражатели фар (раздел H) |
| 2026-12-13 | Решётки чётче: по изгибу бампера, чёрные подложки, планки 12 мм, соты 30/4 мм; рамка передней двери вокруг окна (верх стекла −70 мм); крылья и задние боковины отдельными деталями; подкрылки 110 мм |
| 2026-12-13 | Чертёж решёток (раздел I), ручки дверей перенесены к заднему краю двери |
| 2026-12-13 | Blender-сборка по деталям: симметричные стёкла, скруглённые фары/ПТФ, обтекаемые зеркала, ниши, щели, спойлер/ручки/выхлоп по ТЗ (раздел H) |

<!-- UPGRADES -->
## J. Новая сборка с нуля по сечениям (2026-12-13, генератор `blender/cars/golfik_loft.py`)
Старая модель (golfik.glb) больше не режется. Кузов строится заново: 65 поперечных сечений, каждое сечение — кривая порог → макс. ширина → линия окон (C) → кромка крыши/капота (D) → центр крыши (E). Детали — целые клетки между линиями сечений, поэтому границы без зубцов. f = мм от переднего края, y — половина ширины, z — от земли.

| величина | значения (f: значение) |
|---|---|
| верх по оси (z) | 0:520, 40:640, 90:745, 160:795, 250:826, 700:925, 1150:1004, 1550:1215, 1950:1392, 2300:1440, 2700:1454, 3200:1440, 3700:1395, 3880:1225, 4050:1021, 4100:940, 4130:820, 4145:680, 4149:600 |
| низ кузова (z) | 0–480: 195–200 (бампер), 1300–3010: 290 (порог), 3800–4100: 260, 4149: 265 |
| линия окон (C), z | 250:790, 1150:935, 1600:895, 2650:905, 3520:925, 4050:960 |
| кромка крыши/капота (D), y / z | 250: 690/805, 1150: 714/982, 1950: 600/1388, 2700: 556/1404, 3700: 516/1360, 4050: 640/990 |
| макс. полуширина (на z≈600) | 200:756, 400:801, 600:840, 800–1000:866, 1400:854, 2000–2400:866, 3000:858, 3200–3400:874, 3600:866, 3800:817, 4000:747 |
| завал борта (доля от макс. ширины по высоте) | 300:.93, 400:.955, 500:.985, 600:1.0, 700:.99, 800:.962, 900:.922, 1000:.875 |
| наклон носа (f < 320) | выше z 480 лицо уходит назад на 0.28 мм на мм высоты, ниже z 330 — на 0.35 (подбородок бампера); вес (1−f/320)^1.5 |
| наклон задка (f > 3990) | выше z 620 дверь наклонена вперёд на 0.12 мм/мм, ниже z 330 — 0.30 |
| арки | окружность R 395 вокруг осей колёс (f 895 и 3400, z 362); край арки задан прямо в сечениях |
| стёкла (клетки C–D / D–E) | переднее боковое f 1600–2610, заднее боковое 2690–3520 (B-стойка 2610–2690 = 80 мм), лобовое 1160–1940, заднее 3720–4040 |
| колёса-ориентир | шина R 343, ширина 220, центр y ±745 |
| нос и задок | лофт идёт от f 250 до 4050; нос и задний торец — отдельные сетки из горизонтальных рядов. Нос: глубина по плану (300→13, 500→50, 700→126 мм от кончика) минус наклон; задок: глубина до 99 мм у бампера, до 8 мм у стекла, профиль (1−u^2.5) |
| детали (клетки сетки) | бампер П: f<480, ряды ниже 600 мм + низ носа; панель фар/решётки: нос, 600 мм…кромка капота; капот: f<1160 над кромкой D; крыло: f 250–1577 до D (стойка A — f 1160–1577 выше линии окон); дверь: f 1577–2643 от порога до D; порог: нижний ряд f 1300–3010; боковина: f 2643–4050; крыша: f 1940–3720 над D; задняя дверь: f>3720 над D + торец 600 мм…верх (углы торца — боковина); бампер З: f>3790 ниже 600 мм |
| зазоры | каждая деталь утоплена по краю: 4 мм вширь, 3 мм вглубь; стёкла 10 мм / 9 мм в рамку |

## F. Modernizace / tuning (design/upgrades/*.png, katalog `design/upgrades/kits.json`)

Platforma Koncept Z: hra staví toto auto na modelu Koncept Z a škáluje ho (`R3.ZB.golfik`): **w = 0.97**, **sx = 0.86**, **sy = 1.14**, třída `hatch`. Přepočet: 1 u (jednotka kitu) = **90.2 mm** podélně, **119.6 mm** svisle, **101.7 mm** příčně (délka auta 4149 mm / 46; výška × sy/sx; šířka × w/sx).

Základní výbava (stock): kit = ['lip', 'skirts'], přední světla `blade`, zadní světla `split`.

| modernizace | list | rozměr na tomto autě (d × v × š, mm) | poznámka |
|---|---|---|---|
| Křídlo GT (wing) | `design/upgrades/wing.png` | 476 × 467 × 1481 | profil: Bézier, tětiva 4.6 u (×0.85 skupina), rozpětí 19.6 u (×0.72·w), úhel -0.1 rad, druhý prvek -0.32 rad;  |
| Ducktail (zadní lipa) | `design/upgrades/duck.png` | 184 × 96 × 1628 | plochý box 2×0.45×16 u, sklon -0.18 rad |
| Prahy (boční lišty) (stock) | `design/upgrades/skirts.png` | 1624 × 72 × 2381 | 2× carbon 18×0.6×0.5 u |
| Sání na kapotě (scoop) | `design/upgrades/scoop.png` | 472 × 167 × 610 | lakovaný box 5×1.1×6 u, sklon -0.06; carbon čelo 0.4×0.8×5 |
| Zástěrky (blatníky) | `design/upgrades/flaps.png` | 36 × 430 × 2381 | 2× 0.4×3.6×3.4 u za zadními koly |
| Kompresor na kapotě (blower) | `design/upgrades/blower.png` | 586 × 693 × 549 | základna 6.5×1.4×5.4, blok 5.6×2.4×4.2, 5 žeber, chrom. sání r1.3/1.5 u v. 2.2, víčko r1.55 v. 0.4 |
| Boční výfuky (pipes) | `design/upgrades/pipes.png` | 1082 × 120 × 2462 | 2× válec r0.5 u, délka 12 u, chrom |
| Rally lišta se světly | `design/upgrades/rally.png` | 225 × 299 × 1323 | lišta 2×1×13 u + 4 světla 0.6×1.8×2.2 u (x .2, y 15.4, z ±1.5/±4.5), emisivní |
| Střešní nosiče (rails) | `design/upgrades/rails.png` | 1443 × 53 × 1190 | 2× 16×0.45×0.5 u |
| Žebřík na střeše | `design/upgrades/ladder.png` | 1326 × 36 × 1119 | 5 příček 0.3×0.3×11 u, rozteč 3.6 u |
| Pancíř (armor) | `design/upgrades/armor.png` | 4239 × 526 × 2507 | boční pláty 3× 7.4×3.4×0.45 u (x -9,-1,7; y 6.2; z ±12.1), nýty r0.18 u po 2.2 u, čelní/zadní pláty 0.5×2.6×20 |
| Přední rám / bull bar (grill=front) | `design/upgrades/grill_front.png` | 63 × 670 × 2035 | 2 vodorovné trubky r0.35 u délka 20 u (y 6.8 a 4, x 23.6), 4 svislé délka 5.6 u (z ±3, ±9.5, y 5.4), 2 šikmé d |
| Zadní mřížka (grill=both) | `design/upgrades/grill_rear.png` | 83 × 234 × 1526 | 6 lamel 0.25×0.25×15 u (y 12.9+0.3i, sklon 0.35 rad) + 4 svislé 0.25×2×0.25 u |
| Zadní světelná lišta (tl=bar) | `design/upgrades/tail_bar.png` | 18 × 22 × 1780 | emisivní 0.2×0.18×17.5 u, y 12.4 |
| Zadní světla split (stock) | `design/upgrades/tail_split.png` | 32 × 132 × 1689 | pouzdro 0.35×1.1×4.2 + svítivá část 0.4×0.35×3.8 u (y 11.6/11.75, z ±6.2 ·w), sklon ±0.08; brzdový bod 0.4×0.7 |
| Zadní světla kulatá | `design/upgrades/tail_round.png` | 27 × 227 × 1821 | 4× válec r0.95 u, délka 0.3, y 11.4, z ±5.4 a ±8 (·w) |
| Zadní světla svislá | `design/upgrades/tail_vertical.png` | 32 × 407 × 1902 | pouzdro 0.35×3.4×1.5 u + svítivá 0.4×3×0.9 u (y 10.8, z ±8.6·w) |
| Koncovky výfuku + difuzor | `design/upgrades/exhaust.png` | 81 × 100 × 1074 | koncovky r0.42 u délka 0.9 u (měřítko 0.7) y 4.35, x -22.6, z ±5.4 (nebo ±4.6/±6.2 s křídlem); difuzor = parts |
| SPZ (přední/zadní) | `design/upgrades/plate.png` | 4184 × 412 × 529 | deska 5.2×1.15 u; zadní x -23.15 y 5.6, přední x 23.2 y 3.3 |
| Sání plástve (intake_honeycomb) | `design/upgrades/intake.png` | 18 × 185 × 1974 | 3 sací otvory: střed (z 0, š 8, v 1.3, y 3.7), boky (z ±8.2, š 3, v 1.2, y 4, otočení 0.35 rad); parts/intake_ |

Další volby tuning-menu (`SAVE.tune[id]`): `wing`, `low` (snížení 0.8·zs), `tint`, `armor` (pancíř, šířka ×1.04), `nos`, `eng`, `gbx`, `turbo`, `aero`, `zkit`, `grill` (none/front/both), `rims` (stock/five/mesh/deep/turbine/split/te/multi – `public/models/parts/rim_*.glb`, jednotkový poloměr 0.95 u), `hl` (stock/led/angel/eye/slim), `tl`, `cal` (barva třmenů), `roof`/`hood`/`mir` (barva dílu), `pat`/`graf` (polepy), `spz` (SPZ text), `sw` (volant).

