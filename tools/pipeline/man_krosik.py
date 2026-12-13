from manlib import *
car='Krosik'
two=lambda f:[f(1),f(-1)]
P_=[]
P_.append(P('80_spodni_mrizka','Spodní lichoběžníková mřížka + výklenek SPZ','1×',car,[[[-563,367],[585,367],[426,586],[-427,586]],rr(-231,367,226,609,10)]+[rect(-(570-(y-367)*.653-12),y-3,570-(y-367)*.653-12,y+3) for y in(400,430,460,490)],'lichoběžník: dole ≈ 1148, nahoře ≈ 853 mm, výška 219 (y 367–586); ≈ 4 vodorovné lamely (400/430/460/490); výklenek SPZ 457 × 242 mm (x −231…+226, y 367–609) vystupuje nad mřížku'))
P_.append(P('81_svetla_predni','Přední světla – štíhlá (pár)','2×',car,two(lambda s:[[s*813,971],[s*405,850],[s*405,880],[s*813,990]]),'tvar zužující se k ose: ≈ 408 × 120 mm (x 405…813, y 850–990); tenký LED proužek – kontura odhadnutá'))
P_.append(P('82_svisle_svetlo','Svislé světlo / mlhovka v nárazníku (pár)','2×',car,two(lambda s:rr(min(s*695,s*800),458,max(s*695,s*800),704,12)),'≈ 105 × 246 mm, x 695…800, y 458–704; mírný klínový tvar'))
P_.append(P('83_zrcatka','Zrcátka – pár','2×',car,two(lambda s:rr(min(s*797,s*997),1054,max(s*797,s*997),1210,16)),'200 × 156 mm, x 797…997, y 1054–1210 (šířka se zrcátky 1989); v bokorysu z 1407–1660 od předku'))
P_.append(P('84_zadni_SPZ_svetla','Zadní SPZ + odrazky','1×',car,[rr(-234,846,230,964,8)]+two(lambda s:rr(min(s*503,s*680),390,max(s*503,s*680),465,14)),'výklenek SPZ 464 × 118 mm (x −234…+230, y 846–964); spodní odrazky/mlhovky 177 × 75 mm, x 503…680, y 390–465 (vpravo x 539…675)'))
P_.append(P('85_zadni_svetla','Zadní světla – boční část (pár)','2×',car,two(lambda s:rr(min(s*525,s*775),940,max(s*525,s*775),978,10)),'proužek ≈ 250 × 38 mm, x 525…775, y 940–978; celý tvar zadního světla (spojený pruh přes víko?) z konturu nejasný – ověřit'))
P_.append(P('86_strecha','Střešní spoiler, anténa a stěrač','1×',car,[rr(-526,1394,532,1477,12),rr(-23,1593,18,1620,3),rr(-9,1190,479,1226,6)],'střešní spoiler 1058 × 83 mm (x −526…+532, y 1394–1477; v bokorysu z 373–1019 od zádě); anténa – žraločí ploutev 40 × 27 mm (y 1593–1620); zadní stěrač 488 × 36 mm (x −9…+479, y 1190–1226)',sym=False))
P_.append(P('87_kliky_svetla_bok','Kliky + boční prvky (bokorys)','2×',car,[rr(0,0,272,81,14),rr(400,10,648,60,10),rr(800,-30,856,224,6),rr(1000,-20,1532,119,22)],'přední klika 272 × 81 (z 2035–2307 od předku, y 892–973); zadní klika 248 × 50 (z 3009–3257, y 999–1049); boční svislé nasávání vpředu 56 × 254 (z 241–297, y 461–715); přední světlo v bokorysu 532 × 139 (z 89–621, y 842–981); polohy na listu schematicky',sym=False))
json.dump(P_,open('krosik_manual.json','w'))
