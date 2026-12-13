from manlib import *
car='Imprezka WRX'
def two(f):return [f(1),f(-1)]
P_=[]
P_.append(P('80_prisavka_kapota','Sání na kapotě (scoop)','1×',car,[ [[-314,893],[314,893],[270,954],[-270,954]], rect(-139,893,-133,954),rect(0,893,6,954),rect(131,893,137,954) ],'čelní otvor 530 × 61 mm (x ±270 nahoře, ±314 u kapoty), y 893–954; 3 příčky v x −136 / 0 / +134 (rozteč ≈135); v bokorysu z 655–950 od předku, výška vrcholu ≈974 mm'))
P_.append(P('81_horni_mrizka','Horní mřížka (souměrná)','1×',car,[rr(-360,561,357,691,45)],'717 × 130 mm, y 561–691, rohy zaoblené (R≈45), vnější strany šikmé k pouzdrům světel'))
P_.append(P('82_svetla_predni_par','Přední světla – pár (kulaté)','2×',car,two(lambda s:circ(s*507,626,82))+two(lambda s:rr(min(s*417,s*590),548,max(s*417,s*590),702,50)),'kulatý reflektor Ø 165 mm (x ±507, osa y 626), pouzdro 173 × 154 (x 417…590, y 548–702); vnější rozšíření pouzdra (hawk-eye) do x ±770 není rozlišeno – ověřit; základna mezi vnitřními okraji pouzder 834 mm'))
P_.append(P('83_mlhovky_par','Mlhovky v nárazníku – pár','2×',car,two(lambda s:rr(min(s*478,s*820),295,max(s*478,s*820),437,30))+two(lambda s:circ(s*666,366,60)),'rámeček 342 × 142 mm (x 478…820, y 295–437), kruhová svítilna Ø 120; základna mezi vnitřními okraji 956 mm'))
P_.append(P('84_spodni_vstup_a_spz','Spodní vstup vzduchu + výklenek SPZ','1×',car,[rr(-376,290,376,476,30),rr(-180,344,183,514,14)]+[rect(x-4,290,x+4,344) for x in(-102,97)]+[rect(x-4,344,x+4,476) for x in(-209,207)],'vstup 752 × 186 mm (y 290–476), výklenek SPZ 363 × 170 (x ±182, y 344–514), svislé příčky x ±208 (horní část) a ±100 (spodní), 2 vodorovné lamely y ≈ 360/410'))
P_.append(P('85_vyfuk','Výfuk – jedna koncovka (mimo osu)','1×',car,[circ(-511,309,45),circ(-511,309,32)],'koncovka vnější Ø 90, vnitřní Ø 64 mm; x −511 (pohled zezadu vlevo = pravý bok vozu), y osy 309; jediná koncovka, vpravo nic – ověřit',sym=False))
P_.append(P('86_zrcatka_par','Zrcátka – pár','2×',car,two(lambda s:rr(min(s*777,s*973),910,max(s*777,s*973),1061,30)),'196 × 150 mm, x 777…973 od osy (šířka se zrcátky 1945 mm), y 910–1061; v bokorysu z 1514–1719 od předku'))
P_.append(P('87_kliky','Kliky dveří (přední / zadní, bok)','4×',car,[rr(0,0,210,50,10),rr(300,0,492,50,10)],'přední klika 210 × ~35 mm: z 2130–2340 od předku, y 797–879; zadní 192 × ~35: z 3117–3309, y 841–923 (obě 2× – obě strany)',sym=False))
P_.append(P('88_kridlo_zadni','Zadní křídlo (v modelu), bokorys','1×',car,[[[0,1021],[0,1250],[40,1323],[393,1320],[345,1021]]],'v modelu je křídlo: z 56…449 od zádě (délka 393 mm), vrchol y 1323, boční deska 302 mm výška (1021–1323); nezávislé na kitu `wing` – ověřit zda je to součást modelu',sym=False))
json.dump(P_,open('imprezka_manual.json','w'))
