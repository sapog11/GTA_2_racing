# ТЗ: платформа Koncept Z (Khronos CarConcept, CC-BY 4.0) – кузов, салон, колёса

> Все гаражные машины (`R3.ZB`: civka, dzip, krosik, felda, golfik, bavorak, imprezka, koncept, supka) строятся на этой модели и масштабируются (`w`,`sx`,`sy`). Салон и приборная панель у всех **общие** – ниже точные размеры узлов. Источник: `public/models/koncept/CarConcept.gltf`; таблицы генерирует `tools/glb_parts.py`, сырые данные `design/data/koncept_z_nodes.json`.

Размеры авто (паспорт `public/models/cars/ai/parts/koncept.json`): **4650 × 2130 × 1128 мм**. Оси glTF: X вправо, Y вверх, **Z вперёд** (перед = +Z, зад = −Z).

Колёса: передние ось x≈±(650…1350), z≈+1000…+2000, радиус ≈ 480; задние z≈−1800…−800. Тормозные диски/колодки отдельными узлами (`WheelXxxBrakeDisc/Pad`), шины – узлы `node84/89/94/99` (Tireside/Tiretread). Bbox колёс повёрнут трансформацией узла – для точной геометрии использовать `fit` в паспорте.

## Салон (палуба изнутри)

Чертежи: `design/cars/interior/koncept_z_bokorys.png`, `koncept_z_pudorys.png` (прямоугольники = bbox узлов; серые = каркас/пол/стойки).

Ключевые числа руля/педалей (мм, ось Z вперёд):

- руль (`InteriorSteeringWheel01/02`): диаметр ≈ 370 (x −186…182), высота 497–815, z 861–1007; ступица/эмблема-кольцо y≈613–655; колонка `SteeringColumn` z 1251–1549, высота 456–681; приборка `SteeringDash` 414 × 139 × 365.

- педали: газ x −105…−45, тормоз x −3…156, высота 129–306 / 191–269, z 1458–1575.

- сиденья `SeatsColor1/2` x ±791, высота до 1069, z −1345…1082 (два ряда: передние и задняя лавка); рамы `SeatsFrame1/2`.

- приборная панель `DashMid` 1450 × 720 × 527 (z 1281–1808, высота 133–853), `DashSides` 2050 × 738 × 834.


### Салон – все узлы

| uzel | materiál | min (x,y,z) mm | max (x,y,z) mm | rozměr š×v×d mm | △ |
|---|---|---|---|---|---|
| Engine | Mechanical | [-602, 140, 1603] | [602, 748, 2325] | 1204 × 608 × 722 | 60 |
| InteriorCage | Panel | [-952, 808, -879] | [952, 1114, 1072] | 1904 × 306 × 1951 | 2570 |
| InteriorDashMid | Interior 1 | [-725, 133, 1281] | [725, 853, 1808] | 1450 × 720 × 527 | 420 |
| InteriorDashSides | Interior 1 | [-1025, 124, 909] | [1025, 862, 1743] | 2050 × 738 × 834 | 596 |
| InteriorFloor | Panel | [-1094, 93, -1894] | [1094, 838, 2389] | 2188 × 745 × 4283 | 940 |
| InteriorFloormats | Floormat | [-782, 97, -1018] | [782, 128, 1537] | 1564 × 31 × 2555 | 1088 |
| InteriorMid | Panel Sides | [-1105, 119, -901] | [1105, 899, 1393] | 2210 × 780 × 2294 | 3374 |
| InteriorPedalAccel | Floormat | [-105, 129, 1458] | [-45, 306, 1575] | 60 × 177 × 117 | 164 |
| InteriorPedalAccelArm | Hardware | [-93, 217, 1526] | [-56, 439, 1645] | 37 × 222 × 119 | 156 |
| InteriorPedalBrake | Floormat | [-3, 191, 1474] | [156, 269, 1559] | 159 × 78 × 85 | 428 |
| InteriorPedalBrakeArm | Hardware | [55, 212, 1505] | [100, 439, 1646] | 45 × 227 × 141 | 204 |
| InteriorPillar | Panel | [-667, 130, -1802] | [667, 1133, 390] | 1334 × 1003 × 2192 | 2017 |
| InteriorSeatsColor1 | Interior 3 Carmine | [-791, 107, -1345] | [791, 1069, 1082] | 1582 × 962 × 2427 | 2376 |
| InteriorSeatsColor2 | Interior 2 | [-754, 108, -1314] | [754, 946, 1117] | 1508 × 838 × 2431 | 2160 |
| InteriorSeatsFrame1 | Panel | [-787, 94, -1373] | [787, 1052, 1117] | 1574 × 958 × 2490 | 5528 |
| InteriorSeatsFrame2 | Panel | [-779, 96, -1356] | [779, 1058, 1102] | 1558 × 962 × 2458 | 2680 |
| InteriorSteeringBase | Panel | [-126, 364, 1147] | [126, 599, 1662] | 252 × 235 × 515 | 958 |
| InteriorSteeringCylinder | Panel | [-86, 484, 929] | [86, 707, 1193] | 172 × 223 × 264 | 1412 |
| InteriorSteeringEmblem | Hardware | [-22, 613, 950] | [23, 655, 967] | 45 × 42 × 17 | 118 |
| InteriorSteeringWheel04 | Panel | [-159, 561, 903] | [162, 703, 1010] | 321 × 142 × 107 | 96 |
| InteriorSteeringWheel01 | Interior 3 Carmine | [-186, 497, 863] | [182, 812, 1006] | 368 × 315 × 143 | 864 |
| InteriorSteeringWheel02 | Interior 1 | [-203, 493, 861] | [199, 815, 1007] | 402 × 322 × 146 | 640 |
| InteriorSteeringWheel03 | Interior 1 | [-44, 746, 957] | [-21, 773, 987] | 23 × 27 × 30 | 32 |
| InteriorSteeringDash | Dashboard | [-213, 674, 1205] | [201, 813, 1570] | 414 × 139 × 365 | 196 |
| InteriorSteeringDashColumn | Panel | [-48, 456, 1251] | [36, 681, 1549] | 84 × 225 × 298 | 160 |
| InteriorSteeringHandleL | Hardware | [62, 524, 1034] | [177, 676, 1210] | 115 × 152 × 176 | 346 |
| InteriorSteeringHandleR | Hardware | [-175, 524, 1034] | [-60, 676, 1210] | 115 × 152 × 176 | 346 |
| InteriorRearHatch | Panel | [-899, 924, -1624] | [899, 1137, -429] | 1798 × 213 × 1195 | 918 |
| InteriorRearPanels | Interior 1, Mechanical | [-1114, 192, -1867] | [1114, 1107, -478] | 2228 × 915 × 1389 | 3158 |
| InteriorDoorR01 | Interior 1, Mechanical | [-1102, 158, -668] | [-815, 958, 989] | 287 × 800 × 1657 | 1413 |
| InteriorDoorR02 | Interior 1 | [-881, 389, -272] | [-790, 883, 742] | 91 × 494 × 1014 | 721 |
| InteriorDoorR03 | Interior 3 Carmine | [-876, 623, -270] | [-818, 826, 739] | 58 × 203 × 1009 | 195 |
| InteriorDoorR04 | Interior 3 Carmine | [-868, 483, -204] | [-802, 660, 222] | 66 × 177 × 426 | 80 |
| InteriorDoorR05 | Interior 3 Carmine | [-852, 629, 307] | [-790, 807, 533] | 62 × 178 × 226 | 112 |
| InteriorDoorR06 | Hardware | [-853, 638, 241] | [-818, 645, 297] | 35 × 7 × 56 | 764 |
| InteriorDoorL04 | Interior 3 Carmine | [802, 483, -204] | [868, 660, 222] | 66 × 177 × 426 | 80 |
| InteriorDoorL01 | Interior 1, Mechanical | [812, 158, -666] | [1100, 958, 990] | 288 × 800 × 1656 | 1413 |
| InteriorDoorL02 | Interior 1 | [790, 389, -272] | [881, 883, 742] | 91 × 494 × 1014 | 721 |
| InteriorDoorL03 | Interior 3 Carmine | [818, 623, -270] | [876, 826, 739] | 58 × 203 × 1009 | 195 |
| InteriorDoorL05 | Interior 3 Carmine | [790, 629, 307] | [852, 807, 533] | 62 × 178 × 226 | 112 |
| InteriorDoorL06 | Hardware | [818, 638, 241] | [853, 645, 297] | 35 × 7 × 56 | 764 |

## Кузов – все узлы (раздельные детали уже готовы!)

| uzel | materiál | min (x,y,z) mm | max (x,y,z) mm | rozměr š×v×d mm | △ |
|---|---|---|---|---|---|
| BodyUnderside | Mechanical | [-1094, 89, -1894] | [1094, 833, 2390] | 2188 × 744 × 4284 | 940 |
| BodyWindshield | Glass | [-879, 815, 69] | [870, 1126, 1680] | 1749 × 311 × 1611 | 2880 |
| BodyWindshieldGasket | Panel | [-879, 759, 72] | [879, 1121, 1715] | 1758 × 362 × 1643 | 452 |
| BodyWindshieldWipers | Panel | [-577, 851, 1359] | [700, 928, 1482] | 1277 × 77 × 123 | 24336 |
| BodyWindshieldWipersBase | Panel | [611, 841, 1042] | [879, 905, 1505] | 268 × 64 × 463 | 496 |
| Engine | Mechanical | [-602, 140, 1603] | [602, 748, 2325] | 1204 × 608 × 722 | 60 |
| License Plate | License | [-179, 264, -1917] | [179, 366, -1884] | 358 × 102 × 33 | 34 |
| BodyRoofPanel | Paint 2 Carmine | [-667, 1116, -454] | [667, 1149, 290] | 1334 × 33 × 744 | 2492 |
| BodyRearPanelsColor1 | Paint 1 Carmine | [-1118, 347, -1940] | [1118, 1137, -460] | 2236 × 790 × 1480 | 12984 |
| BodyWindowsRearSides | Glass | [-923, 958, -1147] | [923, 1110, -476] | 1846 × 152 × 671 | 1376 |
| BodyTurnsignalsRear | Signallight | [-833, 973, -1422] | [833, 993, -1289] | 1666 × 20 × 133 | 152 |
| BodyTaillightsPanels | Panel | [-895, 923, -1671] | [895, 1002, -1194] | 1790 × 79 × 477 | 1296 |
| BodyTaillights | Brakelight | [-639, 944, -1620] | [639, 983, -1530] | 1278 × 39 × 90 | 224 |
| BodyRearwindow | Glass | [-698, 984, -1629] | [698, 1143, -432] | 1396 × 159 × 1197 | 2848 |
| BodyPillars | Paint 1 Carmine | [-1107, 109, -472] | [1107, 1143, 1401] | 2214 × 1034 × 1873 | 5748 |
| BodyPanelsColor2 | Paint 2 Carmine | [-1111, 108, -1938] | [1111, 522, 2399] | 2222 × 414 × 4337 | 13360 |
| BodyHood | Paint 1 Carmine | [-1106, 129, 1168] | [1106, 877, 2417] | 2212 × 748 × 1249 | 13296 |
| BodyHoodInterior01 | Panel | [-1101, 130, 1179] | [1101, 874, 2394] | 2202 × 744 × 1215 | 3546 |
| BodyHoodInterior02 | Panel | [-515, 727, 1579] | [515, 824, 2040] | 1030 × 97 × 461 | 168 |
| BodyHoodTopgrill | Paint 2 Carmine | [-511, 735, 1584] | [511, 830, 2035] | 1022 × 95 × 451 | 2672 |
| BodyHoodUnder | Panel | [-609, 141, 2316] | [609, 264, 2390] | 1218 × 123 × 74 | 390 |
| BodyHeadlights | Headlight | [-805, 621, 2096] | [805, 691, 2267] | 1610 × 70 × 171 | 288 |
| BodyDoorRColor1 | Paint 1 Carmine | [-1110, 155, -675] | [-921, 960, 994] | 189 × 805 × 1669 | 2608 |
| BodyDoorRColor2 | Paint 2 Carmine | [-1109, 156, -675] | [-1029, 507, 878] | 80 × 351 × 1553 | 1546 |
| BodyDoorRHandle01 | Panel | [-920, 936, -529] | [-737, 1108, -422] | 183 × 172 × 107 | 227 |
| BodyDoorRHandle02 | Paint 2 Carmine | [-917, 961, -529] | [-847, 1025, -485] | 70 × 64 × 44 | 102 |
| BodyDoorRMirror | Mirror | [-1158, 920, 267] | [-931, 1002, 501] | 227 × 82 × 234 | 462 |
| BodyDoorRMirrorColor1 | Paint 1 Carmine | [-1169, 963, 260] | [-933, 1014, 597] | 236 × 51 × 337 | 540 |
| BodyDoorRMirrorColor2 | Paint 2 Carmine | [-1166, 873, 259] | [-926, 1011, 595] | 240 × 138 × 336 | 1166 |
| BodyDoorRWindow | Glass | [-935, 903, -500] | [-735, 1115, 789] | 200 × 212 × 1289 | 1392 |
| BodyDoorRWindowGasket | Panel | [-936, 903, -542] | [-914, 965, 794] | 22 × 62 × 1336 | 576 |
| BodyDoorLColor1 | Paint 1 Carmine | [921, 156, -675] | [1110, 960, 994] | 189 × 804 × 1669 | 2595 |
| BodyDoorLColor2 | Paint 2 Carmine | [1029, 156, -675] | [1109, 507, 878] | 80 × 351 × 1553 | 1546 |
| BodyDoorLHandle01 | Panel | [741, 956, -541] | [917, 1111, -428] | 176 × 155 × 113 | 384 |
| BodyDoorLHandle02 | Paint 2 Carmine | [847, 961, -529] | [917, 1025, -485] | 70 × 64 × 44 | 102 |
| BodyDoorLMirror | Mirror | [931, 920, 267] | [1158, 1002, 501] | 227 × 82 × 234 | 462 |
| BodyDoorLMirrorColor1 | Paint 1 Carmine | [933, 963, 260] | [1169, 1014, 597] | 236 × 51 × 337 | 532 |
| BodyDoorLWindowGasket | Panel | [914, 903, -542] | [936, 965, 794] | 22 × 62 × 1336 | 576 |
| BodyDoorLWindow | Glass | [735, 903, -500] | [935, 1115, 789] | 200 × 212 × 1289 | 1392 |
| BodyDoorLMirrorColor2 | Paint 2 Carmine | [926, 873, 259] | [1166, 1011, 595] | 240 × 138 × 336 | 1166 |
| Axles | Mechanical | [-1053, 289, -1409] | [1053, 479, 1591] | 2106 × 190 × 3000 | 180 |

## Колёса и подвеска

| uzel | materiál | min (x,y,z) mm | max (x,y,z) mm | rozměr š×v×d mm | △ |
|---|---|---|---|---|---|
| WheelFrontLRim | Rim1, Rim2 | [651, -31, 1059] | [1306, 798, 1916] | 655 × 829 × 857 | 12176 |
| WheelFrontLBrakePad | Brake | [892, 344, 1231] | [1094, 648, 1500] | 202 × 304 × 269 | 3150 |
| WheelFrontLBrakeDisc | Disc | [784, 110, 1217] | [1082, 658, 1705] | 298 × 548 × 488 | 480 |
| node84 | Tireside, Tiretread | [598, -141, 965] | [1353, 908, 2006] | 755 × 1049 × 1041 | 504 |
| WheelFrontRRim | Rim1, Rim2 | [-1317, -46, 1041] | [-647, 812, 1923] | 670 × 858 × 882 | 12176 |
| WheelFrontRBrakePad | Brake | [-1008, 373, 1290] | [-792, 667, 1585] | 216 × 294 × 295 | 3150 |
| WheelFrontRBrakeDisc | Disc | [-1090, 99, 1256] | [-784, 667, 1760] | 306 × 568 × 504 | 480 |
| node89 | Tireside, Tiretread | [-1363, -159, 947] | [-590, 927, 2021] | 773 × 1086 × 1074 | 504 |
| WheelRearLBrakeDisc | Disc | [1016, 127, -1571] | [1041, 641, -1057] | 25 × 514 × 514 | 480 |
| WheelRearLBrakePad | Brake | [899, 108, -1449] | [979, 343, -1151] | 80 × 235 × 298 | 3150 |
| WheelRearLRim | Rim1, Rim2 | [848, -5, -1703] | [1127, 773, -925] | 279 × 778 × 778 | 12176 |
| node94 | Tireside, Tiretread | [843, -108, -1806] | [1122, 876, -822] | 279 × 984 × 984 | 504 |
| WheelRearRBrakeDisc | Disc | [-949, 104, -1594] | [-924, 663, -1035] | 25 × 559 × 559 | 480 |
| WheelRearRBrakePad | Brake | [-979, 143, -1587] | [-899, 420, -1284] | 80 × 277 × 303 | 3150 |
| WheelRearRRim | Rim1, Rim2 | [-1127, -39, -1736] | [-848, 806, -892] | 279 × 845 × 844 | 12176 |
| node99 | Tireside, Tiretread | [-1122, -151, -1849] | [-842, 919, -779] | 280 × 1070 × 1070 | 504 |

## Паспорт AI-версии (Blender split, `parts/koncept.json`)

| деталь | вид | размер мм | центр | шарнир | угол ° |
|---|---|---|---|---|---|
| Body | paint | [4029, 2130, 1063] | [-247, 0, 532] | None | pitch -86.9 yaw -174.7 |
| Body_BumperF | paint | [558, 2043, 640] | [2046, 0, 320] | None | pitch 12.6 yaw -0.3 |
| Body_BumperR | paint | [321, 1961, 751] | [-2165, 1, 425] | None | pitch -10.5 yaw 179.9 |
| Body_DoorFL | paint | [1249, 138, 488] | [157, 931, 413] | front | pitch 4.2 yaw 93.1 |
| Body_DoorFR | paint | [1265, 137, 487] | [164, -931, 413] | front | pitch 6.1 yaw -92.9 |
| Body_Hood | paint | [689, 1662, 154] | [1423, 0, 679] | rear_top | pitch 78.4 yaw 0.5 |
| Body_MirrorL | paint | [765, 79, 148] | [590, 939, 670] | None | pitch 34.3 yaw 95.9 |
| Body_MirrorR | paint | [651, 91, 140] | [615, -940, 664] | None | pitch 29.9 yaw -96.0 |
| Body_Roof | paint | [792, 1185, 109] | [-258, 4, 1074] | None | pitch 89.6 yaw 38.0 |
| Body_Trunk | paint | [373, 1732, 144] | [-1818, -10, 839] | front_top | pitch 80.5 yaw 179.8 |
| Glass_Front | glass | [1001, 1321, 378] | [638, 0, 915] | None | pitch 71.1 yaw 0.1 |
| Glass_SideL | glass | [1483, 240, 272] | [87, 684, 906] | None | pitch 38.9 yaw 91.5 |
| Glass_SideR | glass | [1490, 241, 272] | [91, -683, 906] | None | pitch 38.0 yaw -91.5 |
| Lamp_Front | lamp | [347, 1880, 126] | [1994, 12, 495] | None | pitch 44.1 yaw 3.9 |
| Lamp_Rear | lamp | [268, 1925, 331] | [-2157, 0, 614] | None | pitch -0.8 yaw -176.5 |
| Trim_Cowl | trim | [267, 1572, 51] | [1144, 12, 739] | None | pitch 76.8 yaw 0.3 |
| Trim_EngineCover | trim | [978, 1321, 286] | [-1143, 0, 965] | None | pitch 80.0 yaw 179.5 |
| Trim_IntakeF | trim | [477, 1967, 538] | [2087, -5, 282] | None | pitch -32.8 yaw 0.5 |
| Wheel_FL | wheel | [819, 385, 790] | [1333, 850, 271] | None | pitch -29.1 yaw 90.2 |
| Wheel_FR | wheel | [808, 382, 788] | [1340, -856, 270] | None | pitch -28.7 yaw -90.3 |
| Wheel_RL | wheel | [861, 445, 841] | [-1418, 852, 291] | None | pitch -30.1 yaw 90.4 |
| Wheel_RR | wheel | [859, 436, 845] | [-1423, -857, 294] | None | pitch -30.9 yaw -88.9 |

## Модернизации
См. `design/upgrades/` и раздел F в `design/cars/<id>.md` (масштаб: 1 u = длина/46).

## История
| дата | что |
|---|---|
| 2026-12-13 | первая выгрузка всех узлов и размеров |
