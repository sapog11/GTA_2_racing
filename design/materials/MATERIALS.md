# Materiály aut – knihovna PBR (plasty, guma, kov, mat, sklo…)

Cíl: každá část auta má správný **fyzikální materiál** (ne jen barvu), aby auto vypadalo realisticky i na mobilu. Hodnoty jsou pro glTF `pbrMetallicRoughness` (+ rozšíření) a pro three.js `MeshPhysicalMaterial`. Nic se nemění v kódu hry bez ověření na zařízení uživatele (viz pravidla); toto je **zadání pro Blender-session a pozdější implementaci v `r3.js`**.

Pravidla hry: lakované díly se jmenují `Body*` (hra je přebarvuje); skla/světla/gumu/disky hra NEPŘEBARVUJE; žádná loga ani odznaky.

## 1. Knihovna materiálů

| id | použití | baseColor | metallic | roughness | clearcoat (rough) | další |
|---|---|---|---|---|---|---|
| `paint_gloss` | lak lesklý (fin: gloss) | barva z tuningu | 0.15 | 0.30 | 1.0 (0.05) | flake jemný normal 0.03 |
| `paint_metal` | lak metalíza (fin: metal) | barva | 0.75 | 0.32 | 1.0 (0.06) | metalické vločky: normal-noise 128 px, 0.05 |
| `paint_pearl` | perleť (koncept, speciální laky) | barva | 0.6 | 0.28 | 1.0 (0.04) | iridescence 0.3, thickness 250–400 nm |
| `paint_matte` | mat (dzip, blower, obrněné) | barva | 0.1 | 0.85 | 0 | bez odlesku; špína v AO |
| `paint_satin` | saténový lak | barva | 0.3 | 0.55 | 0.3 (0.3) | |
| `plastic_black` | nárazníkové lišty, kryty, zrcátka | #141518 | 0 | 0.60 | 0 | jemná zrnitost normal 0.15 |
| `plastic_grained` | palubní deska, lišty dveří | #1b1c1f | 0 | 0.75 | 0 | zrnitost 1 mm, normal 0.3 |
| `plastic_gloss` | piano black lišty, rámečky | #08090b | 0 | 0.12 | 0.5 (0.1) | |
| `rubber_tyre` | pneumatika | #0d0d0e | 0 | 0.90 | 0 | normal protektor (hloubka 8 mm), boční nápis bez značek |
| `rubber_seal` | těsnění oken/dveří | #0a0a0a | 0 | 0.85 | 0 | |
| `chrome` | lišty, ozdoby, výfuk | #dcdcdc | 1.0 | 0.08 | 0 | env map 1.0 |
| `steel_brushed` | rámy, tyče, páskové díly | #9a9da1 | 1.0 | 0.35 | 0 | anisotropy 0.6 |
| `steel_dark` | pancíř, spodní kryty | #4a4d52 | 0.85 | 0.50 | 0 | oděrky (roughness mask) |
| `steel_painted_worn` | pancíř s barvou | barva | 0.5 | 0.60 | 0 | odřeniny na hranách → kov |
| `alloy_rim` | disky | #c9ccd2 | 1.0 | 0.22 | 0.4 (0.1) | |
| `alloy_dark` | černé disky | #1a1b1e | 0.9 | 0.30 | 0 | |
| `carbon` | kapota, spoilery, lipy | #101112 | 0.3 | 0.28 | 1.0 (0.05) | keper 2×2 tkaní, normal 0.2 |
| `glass` | okna | #0b0f14 | 0 | 0.04 | 0 | transmission 0 (mobil), alpha 0.82, env reflexe 0.8 |
| `glass_tint` | tónovaná | #05070a | 0 | 0.05 | 0 | alpha 0.92 |
| `lamp_lens` | čiré kryty světel | #eef2f4 | 0 | 0.05 | 0 | transmission/alpha 0.6; uvnitř reflektor |
| `lamp_reflector` | reflektor | #cfd3d6 | 1.0 | 0.15 | 0 | |
| `lamp_red` | zadní světla | #8a0a0a | 0 | 0.08 | 0 | emissive jen při brzdění |
| `lamp_amber` | blinkry | #c87a0a | 0 | 0.1 | 0 | |
| `led` | LED pásky | #ffffff | 0 | 0.3 | 0 | emissive 2.0, bloom |
| `leather` | sedačky limuzína, kupé | #2a1d16 | 0 | 0.55 | 0.15 (0.4) | prošívání normal |
| `fabric` | sedačky ostatní | #2a2c30 | 0 | 0.95 | 0 | tkanina normal |
| `underbody` | podvozek | #0b0b0d | 0.2 | 0.85 | 0 | |
| `rust` | zrezivělé díly (felda, dzip) | #6a3a1c | 0.4 | 0.8 | 0 | maska rzi v AO textuře |
| `mud` | bláto (dzip, pickup) | #4a3a28 | 0 | 0.95 | 0 | |

## 2. Přiřazení k dílům (jmenné konvence GLB)
| díl (název) | materiál |
|---|---|
| `Body*`, `BodyHood`, `BodyDoor*`, `BodyTrunk` | podle auta `paint_*` |
| `Trim_*` (lišty, mezery) | `plastic_black`, mezery `underbody` |
| `Glass*` | `glass` / `glass_tint` |
| `Lamp*` | `lamp_lens` + `lamp_reflector` (+ červená/oranžová) |
| `Wheel_*` disk | `alloy_rim` / `alloy_dark`; guma `rubber_tyre` |
| `Mirror*` | pouzdro `Body*`, sklo `glass` |
| `Handle*` | `Body*` nebo `plastic_black` |
| `Grille*` | `plastic_gloss` + `chrome` rámeček (jen bez log) |
| `Exhaust*` | `steel_brushed` + vnitřek `steel_dark` |
| `Wiper*` | `plastic_black`, ramínka `steel_dark` |
| `Interior*` | podle tabulky v `design/cars/interior/` |

## 3. Finish podle auta (`fin` v `ZB`)
| auto | fin | lak | detaily |
|---|---|---|---|
| golfik | metal | paint_metal | černé lišty `plastic_black`, disky `alloy_rim` |
| bavorak | metal | paint_metal | chromové lišty oken, „angel“ prstence jako `led` |
| imprezka | gloss | paint_gloss | zlaté disky `alloy_rim`+barva #c9a227, matná kapota `paint_matte` u sání |
| felda | gloss | paint_gloss + `rust` (okraje) | nesladěné díly (viz SIGNATURES.md) |
| supka | gloss | paint_gloss | křídlo `carbon`, popup světla krytá `paint_gloss` |
| civka (Drago) | metal | paint_metal černá | disky `alloy_rim`, spodní lip `carbon` |
| dzip | matte | paint_matte | pancíř a rám `steel_dark`, bláto `mud` |
| krosik | gloss | paint_gloss | střešní lišty `steel_brushed`, plast lemy `plastic_black` |
| koncept | gloss | paint_pearl | karbon spodek, `led` linky, skla s reflexí |
| traffic_* | gloss/metal | paint_gloss | jednoduché: lak + `glass` + `rubber_tyre`; špína |

## 4. Mobilní rozpočet
- Max ~12 materiálů na auto; sdílet instance. Clearcoat jen na `Body*` a carbon (jinak vypnout).
- Normal mapy 512 px sdílené (zrno, vločky, keper); roughness/metal v jedné textuře (G/B kanál).
- `glass` bez `transmission` (drahé) – alfa + envMap; `led` emissive + bloom z postprocessingu hry.
- Ověření vždy na telefonu uživatele po jedné změně.

## 5. Poznámky k tuningu
`fin` volba v tuningu (lesk/metalíza/mat) = přepnutí `paint_gloss/paint_metal/paint_matte`. Samostatné materiály pro doplňky (viz `design/upgrades/ARMOR.md`, `SIGNATURES.md`).
