# Единый запуск сборки машины + лист проверки

```
python3 tools/car_build/build_car.py koncept            # сборка из blender/cars/koncept_*.py + лист проверки
python3 tools/car_build/build_car.py koncept --no-render  # только замеры
blender -b --python tools/car_build/build_car.py -- koncept   # то же в самом Blender
```
Нужен `bpy` (`pip install bpy`, Blender 5.x) и Pillow. Результат в `design/<car>_build/`:
- `<car>.blend` — собранная сцена;
- `check_<car>.png` — лист 6 видов (3/4 спереди/сзади, бок, перед, зад, сверху, «глина») + габариты в мм, треугольники, объекты, материалы, предупреждения;
- `metrics_<car>.json` — замеры по деталям (треугольники, открытые рёбра, non-manifold).

Проверки: габариты против чертежа (длина ±3 %, ширина ±8 %, высота ±10 %), бюджет треугольников (≲250k), non-manifold рёбра.

Добавить машину: строка в `CFG` в начале `build_car.py` (скрипты loft/details, имя кузова, размеры по чертежу). Сейчас: `koncept` (полный пайплайн), `golfik` (заготовка).
Экспорт GLB в игровой формат: `design/koncept_new/export_glb.py` (разбивка по материалам, масштаб).
