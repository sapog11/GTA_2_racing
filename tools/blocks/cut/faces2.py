import json,math,glob,pickle,sys
D=sys.argv[1];BB=dict(klise=(50.674,14.010,50.664,14.025),predlice=(50.664,13.980,50.655,13.998),strekov=(50.657,14.056,50.647,14.074),terasa=(50.688,14.020,50.678,14.040),brezno=(50.677,14.062,50.667,14.082))[D]
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import polygonize,unary_union
from PIL import Image,ImageDraw
K=60/9.6
def G(la,lo):return((lo-13.98)*111320*math.cos(math.radians(50.66))*K,(50.80-la)*111320*K)
N={};W={};R={}
for f in sorted(glob.glob('m_'+D+'_*.json')):
    for x in json.load(open(f))['elements']:({'node':N,'way':W,'relation':R}[x['type']])[x['id']]=x
geo=lambda w:[G(N[i]['lat'],N[i]['lon']) for i in w['nodes'] if i in N]
B=[]
for w in W.values():
    if 'building' in w.get('tags',{}):
        g=geo(w)
        if len(g)>3 and len(g)==len(w['nodes']):B.append(('w%d'%w['id'],Polygon(g).buffer(0),w['tags']))
for r in R.values():
    if 'building' in r.get('tags',{}):
        ls=[LineString(geo(W[m['ref']])) for m in r['members'] if m['type']=='way' and m['role']=='outer' and m['ref'] in W and len(geo(W[m['ref']]))>1]
        for i,p in enumerate(polygonize(unary_union(ls))):B.append(('r%d_%d'%(r['id'],i),p,r['tags']))
A=[(Point(G(n['lat'],n['lon'])),n['tags']) for n in N.values() if 'addr:streetnumber' in n.get('tags',{})]
g=json.load(open('g_'+D+'.json'));E=[(e['w'],[tuple(p) for p in e['p']]) for e in g['E'] if len(e['p'])>1]
F=list(polygonize(unary_union([LineString(p) for _,p in E])))
rd=unary_union([LineString(p).buffer(w*30) for w,p in E])
c=G((BB[0]+BB[2])/2,(BB[1]+BB[3])/2);O=[]
for f in F:
    hs=[b for b in B if f.contains(b[1].centroid)]
    if len(hs)<2 or f.area<60000:continue
    free=f.difference(rd).area/f.area
    O.append({'f':f,'h':hs,'free':free,'d':f.centroid.distance(Point(c))})
O.sort(key=lambda o:o['d']);pickle.dump((O,E,A,B),open('faces_'+D+'.pkl','wb'))
S=.16;a=G(BB[0],BB[1]);z=G(BB[2],BB[3]);i=Image.new('RGB',(int((z[0]-a[0])*S),int((z[1]-a[1])*S)),(25,28,36));d=ImageDraw.Draw(i);T=lambda p:((p[0]-a[0])*S,(p[1]-a[1])*S)
import colorsys
for n,o in enumerate(O):
    d.polygon([T(p) for p in o['f'].exterior.coords],fill=tuple(int(v*110) for v in colorsys.hsv_to_rgb(n*.37%1,.6,1)))
for _,p in E:d.line([T(q) for q in p],fill=(255,230,60),width=2)
for _,p,t in B:
    for q in ([p] if p.geom_type=='Polygon' else p.geoms):d.polygon([T(v) for v in q.exterior.coords],fill=(90,200,235))
for x,y,w,h,ch in g['big']:d.rectangle([*T((x,y)),*T((x+w,y+h))],outline=(255,0,0) if ch else (255,0,255),width=3)
for n,o in enumerate(O):
    p=T(o['f'].representative_point().coords[0]);d.rectangle([p[0]-14,p[1]-9,p[0]+14,p[1]+9],fill='black');d.text((p[0]-8,p[1]-6),str(n),fill='white')
    if n<26:
        nm=[t['name'] for _,_,t in o['h'] if 'name' in t];st={}
        for pt,t in A:
            if o['f'].contains(pt):st[t.get('addr:street')]=st.get(t.get('addr:street'),0)+1
        print(n,round(o['d']),'domů',len(o['h']),'free',round(o['free'],2),'plocha',round(o['f'].area/3600),dict(sorted(st.items(),key=lambda x:-x[1])[:3]) if st else '',nm)
i.save('faces_'+D+'.png');print(i.size,len(O))
