import json,sys,gen
PROTO={'golfik':dict(t='Golfík IV GTI',p='VW Golf IV (3dv.)',L=4149,W=1735,H=1440,WB=2511,tr='1513 / 1494',ty='205/55 R16 (GTI 225/45 R17)',rim='6.5–7.5J ×16/17, 5×100'),
'bavorak':dict(t='Bavorák E46',p='BMW řady 3 E46 sedan',L=4471,W=1739,H=1415,WB=2725,tr='1480 / 1488',ty='205/55 R16 … 225/45 R17',rim='7–7.5J ×16/17, 5×120'),
'imprezka':dict(t='Imprezka WRX',p='Subaru Impreza WRX (GC8)',L=4340,W=1690,H=1405,WB=2520,tr='1460 / 1455',ty='205/55 R16',rim='6.5–7J ×16/17, 5×100'),
'felda':dict(t='Škodovka Felda Turbo',p='Škoda Felicia',L=3855,W=1635,H=1415,WB=2450,tr='1385 / 1400',ty='165/70 R13 … 185/60 R14',rim='5J ×13/14, 4×100'),
'supka':dict(t='Toyda Supka',p='Toyota Supra A80',L=4520,W=1810,H=1265,WB=2550,tr='1520 / 1535',ty='235/45 ZR17 / 255/40 ZR17',rim='8J ×17 / 10J ×17, 5×114.3')}
PROTO.update({
'civka':dict(t='Civka (Drago)',p='kompaktní japonský hatchback ~2001 (Honda Civic EK/EP, orientačně)',L=4000,W=1700,H=1380,WB=2620,tr='–',ty='195/55 R15',rim='6J ×15, 4×100'),
'dzip':dict(t='Džíp',p='terénní SUV (orientačně)',L=4400,W=1850,H=1800,WB=2650,tr='–',ty='235/70 R16',rim='7J ×16, 5×139.7'),
'krosik':dict(t='Krosík',p='crossover (orientačně)',L=4300,W=1800,H=1600,WB=2650,tr='–',ty='215/60 R16',rim='6.5J ×16, 5×114.3'),
'koncept':dict(t='Koncept Z (auto)',p='Khronos CarConcept (CC-BY 4.0), 4650×2130×1128 mm',L=4650,W=2130,H=1128,WB=2744,tr='–',ty='viz platforma',rim='viz platforma'),
'traffic_kombi':dict(t='Kombi (provoz)',p='kombi (orientačně)',L=4650,W=1750,H=1450,WB=2700,tr='–',ty='195/65 R15',rim='6J ×15'),
'traffic_taxi':dict(t='Taxi (provoz)',p='sedan taxi (orientačně)',L=4800,W=1800,H=1450,WB=2750,tr='–',ty='205/60 R16',rim='6.5J ×16'),
'traffic_police':dict(t='Policie (provoz)',p='policejní sedan (orientačně)',L=4800,W=1830,H=1480,WB=2750,tr='–',ty='215/60 R16',rim='6.5J ×16'),
'traffic_jeep':dict(t='Jeep (provoz)',p='terénní SUV (orientačně)',L=4400,W=1850,H=1850,WB=2650,tr='–',ty='235/70 R16',rim='7J ×16'),
'traffic_sedan':dict(t='Sedan (provoz)',p='sedan (orientačně)',L=4600,W=1780,H=1450,WB=2700,tr='–',ty='205/55 R16',rim='6.5J ×16'),
'traffic_mini':dict(t='Mini (provoz)',p='malý městský vůz (orientačně)',L=3600,W=1650,H=1500,WB=2400,tr='–',ty='175/65 R14',rim='5.5J ×14'),
'traffic_mpv':dict(t='MPV (provoz)',p='MPV (orientačně)',L=4500,W=1790,H=1650,WB=2750,tr='–',ty='205/60 R16',rim='6.5J ×16')})
def doc(id):
    pr=PROTO[id];J=json.load(open(f'{id}_parts.json'));info=J['info'];m=gen.metrics(id);P=J['parts']
    sp=json.load(open(f'/home/user/gta_2_racing/design/blueprints/{id}_parts/spec.json'))
    o=[]
    o.append(f"## A. Automaticky změřeno z modelu `public/models/cars/ai/{id}.glb` (hloubkové mapy + textura, ±10–20 mm)\n")
    o.append("Souřadnice: **z = vzdálenost od předního konce (mm), výška od země, x od osy auta** (u bokorysu v listech je předek vpravo).\n")
    o.append(f"| veličina | model | prototyp ({pr['p']}) |\n|---|---|---|\n| délka | {round(J['L'])} | {pr['L']} |\n| šířka se zrcátky | {m['wid']} | {pr['W']} (bez zrcátek) |\n| šířka karoserie bez zrcátek (max, y<850) | {2*max(h for z,h in m['hw'])} | {pr['W']} |\n| výška | {m['hgt']} | {pr['H']} |\n| rozvor | {pr['WB']} (prototyp); model: osy kol viz níže | {pr['WB']} |\n| kolej | – | {pr['tr']} |\n| pneu / disky | viz kolo | {pr['ty']} / {pr['rim']} |\n")
    w=info.get('wheel')
    if w:o.append(f"**Kolo (model):** poloměr pneu {w['r']} mm, šířka {w['width']} mm, poloměr disku {w['rim']} mm; osy (z od předku, výška): {w['centres']}\n")
    o.append("### Úhly a rozdělení horní linie (osa auta)\n")
    o.append("| díl | z od–do | výška od–do | délka po ploše | úhel | šířka (začátek → konec, max) | vzepětí ±300 / ±500 |\n|---|---|---|---|---|---|---|")
    for k,v in info.items():
        if 'surf' in v:o.append(f"| {v['name']} | {v['z0']}–{v['z1']} | {v['h0']}→{v['h1']} | {v['surf']} | {v['ang']}° | {v['w0']} → {v['w1']} (max {v['wmax']}) | {v['crown'].get('300','–')} / {v['crown'].get('500','–')} |")
    o.append(f"\nVrchol střechy: z={J['peak']}, výška {m['roof'][1]}. Čelní sklo začíná z={J['ws'][0]}, končí z={J['ws'][1]}; zadní sklo z={J['rg'][0]}–{J['rg'][1]}.\n")
    o.append("### Boční okna (z textury, obrys v listech `7x_okno_boc`)\n")
    o.append("| okno | z od–do | výška od–do | šířka × výška |\n|---|---|---|---|")
    for k,v in info.items():
        if k.startswith('okno'):o.append(f"| {k[4:]} | {v['z0']}–{v['z1']} | {v['y0']}–{v['y1']} | {v['w']} × {v['h']} |")
    o.append("\n### Čelní / zadní sklo, světla, zrcátka (pohled zepředu/zezadu; x od osy)\n")
    o.append("| prvek | x od–do | výška od–do | šířka × výška |\n|---|---|---|---|")
    for k,l in(('30_celni_sklo','čelní sklo'),('31_zadni_sklo','zadní sklo')):
        v=info.get(k)
        if v:o.append(f"| {l} | {v['x0']}…{v['x1']} | {v['y0']}–{v['y1']} | {v['x1']-v['x0']} × {v['y1']-v['y0']} |")
    for k,l in(('40_svetlo_predni','přední světlo'),('41_mlhovka','spodní otvor / mlhovka'),('42_svetlo_zadni','zadní světlo'),('43_zrcatko','zrcátko')):
        v=info.get(k)
        if v:o.append(f"| {l} (jedno) | {v['x0']}…{v['x1']} | {v['y0']}–{v['y1']} | {v['w']} × {v['h']} |")
    o.append("\n### Nárazníky\n")
    for k,l in(('front_bumper','přední'),('rear_bumper','zadní')):
        v=info.get(k)
        if v:o.append(f"- {l}: výška do {v['top']} mm, šířka {v['w']} mm, vypouklost v půdorysu (výška 500): {v['conv']}")
    o.append("\n### Šířka karoserie podél délky (polovina, bez zrcátek, mm)\n"+', '.join(f"z{z}:{h}" for z,h in m['hw'])+"\n")
    o.append("### Náklon bočnice (polovina šířky v rovině vrcholu střechy: výška → polovina šířky)\n"+', '.join(f"{y}:{x}" for y,x in m['tum'])+"\n")
    o.append("### Konvexnost čel (z od nejvyššího bodu středu, mm)\n"+str(m['conv'])+"\n")
    o.append("## B. Listy dílů (`design/blueprints/%s_parts/`)\n"%id)
    o.append("| list | díl | ks | rozměr (š × v, mm) | poznámka |\n|---|---|---|---|---|")
    for p in sorted(sp,key=lambda p:p['id']):o.append(f"| {p['id']} | {p['t']} | {p['n']} | {p['w']} × {p['h']} | {p['note']} |")
    return '\n'.join(o)
if __name__=='__main__':
    id=sys.argv[1];print(doc(id)[:3000])
