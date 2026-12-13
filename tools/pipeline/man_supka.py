from manlib import *
car='Supka'
two=lambda f:[f(1),f(-1)]
P_=[]
P_.append(P('80_svetla_predni_4kulata','Přední světla – 4 kulaté (2+2)','4×',car,two(lambda s:circ(s*648,675,57))+two(lambda s:circ(s*462,675,63)),'vnější Ø≈114 mm při x ±648, vnitřní Ø≈126 mm při x ±462, osa y 675; společné pouzdro 429 × 157 mm (x 361…790, y 604–761)'))
P_.append(P('81_spodni_mrizka','Spodní mřížka + výklenek SPZ','1×',car,[rr(-481,282,485,467,14),rr(-191,311,188,553,10)]+[rect(-481,y-3,485,y+3) for y in(370,389)],'mřížka 966 × 185 mm (y 282–467, x −481…+485), 2 vodorovné lamely y≈370/389; výklenek SPZ 379 × 242 (x −191…+188, y 311–553) zasahuje do mřížky'))
P_.append(P('82_bocni_vstupy_pred','Boční vstupy / mlhovky v nárazníku','2×',car,two(lambda s:rr(min(s*513,s*790),319,max(s*513,s*790),521,18)),'každý ≈ 277 × 202 mm, x 513…790, y 319–521; tvar odhadnutý'))
P_.append(P('83_male_svetla_pred','Malá spodní světla / směrovky (přední)','2×',car,two(lambda s:rr(min(s*487,s*680),218,max(s*487,s*680),263,8)),'≈ 193 × 45 mm, x 487…680, y 218–263'))
P_.append(P('84_zrcatka_par','Zrcátka – pár','2×',car,two(lambda s:rr(min(s*837,s*1039),919,max(s*837,s*1039),1046,14)),'202 × 127 mm, x 837…1039, y 919–1046 (šířka se zrcátky 2076); v bokorysu z 1796–2070 od předku'))
P_.append(P('85_zadni_svetla_kulata','Zadní světla – 2+2 kulatá','4×',car,[circ(-563,348,52),circ(-428,348,52),circ(425,348,52),circ(560,348,52)],'Ø≈ 104 mm, středy x −563/−428/+425/+560, y 348 (nízko u nárazníku – ověřit)',sym=False))
P_.append(P('86_zadni_SPZ','Zadní výklenek SPZ','1×',car,[rr(-197,526,182,696,8)],'379 × 170 mm, x −197…+182, y 526–696'))
P_.append(P('87_klika_vstup','Klika dveří + boční nasávání před zadním kolem','2×',car,[rr(0,0,240,35,10),rr(400,-475,973,-275,30)],'klika 240 × 35 mm, z 2622–2862 od předku, y ≈783; boční nasávání 573 × 200 mm, z 2409–2982, y 309–509 (souřadnice sheetu: klika vlevo, nasávání vpravo dole)',sym=False))
P_.append(P('88_kridlo','Zadní spoiler/křídlo – bokorys (koncová deska)','1×',car,[[[0,0],[40,330],[475,300],[330,0]]],'z 104…578 od zadku, horní okraj y 1303, koncová deska ≈330 mm vysoká (y 975–1303); kit `wing` je u supky stock – možný dvojitý spoiler',sym=False))
json.dump(P_,open('supka_manual.json','w'))
