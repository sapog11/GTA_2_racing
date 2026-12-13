from manlib import *
car='Koncept Z (auto)'
two=lambda f:[f(1),f(-1)]
P_=[]
P_.append(P('80_predni_mrizka','Přední mřížka (4 vodorovné lamely)','1×',car,[rr(-445,213,442,339,14)]+[rect(-430,y-3,428,y+3) for y in(223,254,282,312)],'887 × 126 mm (x −445…+442, y 213–339), 4 vodorovné lamely y ≈ 223/254/282/312'))
P_.append(P('81_svetla_predni','Přední světla – štíhlý proužek (pár)','2×',car,two(lambda s:[[s*932,548],[s*425,590],[s*425,650],[s*932,610]]),'tenký LED proužek zkosený k ose: ≈ 507 × 100 mm (x 425…932, y 548–650); kontura odhadnutá z čar'))
P_.append(P('82_bocni_nasavani_pred','Přední boční nasávání se žebry (pár)','2×',car,two(lambda s:rr(min(s*742,s*957),225,max(s*742,s*957),466,14)),'≈ 215 × 241 mm, x 742…957, y 225–466; žebra uvnitř (3–4 vodorovná); vpravo 752…942, y 238–428 – zprůměrováno'))
P_.append(P('83_zadni_svetla','Zadní světla – pásky (pár)','2×',car,two(lambda s:rr(min(s*432,s*837),738,max(s*432,s*837),833,12)),'≈ 405 × 95 mm, x 432…837, y 738–833 (kontura z čar nejistá)'))
P_.append(P('84_zadni_vetrani','Zadní větrání / lamely nad krytem','1×',car,[rr(-387,1020,347,1140,10)],'≈ 734 × 120 mm, x −387…+347, y 1020–1140; lamely nejasné (3–4 vodorovné čáry)'))
P_.append(P('85_difuzor_pruh','Zadní difuzor – lišta','1×',car,[rect(-723,130,721,143)],'lišta 1444 × 13 mm, y 130–143, x −723…+721 (spodní hrana nárazníku)'))
P_.append(P('86_bocni_lamely','Boční nasávání/lamely (bokorys)','2×',car,[rr(0,0,370,452,30)],'diagonální čepel: ≈ 370 × 452 mm, z 2686–3056 od předku, y 359–811',sym=False))
json.dump(P_,open('koncept_manual.json','w'))
