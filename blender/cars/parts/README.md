# Car split into tuning parts

1. `blender -b --python split_segment.py -- <car.glb> <out.blend> [params.json]`
   cuts the single AI body with straight planes (panel gaps) and sorts faces into parts:
   Body (rest), Body_Hood, Body_Trunk, Body_Roof, Body_BumperF/R, Body_DoorFL/FR(/RL/RR),
   Body_MirrorL/R, Glass_Front/Rear/SideL/SideR, Lamp_Front/Rear, Trim_IntakeF, Wheel_*.
   params.json overrides cut positions (cutsX, cutsZ, cutsY, belt, doorX0, doorX1, ...) per car.
2. `blender -b out.blend --python split_finalize.py -- <out.glb> <passport.json> <id> <length_mm>`
   glass / lamp / trim materials, hinge pivots (hood rear edge, trunk front edge, doors front edge),
   passport with size, centre, pivot, angle per part and a `fit` block for manual corrections.
3. `python glb_post.py out.glb final.glb` drops the x2 specular and duplicate textures.
4. `blender -b out.blend --python render_parts.py -- <prefix> parts` renders a colour map of the parts.

Game: names starting with Body get paint + coat, Glass/Lamp/Trim are never repainted.
Passports live in `public/models/cars/ai/parts/<id>.json`.
