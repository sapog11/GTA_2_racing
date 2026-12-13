# design/cars – ТЗ по машинам

Один файл на машину: `<id>.md` (id = имя glb в `public/models/cars/ai/`).
Правила:
1. Все числа (размеры, углы, выпуклости, расстояния, список деталей) живут здесь.
2. Меняется модель или замер — правим файл и добавляем строку в «История».
3. Листы деталей — `design/blueprints/<id>_parts/`, генератор — `tools/parts.html`, замер — `tools/blueprint.html?id=<id>&an=1`.
4. Готовность: **golfik** — полное ТЗ; bavorak, imprezka, felda, supka — каркас с размерами прототипа.


## Index (2026-12-13)
- Auta hráče (Z-platforma + AI modely): golfik, bavorak, imprezka, felda, supka, civka, dzip, krosik, koncept – `<id>.md` (A měření, B listy dílů, F modernizace, G plán detailů/mřížek)
- Městské / provoz: `traffic_*.md` (kombi, taxi, police, jeep, sedan, mini, mpv; truck a bus – jen 4pohledové listy `design/blueprints/traffic_{truck,bus}.png`, autosegmentace nefunguje u hranatých karoserií), `city_vehicles.md` (ostatní GLB v `public/models/cars/`)
- Platforma Koncept Z + salon: `koncept_z_platform.md`, `interior/`
- Modernizace: `design/upgrades/` (`kits.json` + list na každý kit)
- Letadla: `design/planes/<id>.md` + listy (koncept = Koncept Z)
- Golfík: mřížky a rozměry doplňuje jiná session – tady se nepřepisuje.
