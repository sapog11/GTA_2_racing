# ТЗ: Golfík IV GTI (`golfik`)

> Живой документ. Любое новое число или изменение — дописывать сюда и добавлять строку в «История» внизу. Листы деталей: `design/blueprints/golfik_parts/`.

**Статус:** модель `public/models/cars/ai/golfik.glb` = один объект `Body` + 4 колеса. Целевое: разбить на детали из раздела 1 (как у Koncept: ~22 объекта), стекло/дверь/капот — отдельными объектами.

# Seznam dílů a všechna čísla

Zdroj: model `public/models/cars/ai/golfik.glb` (měřeno z hloubkových map, ±10–20 mm) + prototyp VW Golf IV 3dv. (u dílů označených „orientační“).
Čísla = mm, úhly ve stupních. Počátek: **z = 0 u předního nárazníku**, výška od země, osa auta = x 0 (u dílů v pohledu zepředu x = 984 mm od boku).
Listy jednotlivých dílů: `design/blueprints/golfik_parts/NN_*.png`. Generátor: `tools/parts.html`. Souřadnice všech obrysů: `design/blueprints/golfik_parts/spec.json`.

## 1. Seznam dílů (28)
| č. | díl | ks | rozměr (š × v, mm) | poznámka |
|---|---|---|---|---|
| 01 | Dveře (levé, 3dv.) | 2× | 1023 × 807 | vnitřní obrys = okno (díl 02), obdélník = klika |
| 02 | Sklo dveří | 2× | 942 × 418 |  |
| 03 | Zadní boční sklo | 2× | 1025 × 455 |  |
| 04 | Čelní sklo | 1× | 1380 × 950 | šikmá délka 950 mm; horní šířka 1000, dolní 1380 (odhad ±40) |
| 05 | Zadní sklo (hatch) | 1× | 1130 × 433 | šikmá výška 433 mm; horní šířka 1000, dolní 1130 (odhad ±40) |
| 06 | Střecha | 1× | 1290 × 1700 | délka 1700 mm (zadní hrana → čelní příčník); vzepětí ≈ 30 mm |
| 07 | Kapota | 1× | 1450 × 1090 | pohled shora; sklon v profilu: výška 1015 → 720 mm (pokles 295 mm) |
| 08 | Víko kufru (hatchback) | 1× | 1650 × 655 | vnitřní obrys = zadní sklo (díl 05) |
| 09 | Přední nárazník (souměrný) | 1× | 1752 × 400 | souměrné podle osy auta (čerchovaná); otvory: mřížka, spodní mřížka, 2× mlhovky |
| 10 | Zadní nárazník (souměrný) | 1× | 1752 × 372 | obrys souměrný; výřez výfuku (Ø≈90 mm) je jen vpravo, x≈1355–1525 mm |
| 11 | Přední světlo (pár L + P) | 2× | 1398 × 129 | jedno světlo 298 × 129 mm; levé a pravé zrcadlově podle osy auta |
| 12 | Mlhovka (pár L + P) | 2× | 1378 × 115 | jedna mlhovka 290 × 115 mm; levá a pravá zrcadlově podle osy auta |
| 13 | Maska chladiče (souměrná) | 1× | 778 × 106 |  |
| 14 | Spodní mřížka (souměrná) | 1× | 640 × 52 |  |
| 15 | Zrcátko (levé; pravé zrcadlově) | 2× | 187 × 133 |  |
| 16 | Kolo (disk + pneu) | 4× | 686 × 686 | pneu r 343 mm, šířka ≈ 258 mm; disk r 255 mm, náboj r 70 mm (rozměry modelu – prototyp 205/55 R16) |
| 17 | Bok karoserie (obrys s oblouky) | 1× | 4134 × 1296 | zepředu doprava (kapota vpravo); oblouky blatníků r 360 mm kolem os kol (x 758 a 3250 mm, výška osy 342 mm) |
| 18 | Zadní světlo (pár L + P) – podle prototypu | 2× | 1818 × 300 | světlo 240 × 300 mm, vnější hrana skloněna ≈ 4°; příčky = brzda / blinkr / zpátečka; orientační podle prototypu Golf IV |
| 19 | Koncovka výfuku (2 trubky) | 1× | 170 × 95 | kryt 170 × 95 mm, 2 trubky Ø 75 mm; osa x=1392 / 1470 mm od boku, výška osy 262 mm; vpravo (po směru jízdy) |
| 20 | Registrační značka (přední i zadní) | 2× | 520 × 110 | EU značka 520 × 110 mm; zadní: x 724–1244 mm, y 450–560 mm (vystředěno 984) |
| 21 | Střešní spoiler (zadní) | 1× | 1000 × 115 | půdorys 1000 × 115 mm, výška profilu 40 mm; umístění: zadní horní hrana střechy, x≈384 mm od zádi |
| 22 | Vnější klika dveří | 2× | 150 × 45 | 150 × 45 mm; poloha: x 1705 mm od zádi, výška 795 mm |
| 23 | Stěrače (řidič / spolujezdec) | 2× | 580 × 62 | 580 mm a 470 mm – orientační podle prototypu |
| 24 | Volant | 1× | 370 × 370 | Ø 370 mm, věnec 30 mm, náboj Ø 90 mm, 3 paprsky; orientační podle prototypu |
| 25 | Palubní deska (pohled zepředu) | 1× | 1400 × 380 | 1400 × 380 mm; přístrojový štít 420 × 150, 3 větrací mřížky 90 × 45, středový panel 200 × 140, odkládací schránka 330 × 190; orientační |
| 26 | Přední sedadlo (profil) | 2× | 665 × 840 | sedák 480 × 110 mm, opěradlo sklon ≈ 105° (výška 640 mm), opěrka hlavy 90 × 200 mm; šířka sedadla 500 mm; orientační |
| 27 | Zadní lavice (3 místa) | 1× | 1300 × 720 | sedák 1300 × 100 × 450 hloubka; opěradlo 1300 × 520 mm; orientační podle prototypu |
| 28 | Středová konzole (shora) | 1× | 200 × 720 | 200 × 720 mm, přehazovačka páka Ø 30, výška 180 mm; ruční brzda; orientační |

## 2. Hlavní rozměry modelu
| veličina | model | prototyp |
|---|---|---|
| délka | 4149 | 4149 |
| šířka bez zrcátek | ≈ 1730–1752 (poloviny 865–876) | 1735 |
| šířka se zrcátky | 1969 (poloviny 983, zrcátka vyčnívají ~100 mm) | – |
| výška (střecha) | 1454 | 1440 |
| rozvor | 2492 (osy 758 a 3250 od zádi) | 2511 |
| poloměr pneu / disku / náboje | 343 / 255 / 70 | 316 / 203 |
| šířka pneu | ≈ 258 | 205 |
| světlá výška (podlaha) | ≈ 200 | – |
| výška os kol | 342 | – |
| poloměr oblouku blatníku | ≈ 360 | – |

## 3. Úhly sklonu (od vodorovné, z hloubkové mapy shora)
| část | úhel | údaje |
|---|---|---|
| kapota | **≈ 13°** | z 778 mm (z=200) → 963 mm (z=1000); nos: z=100 výška 681 mm, hrana nárazníku z=0 výška 547 mm |
| čelní sklo | **≈ 27,5°** (62,5° od svislice) | z=1200 výška 1001 → z=2000 výška 1410; šikmá délka ≈ 950 mm |
| střecha | vrchol 1454 mm při z=2700; dopředu klesá na 1440 (z=2200), dozadu na 1415 (z=3500) → **≈ 2,8°** dozadu | délka rovné části ≈ 1700 mm |
| zadní sklo | **≈ 51°** (39° od svislice) | z=3700 výška 1397 → z=4000 výška 1021 |
| záď pod sklem | téměř svislá | z=4000..4126, výška 1020 → 620 mm |
| sloupky A (náklon bočnice, „tumblehome“) | **≈ 24,6° od svislice** | polovina šířky 849 mm (y=750) → 574 mm (y=1350) |
| boční stěna pod pasem | skoro svislá | 864 mm (y=600) → 845 mm (y=525) → 812 (y=225) |

## 4. Vypouklosti (rozdíl výšky středu a krajů)
| plocha | střed oproti x = ±200 | ±400 | ±500 | ±600 |
|---|---|---|---|---|
| kapota z=500 | 2,6 | 15 | 29 | 38 |
| kapota z=800 | 3 | 11 | 24 | 32 |
| kapota z=1000 | 0 | 5 | 16 | 24 |
| čelní sklo z=1600 | 6 | 27 | 45 | 71 |
| střecha z=2200 | 5 | 18 | 32 | – |
| střecha z=2700 | 5 | 18 | 30 | – |
| střecha z=3300 | 4 | 17 | 29 | – |

Nárazník (půdorysná vyklenutí, hloubka od nejvyššího bodu středu):
| místo | střed | x=±384 | x=±534 | x=±684 |
|---|---|---|---|---|
| přední nárazník (výška 450–550) | 0 | 28 | 64 | 120 |
| zadní nárazník (výška 450–550) | 0 | 15 | 38 | 93 |

Přední čelo: horní mřížka a světla jsou zasunuty o ≈ 160 mm za špičku nárazníku (z=162 vs 4 mm); dolní mřížka a mlhovky ≈ 70 mm za špičkou (z=68–77).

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

## 6. Zadek
| prvek | rozměr / poloha |
|---|---|
| zadní nárazník | š 1752 × v 372 (248–620 mm) |
| koncovka výfuku | kryt 170 × 95, x 1355–1525, y 215–310; 2 trubky Ø 75, osy x=1392/1470, y=262 |
| SPZ | 520 × 110, x 724–1244, y 450–560 |
| zadní světla (orientační) | 240 × 300 mm, y 640–940, vnější okraje x 75 a 1893 |
| střešní spoiler | 1000 × 115, výška 40 mm |
| rozměry zadního skla | horní šířka 1000, dolní 1130, šikmá výška 433 mm |

## 7. Boční pohled (x od zádi, y od země)
| prvek | souřadnice |
|---|---|
| dveře | x 1540–2535, y 611 → střecha; šířka 1000, výška 807 |
| klika | x 1705, y 795, 150 × 45 |
| práh | x 1130–2890, výška 200–290 |
| zadní boční sklo | x 484–1480, y 940–1380 |
| sloupek B | x 1455–1643 (šířka 190 mm) |

## 8. Interiér (orientační, prototyp Golf IV)
volant Ø 370; palubní deska 1400 × 380; sedák 480 × 110 × hloubka; opěradlo sklon ≈ 105°; zadní lavice 1300 × (100 + 520); středová konzole 200 × 720.

## 9. Co nejde z modelu změřit (doladit v Blenderu)
Okna a dveře jsou v modelu jen **textura na jednom povrchu** (`Body`) – hranice skla/dveří/kapoty tu geometrie nemá; obrysy v listech 01–05, 08 jsou ručně obtažené z bokorysu. Zadní světla a interiér jsou z prototypu, ne z modelu.

## 10. Открытые вопросы / что дописать
- [ ] Сверить размеры фонарей, интерьера и дворников с реальным прототипом (сейчас «orientační»).
- [ ] Границы дверей/капота/багажника уточнить после разбиения в Blender.
- [ ] Радиус шины 343 мм против 316 у прототипа: решить, оставлять ли «большие» колёса.
- [ ] Ширина модели 1969 (с зеркалами) — проверить, что кузов без зеркал = 1735–1752.

## История
| дата | что изменено |
|---|---|
| 2026-12-13 | Первая версия: 28 деталей, углы, выпуклости, расстояния (замер по golfik.glb) |
