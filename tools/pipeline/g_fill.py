import json,sys,os
D='/home/user/gta_2_racing/design/cars/'
MARK='<!-- G-AUTO -->'
def comps(l,view,H=99999):
    out=[]
    for c in l:
        if c['kind']!='np' or c['a']<400:continue
        xs=[p[0] for p in c['poly']];ys=[p[1] for p in c['poly']]
        if min(ys)>0.8*H:continue
        out.append(dict(x0=min(xs),x1=max(xs),y0=min(ys),y1=max(ys)))
    return out
def pairs(cs):
    """merge mirrored comps"""
    used=set();res=[]
    for i,a in enumerate(cs):
        if i in used:continue
        best=None
        for j,b in enumerate(cs):
            if j==i or j in used:continue
            if abs(a['y0']-b['y0'])<40 and abs(a['y1']-b['y1'])<40 and abs((a['x0']+a['x1'])+(b['x0']+b['x1']))<90:best=j;break
        if best is not None:
            b=cs[best];used|={i,best};r=a if a['x1']>0 else b;res.append(dict(r,pair=True))
        else:used.add(i);res.append(dict(a,pair=abs((a['x0']+a['x1'])/2)<60 and False))
    return res
def depth(id,view):
    d=json.load(open(f'{id}_an.json'));mm=d['mm'];f=d[view];ys=f['ys'];xs=f['xs'];z=f['z']
    return mm,ys,xs,z
def dmap(id,view):
    mm,ys,xs,z=depth(id,view)
    # nose reference = min z over centre columns
    L=json.load(open(f'{id}_an.json'))['sz'][2]*mm
    cols=[0,200,400,600,800]
    o=["| výška od země mm | "+" | ".join(f"x={c}" for c in cols)+" |","|---|"+"---|"*len(cols)]
    for yy in range(250,1000,50):
        iy=min(range(len(ys)),key=lambda i:abs(ys[i]*mm-yy));row=z[iy];cells=[]
        for c in cols:
            ix=min(range(len(xs)),key=lambda i:abs(xs[i]*mm-c));v=row[ix]
            cells.append('–' if v is None else str(round(v if view=='front' else L-v)))
        o.append(f"| {yy} | "+" | ".join(cells)+" |")
    return '\n'.join(o)
def block(id):
    seg=json.load(open(f'{id}_seg.json'));o=[MARK,"### Автозамер деталей (g_fill.py; ±15 мм; из текстуры + карты глубины)\n"]
    for view,lab in(('front','спереди'),('rear','сзади')):
        an=json.load(open(f'{id}_an.json'));H=an['sz'][1]*an['mm'];ps=pairs(comps(seg[view],view,H))
        o.append(f"**Элементы, видимые {lab}** (не окрашенные в цвет кузова; пара = левая+правая, симметрия проверена по оси x):\n")
        o.append("| # | x от–до | высота от–до | ширина × высота | пара | база между (внутр. края) | отступ от земли |\n|---|---|---|---|---|---|---|")
        for i,p in enumerate(sorted(ps,key=lambda p:(-p['y1'],p['x0']))):
            w=p['x1']-p['x0'];h=p['y1']-p['y0']
            if w<30 or h<20:continue
            base=f"{2*p['x0']}" if p['pair'] and p['x0']>0 else ''
            o.append(f"| {i+1} | {p['x0']}…{p['x1']} | {p['y0']}–{p['y1']} | {w} × {h} | {'да' if p['pair'] else '–'} | {base} | {p['y0']} |")
        o.append('')
    o.append("**Карта глубины фасада** (мм от крайней точки носа/кормы вглубь; ноль = самая выступающая точка; чем больше число — тем глубже; строка = высота, столбец = смещение от оси): передняя часть\n")
    o.append(dmap(id,'front'));o.append("\nзадняя часть:\n");o.append(dmap(id,'rear'))
    o.append("\nРазница значений между соседними строками/столбцами = выпуклость/утопленность решёток, бампера, капота (по ней видно «заглубление верхней решётки относительно бампера»).\n")
    return '\n'.join(o)
if __name__=='__main__':
    for id in sys.argv[1:]:
        p=D+id+'.md';t=open(p).read()
        if MARK in t:
            a=t.index(MARK);b=t.index('\n## ',a) if '\n## ' in t[a:] else len(t);t=t[:a]+t[b:]
        t=t.replace('\n## Открытые вопросы','\n'+block(id)+'\n## Открытые вопросы',1) if '\n## Открытые вопросы' in t else t
        # tick measured rows
        for k in('фары (пара)','противотуманки / вставки','задние фонари (форма в 3 видах)'):
            t=t.replace(f"| {k} |",f"| {k} |",1)
        t=t.replace("| ☐ |","| см. автозамер ниже ☐ |") if '| см. автозамер' not in t else t
        open(p,'w').write(t);print(id,'ok')
