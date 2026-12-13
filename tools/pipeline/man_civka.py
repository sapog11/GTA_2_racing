from manlib import *
car='Civka (Drago)'
two=lambda f:[f(1),f(-1)]
P_=[]
P_.append(P('80_spodni_mrizka','Spodní mřížka (s výřezem pro SPZ)','1×',car,[[[-434,259],[425,259],[425,427],[-434,427]],rr(-168,348,165,528,10)]+[rect(-434,y-3,425,y+3) for y in(300,345,385)]+[rect(x-4,259,x+4,427) for x in(-300,-150,-10,130,270)],'mřížka ≈ 859 × 168 mm (x −434…+425, y 259–427), 3 vodorovné lamely, svislé příčky ≈ x −300/−150/−10/+130/+270; výřez/výklenek SPZ 333 × 180 (x −168…+165, y 348–528) zasahuje nahoru nad mřížku'))
P_.append(P('81_svetla_predni','Přední světla – pár','2×',car,two(lambda s:rr(min(s*427,s*780),522,max(s*427,s*780),664,16)),'≈ 353 × 142 mm, x 427…780, y 522–664; vpravo kontura není čistá, vzato zrcadlově z levé strany'))
P_.append(P('82_mlhovky_nasavani','Boční nasávání / mlhovky v nárazníku','2×',car,two(lambda s:rr(min(s*440,s*714),312,max(s*440,s*714),427,14))+[rect(s*440+(14 if s>0 else -14),y-3,s*714,y+3) for s in(1,-1) for y in(345,375,402)] if False else two(lambda s:rr(min(s*440,s*714),312,max(s*440,s*714),427,14)),'každé ≈ 274 × 115 mm, x 440…714, y 312–427; uvnitř 3–4 vodorovné lamely'))
P_.append(P('83_zrcatka_par','Zrcátka – pár','2×',car,two(lambda s:rr(min(s*745,s*939),843,max(s*745,s*939),975,16)),'194 × 132 mm, x 745…939, y 843–975 (šířka se zrcátky 1878); v bokorysu z 1473–1709 od předku'))
P_.append(P('84_zadni_kulata_dvojice','Zadní kulaté dvojice u nárazníku (2+2)','4×',car,[circ(-474,269,40),circ(-396,269,40),circ(400,269,40),circ(477,269,40)],'Ø≈ 80 mm, středy x −474/−396/+400/+477, y 269 – nízko u spodku nárazníku; účel (couvací/mlhová/výfuk?) ověřit',sym=False))
P_.append(P('85_zadni_klika_SPZ','Zadní výklenek (klika/SPZ) + stěrač','1×',car,[rr(-156,717,159,802,12),rr(-415,936,42,975,6)],'výklenek 315 × 85 mm (x −156…+159, y 717–802); zadní stěrač 457 × 39 mm (x −415…+42, y 936–975)',sym=False))
P_.append(P('86_strešní_spoiler','Střešní spoiler (zadní)','1×',car,[[[-535,1195],[548,1195],[520,1300],[-510,1300]]],'≈ 1083 mm široký, y 1195–1300; v bokorysu z 351–582 od zádi (délka ≈ 230 mm)'))
P_.append(P('87_klika_bok','Klika dveří + zadní světlo (bokorys) + boční výdech','2×',car,[rr(0,0,153,35,10),rr(400,-80,670,38,20),rr(750,-60,810,40,6)],'klika 153 × 35 mm, z 2345–2498 od předku, y ≈ 735; zadní světlo v bokorysu 270 × 118 (z 87–358 od zádi, y 676–794); boční výdech vpředu 60 × 100 (z 106–165, y 323–429); polohy na listu jen schematicky',sym=False))
json.dump(P_,open('civka_manual.json','w'))
