# Čisté výkresy (pilot: bavorak)
`python3 tools/clean/clean_sheet.py <id>` → `design/blueprints/<id>_clean.png` + `design/cars/<id>_parts.json`.
- Obrysy (přední/zadní/boční) se počítají přímo z GLB: z-buffer raster 1 px/mm → vektorový obrys (Douglas–Peucker 2 mm).
- Díly = uzavřené kontury z `tools/pipeline/man_<id>.py` (ručně změřeno) + okna/dveře z `design/blueprints/<id>_parts/spec.json`; nejisté prvky čárkovaně, v tabulce s `*`.
- JSON: `silhouettes`, `parts[]` s `x,y` rozsahem, `depth` (z od předku pro přední/zadní pohled, boční vzdálenost od osy pro bokorys; 5.–95. percentil z modelu), `loops` v mm, `confirmed`.
- Souřadnice: x levé strany auta kladné, y výška od země, z od předku; bokorys = pravá strana, předek vpravo.
- Závislost: numpy, scipy, Pillow.
