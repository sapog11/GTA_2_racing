import json,sys,build_car as b
NAMES={'bavorak':'Bavorák E46','imprezka':'Imprezka WRX','felda':'Škodovka Felda Turbo','supka':'Toyda Supka','golfik':'Golfík IV GTI'}
for c in sys.argv[1:]:
    d,mm,L,a,peak,ws,rg,P,info=b.build(c,{})
    for p in P:
        p['car']=NAMES.get(c,c)
        if p.get('sym'):p['axis']=0
        # tyto listy y-up; zadní nárazník top fallback
    json.dump(dict(parts=P,info=info,L=L,peak=peak,ws=ws,rg=rg,mm=mm,sz=d['sz']),open(f'{c}_parts.json','w'))
    print(c,len(P))
