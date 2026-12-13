# Pipeline výkresů aut (skripty z pracovní složky)
Spouštět z jedné pracovní složky (cesty `<id>_an.json`, `<id>_col_*.png` se tvoří v cwd), `NODE_PATH=$(npm root -g)`:
1. `node an.js '[{"id":"civka","len":4000,"wid":1700,"hgt":1380,"wb":2620}]'` → `<id>_an.json` (hloubkový záměr)
2. `node bp.js '[{…,"col":"side"}, …front/rear/top]' .` → `<id>_col_<view>.png` (textura); bez `col` = čtyřpohledový list
3. `python3 carparts.py <id>` → `<id>_parts.json`; `node parts2.js <id>` → `design/blueprints/<id>_parts/*.png + spec.json`
4. `gen_md.py` (`doc(id)`, `PROTO`) → část A/B v `design/cars/<id>.md`; `tools/gen_docs.py` přidá část F (modernizace)
Letadla: `tools/plane_sheets.py` (z `blender/planes_v2/*_def.py`), uzly modelů: `tools/glb_parts.py`, `tools/gen_docs2.py`; modernizace: `tools/upgrade_sheets.py`.
