from manlib import *
car='Škodovka Felda Turbo'
two=lambda f:[f(1),f(-1)]
P_=[]
P_.append(P('80_horni_mrizka','Horní mřížka (souměrná, 2 řady štěrbin)','1×',car,[[[-365,626],[366,626],[400,777],[-413,777]],rr(-362,656,362,689,8),rr(-362,710,362,745,8)]+[rect(x-4,656,x+4,689) for x in(-267,-123,0,124,260)]+[rect(x-4,710,x+4,745) for x in(-267,-123,0,124,260)],'lichoběžník: nahoře 813, dole 731 mm, výška 150 (y 626–777); 2 řady štěrbin 33–35 mm vysokých (y 656–689, 710–745), 5 svislých příček v x −267/−123/0/+124/+260'))
P_.append(P('81_svetla_predni_par','Přední světla – pár (obdélníková)','2×',car,two(lambda s:rr(min(s*413,s*765),640,max(s*413,s*765),777,18)),'každé ≈ 352 × 137 mm, x 413…765, y 640–777; základna mezi vnitřními okraji 826 mm; tvar odhadnutý z kontur'))
P_.append(P('82_spodni_vstup','Spodní nasávání v nárazníku + výklenek SPZ','1×',car,[rr(-444,346,438,441,12),rr(-281,441,278,577,12)]+[rect(x-4,346,x+4,441) for x in(-288,-134,0,131,278)],'nasávání 882 × 95 mm (y 346–441, x −444…+438), 2 vodorovné lamely y ≈ 387/ 407, svislé příčky x −288/−134/0/+131/+278; výklenek SPZ 559 × 136 (x −281…+278, y 441–577)'))
P_.append(P('83_vyfuk','Výfuk – jedna koncovka (mimo osu)','1×',car,[circ(-337,302,92),circ(-337,302,45)],'vnější kryt Ø 184 mm, vnitřní koncovka Ø 90; x −337 (pohled zezadu vlevo), osa y 302; jediná koncovka',sym=False))
P_.append(P('84_zrcatka_par','Zrcátka – pár','2×',car,two(lambda s:rr(min(s*784,s*964),968,max(s*784,s*964),1108,12)),'180 × 140 mm (obdélníková), x 784…964 od osy (šířka se zrcátky 1927), y 968–1108; v bokorysu z 1315–1487 od předku'))
P_.append(P('85_kliky','Kliky dveří (přední / zadní)','4×',car,[rr(0,0,175,50,10),rr(300,0,475,50,10)],'přední klika: 175 × 45, z 1914–2089 od předku, y 798–889; zadní: 173 × 45, z 2832–3005, y 809–900',sym=False))
P_.append(P('86_zadni_svetlo','Zadní světlo (svislé), bokorys','2×',car,[rr(0,0,160,307,18)],'160 × 307 mm, z 3623–3782 od předku (zezadu 73–232 mm), y 673–980; tvar svislý – souhlasí s tl=vertical',sym=False))
P_.append(P('87_smerovka_boční','Boční směrovka','2×',car,[rr(0,0,70,38,8)],'70 × 38 mm, z 1003–1073 od předku, y 732–770',sym=False))
json.dump(P_,open('felda_manual.json','w'))
