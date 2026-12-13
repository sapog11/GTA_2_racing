# Rozměry reálných předloh aut (pro Blender / modely)

**Orientační hodnoty z pamětí/katalogů – před finálním modelem ověřit u výrobce nebo v katalogu (rozptil ±1–2 % podle verze).**
Hra používá vymyšlené názvy a **žádná loga/odznaky/emblémy** – předloha slouží jen pro proporce a rozměry.

Měřítko hry: **≈ 10 px = 1 m** (tile T = 60 px ≈ 6 m). Např. auto 4,2 m ≈ 42 px (`L`), šířka 1,75 m ≈ 18–19 px (`Wd`).

| Herní auto (id) | Předloha | Délka mm | Šířka mm | Výška mm | Rozvor mm | Rozchod př./zad. mm | Pneu (série) | Disk |
|---|---|---|---|---|---|---|---|---|
| golfik – Golfík IV GTI | VW Golf IV (1997–2003) | 4149 | 1735 | 1440 | 2511 | 1513 / 1488 | 205/55 R16 (GTI také 225/45 R17) | 6.5–7J ×16/17, 5×100 |
| bavorak – Bavorák E46 | BMW řady 3 E46 sedan | 4471 | 1739 | 1415 | 2725 | 1480 / 1488 | 205/55 R16 … 225/45 R17 | 7–7.5J ×16/17, 5×120 |
| imprezka – Imprezka WRX | Subaru Impreza WRX (GC8, 1998–2000) | 4340 | 1690 | 1405 | 2520 | 1460 / 1455 | 205/55 R16 (STI 215/45 R17) | 6.5–7J ×16/17, 5×100 |
| felda – Škodovka Felda Turbo | Škoda Felicia (1994–2001) | 3855 | 1635 | 1415 | 2450 | 1385 / 1400 | 165/70 R13 … 185/60 R14 | 5J ×13/14, 4×100 |
| supka – Toyda Supka | Toyota Supra A80 (1993–2002) | 4520 | 1810 | 1265 | 2550 | 1520 / 1535 | př. 235/45 ZR17, zad. 255/40 ZR17 | 8J ×17 / 10J ×17, 5×114.3 |

## Standardní rozměry detailů (veřejné normy – použít při modelování)
- **Pneumatika 205/55 R16:** průměr ≈ 632 mm, šířka 205 mm, výška boku 113 mm. **225/45 R17:** průměr ≈ 633 mm. **235/45 R17:** průměr ≈ 645 mm.
- **Rozteč šroubů (PCD):** 5×100 / 5×114.3 / 5×120 / 4×100 (viz tabulka), středový otvor dle modelu.
- **Světla/zrcátka/kliky/stěrače:** dle fotografií (Wikimedia Commons CC); modelovat vlastní tvary, bez log.
- **Mezera karoserie/kolo:** ≈ 20–40 mm mezera nad pneu; světlá výška 110–150 mm (sport 100–120 mm).

## Zdroje pro referenční fotky a výkresy
- Wikimedia Commons (fotky z boku/zepředu, licence CC – uvést autora u CC BY-SA).
- getoutlines.com (nízké rozlišení, jen pro orientaci proporcí; nepoužívat pro přesné rozměry).
- Technické údaje: tiskové materiály výrobců a veřejné katalogy.

## Rozpočet pro mobil
- Karoserie ≤ 60–80 k trojúhelníků, textura baseColor max 1024×1024 (+ malé roughness/normal), PBR bez emisních laků, GLB (meshopt/draco). Nesahat na `su7.glb`.
