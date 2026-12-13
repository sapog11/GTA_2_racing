# Panzer – pancíř a štíty (zadání na kreslení a měření)

Ve hře je pancíř v tuningu (`armor` 1 = „Pancéřování“, 2 = „Těžký pancíř“) a dnes je to **ploché desky z raycastů** (`armorFit` v `r3.js`: 4×12 desky dveří, přední a zadní štít, bull bar). Cíl: zpracovat jako **mohutný, zajímavý panzer** s detailem a hranami, ne ploché krabice.

## 1. Koncept „Ústecký pancíř“
Svařovaný, necky pospojovaný z hrubých ocelových plechů, namontovaných na šroubech/nýtech **přes mezeru 25 mm** (vidět stín a distanční šrouby). Vše má **zkosené hrany (fazeta)**, nýtované okraje a oděrky na hranách. Barva = barva auta, matně, oděrky ukazují kov.

### Úroveň 1 – Pancéřování (+50 % zdraví)
1. **Přední štít (čelo)**: dvoudílný zalomený plech – horní díl sklon 55° od svislice přes masku a světla (štěrbiny 60×18 mm před světly), spodní díl sklon 25°; mezi nimi vodorovný **hřbet** (žebro 40 mm). Nýty Ø16 mm po 70 mm.
2. **Bull bar**: dvě trubky Ø60 mm (dolní a horní), 2 svislé vzpěry, odnímatelné **tažné oko** uprostřed, zkosené konce.
3. **Dveřní desky**: tři panely mezi oblouky kol (před B-sloupkem, za ním, práh) se **zalomením uprostřed** (V-profil 8°), mezi nimi svislé výztuhy; kolem klik **vybrání** 160×60 mm.
4. **Zadní štít**: nízký, 3 části, s **otvory pro světla** (mřížka 4 štěrbiny).
5. **Spodní kryt (skid plate)**: pod motorem 700×500 mm, 3 šrouby.

### Úroveň 2 – Těžký pancíř (2× zdraví, velký štít)
Vše z úrovně 1, navíc:
1. **Kapota – „šupiny“**: 5 řad překrývajících se plíšků (po 260×180 mm), překryv 40 mm, jako šupinatý krunýř; na kapotě **střešní okénko** (průzor).
2. **Skla**: **žaluzie/mříže** – čelní sklo vodorovné lamely 40 mm s 30 mm mezerou (výhled se zachová), boční okna **štěrbina** 90 mm, zadní sklo klec z trubek 25 mm.
3. **Střecha**: plechová střecha se **žebrováním** (3 podélná žebra) + **průlez/poklop** Ø420 mm s pantem.
4. **Kolové kryty**: **celé disky** (kryty kol) přes disky – konvexní „talíře“ Ø(2×R kola) × 0.8 s 12 šrouby po obvodu (při jízdě se neotáčí).
5. **Reaktivní destičky**: cihličky 120×80×20 mm na dveřích (rastr 4×8), v barvě auta tmavší o 20 %.
6. **Náraz-klín**: přední klín (ram) – 2 šikmé lopaty, **tupé** (žádné ostré hroty – bez zraňování), vpředu 2 oka na lana.
7. **Zadní zásoba**: rezervní kolo/kanystr (válec 380×200 mm) na zádi, držák s popruhy.

## 2. „Štítky“ (štíty/desky) – jak nebýt plochý
Typy desek (každý jako samostatný díl, název `Armor_<typ>_<n>`):
| typ | tvar | tloušťka (model) | zkosení | nýty |
|---|---|---|---|---|
| `Plate_fold` | zalomený 2 plochy (V 8°) | 12 mm | 18 mm / 45° | Ø16, rozteč 70 |
| `Plate_scale` | překrývající se šupiny | 6 mm každá | 10 mm | bez, přehyb |
| `Plate_slat` | lamely (žaluzie) | 8 mm | 6 mm | Ø10 po 120 |
| `Plate_disc` | konvexní kryt kola | 10 mm | 12 mm | Ø14×12 |
| `Plate_brick` | cihličky reaktivní | 20 mm | 4 mm | 2 šrouby |
Všechny: odsazení **25 mm** od karoserie, vlastní oděrky (maska hran), svařovací **švy** (pás 12 mm s texturou vlnek).
Materiál: `steel_painted_worn` (barva auta) + hrany `steel_dark`; nýty `chrome`/`steel_brushed`. Viz `design/materials/MATERIALS.md`.

## 3. Měření pro implementaci
Rozměry jsou odvozeny z reálných rozměrů modelu (GLB, mm): **B** = šířka karoserie bez zrcátek (≈ šířka se zrcátky − 260), **H** = výška, **L** = délka, **wb** = rozvor, **R** = poloměr pneu. Hodnoty jsou **orientační (±5 %)**; po finálním modelu změřit na něm (`armorFit` počítá z bounding boxu).

Vzorce (z nulového bodu = předek, osa auta uprostřed, země = 0):
- přední štít: výška 0.12…0.52·H, šířka 0.86·B, předsazení od karoserie 25 mm
- bull bar: trubky ve výškách 0.18·H a 0.30·H, šířka 0.78·B, Ø60 mm
- dveřní desky: z od (L−wb)/2 + 1.25·R do (L−wb)/2 + wb − 1.25·R, výška 0.22…0.42·H
- zadní štít: výška 0.14…0.30·H, šířka 0.76·B
- kapota (šupiny): délka 0.24·L, šířka 0.62·B
- střecha (poklop): šířka 0.55·B, délka 0.28·L
- kryty kol: Ø = 2·R·0.92, odsazení 40 mm od disku

| auto | L | B (bez zrc.) | H | rozvor | R | dveře z od…do | bull bar šířka | trubky y₁/y₂ | kapota d×š | střecha š×d |
|---|---|---|---|---|---|---|---|---|---|---|
| bavorak | 4471 | 1752 | 1365 | 2559 | 371 | 1420…3051 | 1367 | 246/410 | 1073×1086 | 964×1252 |
| imprezka | 4340 | 1685 | 1437 | 2489 | 370 | 1388…2952 | 1314 | 259/431 | 1042×1045 | 927×1215 |
| felda | 3855 | 1667 | 1497 | 2387 | 316 | 1129…2726 | 1300 | 269/449 | 925×1034 | 917×1079 |
| supka | 4520 | 1816 | 1352 | 2493 | 384 | 1493…3026 | 1416 | 243/406 | 1085×1126 | 999×1265 |
| civka | 4000 | 1618 | 1324 | 2389 | 336 | 1226…2774 | 1262 | 238/397 | 960×1003 | 890×1120 |
| dzip | 4389 | 1799 | 1934 | 2433 | 414 | 1496…2894 | 1403 | 348/580 | 1053×1115 | 989×1229 |
| krosik | 4300 | 1729 | 1620 | 2526 | 364 | 1342…2958 | 1349 | 292/486 | 1032×1072 | 951×1204 |
| koncept | 4656 | 1890 | 1257 | 2757 | 395 | 1443…3213 | 1474 | 226/377 | 1117×1172 | 1040×1304 |
| golfik | 4149 | 1709 | 1454 | 2511 | 362 | 1272…2878 | 1333 | 262/436 | 996×1060 | 940×1162 |
| traffic_kombi | 4632 | 1751 | 1716 | 2736 | 342 | 1375…3256 | 1366 | 309/515 | 1112×1086 | 963×1297 |
| traffic_taxi | 4800 | 1952 | 1784 | 2682 | 421 | 1585…3215 | 1523 | 321/535 | 1152×1210 | 1074×1344 |
| traffic_police | 4800 | 1788 | 1593 | 2804 | 350 | 1435…3364 | 1395 | 287/478 | 1152×1109 | 983×1344 |
| traffic_jeep | 4389 | 1799 | 1934 | 2433 | 414 | 1496…2894 | 1403 | 348/580 | 1053×1115 | 989×1229 |
| traffic_sedan | 4596 | 1736 | 1482 | 2544 | 335 | 1445…3151 | 1354 | 267/445 | 1103×1076 | 955×1287 |
| traffic_mini | 3600 | 1677 | 1543 | 2303 | 285 | 1005…2595 | 1308 | 278/463 | 864×1040 | 922×1008 |
| traffic_mpv | 4500 | 1862 | 1752 | 2656 | 330 | 1334…3166 | 1452 | 315/526 | 1080×1154 | 1024×1260 |

(mm; B a H z měření GLB, rozvor u 8 aut z `design/cars/<id>_parts.json`, u ostatních odhad 0.6·L; R z `tools/clean/cars.py`.)

## 4. Co ještě chybí
- Reálný tvar karoserie pod deskami – desky se mají klást **raycastem** na hotový model (jak dělá `armorFit`) a doplnit fazetami, ne boxy.
- Rozměry kapoty a střechy – z čistých výkresů (`design/blueprints/<id>_clean.png`), přesné hodnoty po dokončení Blender rozdělení dílů.
- Kolizní model se pancířem se nemění (jen vizuál).
- Ověřit na zařízení (výkon: celý pancíř ≤ 6 k trojúhelníků na auto).
