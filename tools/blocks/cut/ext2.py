# грань дорог -> tools/blocks/NN_name.json ; ext.py <n> <name>
import sys,pickle,json,re
from shapely.geometry import LineString
O,E,A,B=pickle.load(open(f'/tmp/kz/osm2/faces_{sys.argv[1]}.pkl','rb'));n=int(sys.argv[2]);o=O[n];f=o['f']
hs=[]
for id,p,t in o['h']:
    for q in ([p] if p.geom_type=='Polygon' else p.geoms):
        if q.area<200:continue
        try:lv=int(float(t.get('building:levels',0)))
        except:lv=0
        h={'p':[[round(a,1),round(b,1)] for a,b in q.exterior.coords[:-1]],'b':t['building'],'lv':lv}
        if t.get('name'):h['n']=t['name']
        if t.get('amenity')=='place_of_worship':h['b']='church'
        a=[x for pt,x in A if q.contains(pt)]
        if a:h['s']=a[0].get('addr:street');h['o']=a[0]['addr:streetnumber'];h['c']=a[0].get('addr:conscriptionnumber')
        hs.append(h)
ed=[[round(w,3),[[round(a,1),round(b,1)] for a,b in p]] for w,p in E if LineString(p).distance(f)<5]
json.dump({'src':'(c) OpenStreetMap contributors, ODbL','name':sys.argv[3],'region':[[round(a,1),round(b,1)] for a,b in f.exterior.coords[:-1]],'roads':ed,'houses':hs},open(f'/home/user/gta_2_racing/tools/blocks/{sys.argv[4]}.json','w'),ensure_ascii=False,separators=(',',':'))
print(sys.argv[3],len(hs),len(ed))
