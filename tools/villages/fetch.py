#!/usr/bin/env python3
"""Výřez OpenStreetMap (map.json po dlaždicích .02x.015°) -> tools/villages/src.json.gz: silnice, domy, les, pole mezi Ústím a Děčínem.
python3 -I fetch.py <složka s n_*.json>"""
import json,glob,sys,os,gzip,re
N={};W={};R={}
for f in glob.glob(sys.argv[1]+'/*.json'):
    for e in json.load(open(f))['elements']:({'node':N,'way':W,'relation':R}[e['type']])[e['id']]=e
g=lambda w:[[round(N[n]['lat'],6),round(N[n]['lon'],6)] for n in w['nodes'] if n in N]
o={'roads':[],'houses':[],'forest':[],'open':[],'res':[],'places':[]}
for w in W.values():
    t=w.get('tags',{});h=t.get('highway')
    if h in('primary','secondary','tertiary','unclassified','residential','living_street','tertiary_link') and t.get('access') not in('private','no') and t.get('tunnel')!='yes':
        o['roads'].append([h,t.get('name',''),1 if t.get('bridge')=='yes' else 0,1 if t.get('oneway')=='yes' else 0,g(w)])
    elif t.get('building') and len(w['nodes'])>3:
        try:lv=int(float(t.get('building:levels','0')))
        except ValueError:lv=0
        o['houses'].append([t['building'] if t.get('amenity')!='place_of_worship' else 'church',lv,t.get('name',''),t.get('addr:street') or t.get('addr:place') or '',t.get('addr:streetnumber') or t.get('addr:conscriptionnumber') or '',t.get('addr:conscriptionnumber') or '',g(w)])
    elif t.get('landuse')=='forest' or t.get('natural') in('wood','scrub'):o['forest'].append(g(w))
    elif t.get('landuse')=='residential':o['res'].append(g(w))
for r in R.values():
    t=r.get('tags',{})
    if t.get('landuse')=='forest' or t.get('natural') in('wood','scrub'):
        for m in r['members']:
            if m['type']=='way' and m['ref'] in W:o['forest' if m['role']!='inner' else 'open'].append(g(W[m['ref']]))
for n in N.values():
    t=n.get('tags',{})
    if t.get('place') in('village','hamlet','town','suburb') and t.get('name'):o['places'].append([t['name'],t['place'],n['lat'],n['lon']])
o['cells']=[list(map(int,re.findall(r'\d+',os.path.basename(f)))) for f in sorted(glob.glob(sys.argv[1]+'/*.json'))]
p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'src.json.gz');open(p,'wb').write(gzip.compress(json.dumps(o,ensure_ascii=False,separators=(',',':')).encode(),9,mtime=0));print({k:len(v) for k,v in o.items()},os.path.getsize(p))
