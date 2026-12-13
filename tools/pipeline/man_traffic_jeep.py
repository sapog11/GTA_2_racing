from manlib import *
car='Traffic Jeep (geometrie shodná s dzip)'
two=lambda f:[f(1),f(-1)]
P_=[]
P_.append(P('80_mrizka','Přední mřížka','1×',car,[rr(-408,866,404,1076,10)]+[rect(-408,y-5,404,y+5) for y in(900,940,980,1020,1055)],'812 × 210 mm (x −408…+404, y 866–1076), ≈ 6 vodorovných lamel; mezi světly'))
P_.append(P('81_svetla_predni','Přední světla – pár (skoro čtvercová)','2×',car,two(lambda s:rr(min(s*444,s*715),863,max(s*444,s*715),1076,24)),'≈ 271 × 213 mm, x 444…715, y 863–1076; zkosené horní/dolní rohy; vpravo/vlevo 449…720 (měřeno obě strany)'))
P_.append(P('82_naraznik','Přední nárazník: SPZ, bočnice, háky','1×',car,[rr(-231,592,233,751,14)]+two(lambda s:rr(min(s*399,s*531),556,max(s*399,s*531),809,10))+two(lambda s:circ(s*372,547,35)),'výklenek SPZ 464 × 159 mm (x −231…+233, y 592–751); svislé bočnice nárazníku 132 × 253 (x ±399…±531, y 556–809); tažné oka/háky Ø≈70 při x ±372, y 547'))
P_.append(P('83_zrcatka','Zrcátka – pár (velká obdélníková)','2×',car,two(lambda s:rr(min(s*865,s*1029),1269,max(s*865,s*1029),1439,10)),'164 × 170 mm, x 865…1029, y 1269–1439 (šířka se zrcátky 2059); v bokorysu z 1425–1542 od předku'))
P_.append(P('84_strešní_nosic','Střešní nosič','1×',car,[rr(-601,1893,603,1929,6)],'šířka ≈ 1204 mm, y 1893–1929 (nad střechou); v bokorysu z 1931–3688 od předku (délka ≈ 1757)'))
P_.append(P('85_rezerva','Rezerva na zadních dveřích (zezadu)','1×',car,[circ(-264,1211,416),circ(-264,1211,190)],'vnější Ø≈ 832 mm (x −264, y 1211); disk Ø≈ 380; tloušťka v bokorysu ≈ 376 mm (z 0–376 od zádě); vlevo od osy',sym=False))
P_.append(P('86_zadni_okno_naraznik','Zadní okno + výklenek SPZ vzadu','1×',car,[rr(43,1286,729,1714,10),rr(-224,588,233,776,12)],'zadní okno (vpravo od osy) ≈ 686 × 428 mm (x 43…729, y 1286–1714); výklenek SPZ 457 × 188 (x −224…+233, y 588–776)',sym=False))
P_.append(P('87_kliky_svetla','Kliky, boční značka, rohová světla (bokorys)','2×',car,[rr(0,0,166,60,10),rr(300,0,466,60,10),rr(800,10,910,56,6),rr(1000,-30,1125,230,12),rr(1200,-20,1360,210,12)],'klika přední 166 × 60 mm (z 1978–2144 od předku, y 1114–1174), zadní klika z 2805–2968; boční směrovka 109 × 46 (z 1101–1210, y 1024–1070); zadní rohové světlo 125 × 259 (z 399–523 od zádě, y 860–1120); přední rohové světlo 160 × 272 (z 117–277, y 842–1114); polohy na listu schematicky',sym=False))
json.dump(P_,open('traffic_jeep_manual.json','w'))
