import json,math
def rr(x0,y0,x1,y1,r=12):
    pts=[]
    for cx,cy,a0 in((x1-r,y1-r,0),(x0+r,y1-r,90),(x0+r,y0+r,180),(x1-r,y0+r,270)):
        for i in range(7):
            a=math.radians(a0+90*i/6);pts.append([round(cx+r*math.cos(a)),round(cy+r*math.sin(a))])
    return pts
def circ(cx,cy,r,n=36):return [[round(cx+r*math.cos(2*math.pi*i/n)),round(cy+r*math.sin(2*math.pi*i/n))] for i in range(n)]
def rect(x0,y0,x1,y1):return [[x0,y0],[x1,y0],[x1,y1],[x0,y1]]
car='Bavorák E46'
P=[]
# lower grille (frame trapezoid + 3 slats + 3 dividers) axis 0
g=[[-491,265],[491,265],[519,402],[-519,402]]
P.append(dict(id='80_spodni_mrizka',t='Spodní mřížka (souměrná)',n='1×',sym=1,axis=0,car=car,loops=[g]+[rect(-519+(8 if y==309 else 0)*0,y-5,519,y+5) for y in(309,357)]+[rect(x-5,265,x+5,402) for x in(-272,0,271)],
 dims=[{y:430,x0:-519,x1:519,t:'1037'},{y:430,x0:-272,x1:0,t:'271'},{y:430,x0:0,x1:271,t:'271'}] if False else [],
 note='z pohledu zepředu: šířka nahoře 1037, dole 982 mm, výška 265–402 (137 mm); 2 vodorovné lamely po 48 mm (y 309, 357), 3 svislé příčky v x −272/0/+271 (rozteč 271); zapuštění od nosu nárazníku 100–220 mm'))
L=[];
for s in(-1,1):
    L+= [[ (s*x) for x in (0,0)] ] if False else []
hl=[]
for s in(-1,1):
    x0,x1=sorted([s*396,s*796]);hl.append(rr(x0,551,x1,719,40))
    hl.append(circ(s*708,634,70));hl.append(circ(s*510,634,80))
P.append(dict(id='81_svetla_predni_par',t='Přední světla – pár (souměrně)',n='2×',sym=1,axis=0,car=car,loops=hl,note='pouzdro 400 × 168 mm (x 396…796, y 551–719); dva kulaté reflektory: vnitřní Ø 160 (x 510), vnější Ø 140 (x 708), osa y 634; základna mezi vnitřními okraji pouzder 792 mm'))
fg=[rr(*sorted([s*587,s*780]),303,*([392]) ,25) if False else rr(min(s*587,s*780),303,max(s*587,s*780),392,25) for s in(-1,1)]
P.append(dict(id='82_mlhovky_par',t='Mlhovky / spodní otvory – pár',n='2×',sym=1,axis=0,car=car,loops=fg,note='každá 193 × 89 mm, x 587…780 od osy, y 303–392; základna mezi vnitřními okraji 1174 mm'))
P.append(dict(id='83_spz_predni_vyklenek',t='Výklenek SPZ vpředu',n='1×',sym=1,axis=0,car=car,loops=[rr(-288,392,288,534,14)],note='579 × 142 mm, y 392–534 (nad ním spára kapoty/nárazníku y 534); samotná značka 520 × 110 mm'))
P.append(dict(id='84_spz_zadni_vyklenek',t='Výklenek SPZ vzadu',n='1×',sym=1,axis=0,car=car,loops=[rr(-174,394,174,529,10)],note='348 × 135 mm, y 394–529 (značku 520 × 110 mm model nezobrazuje celou – ověřit); pod ní kufr: horní hrana 800 mm lišta 343 mm široká'))
P.append(dict(id='85_vyfuk_par',t='Výfuk – dvojice koncovek (souměrně)',n='2×',sym=1,axis=0,car=car,loops=[circ(s*487,290,67) for s in(-1,1)]+[circ(s*487,290,47) for s in(-1,1)],note='osa x ±487 mm, výška osy 290 mm; vnější Ø 134 mm, vnitřní Ø 94 mm; spodní hrana nárazníku 148 mm'))
P.append(dict(id='86_zrcatka_par',t='Zrcátka – pár (zepředu)',n='2×',sym=1,axis=0,car=car,loops=[rr(min(s*775,s*1004),913,max(s*775,s*1004),1041,30) for s in(-1,1)],note='každé 229 × 128 mm, x 775…1004 od osy (celková šířka se zrcátky 2008 mm), výška 913–1041 mm; v bokorysu z 1669–1906 mm od předku'))
P.append(dict(id='87_klika',t='Klika dveří (bok)',n='2×',car=car,loops=[rr(0,0,193,35,10)],note='193 × 35 mm, v modelu y 733–768 mm, z 2500–2693 mm od předku; model má jedny dveře na straně'))
json.dump(P,open('bavorak_manual.json','w'))
