"""Append a REALISM-MANUAL table to design/cars/<id>.md from design/cars/realism/<id>.json (+ optional notes list in json 'notes')."""
import sys,os,json
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
def run(c):
    j=json.load(open(os.path.join(ROOT,'design/cars/realism',c+'.json')))
    o='\n## REALISM-MANUAL v2 (замер по чек-листу реализма, 13.12.2026; линейка = старый GLB, ±15–20 мм)\n\nЛист: `design/blueprints/%s_realism.png`; данные: `design/cars/realism/%s.json` (бок: x = z от носа, зад: x от оси, y от земли, мм).\n\n| вид | элемент | координаты (мм) |\n|---|---|---|\n'%(c,c)
    for kind,names in(('side','бок'),('rear','зад')):
        for it in j.get(kind,[]):
            if not it.get('label'):continue
            if it['t']=='rect':co='x %d…%d, y %d…%d (%d × %d)'%(it['x0'],it['x1'],it['y0'],it['y1'],abs(it['x1']-it['x0']),abs(it['y1']-it['y0']))
            elif it['t']=='poly':co='полигон '+'; '.join('(%d,%d)'%tuple(p) for p in it['pts'])
            else:co='центр (%d,%d), Ø %d'%(it['x'],it['y'],2*it['r'])
            o+='| %s | %s | %s |\n'%(names,it['label'],co)
    for n in j.get('notes',[]):o+='\n- '+n
    p=os.path.join(ROOT,'design/cars',c+'.md')
    if '## REALISM-MANUAL v2' in open(p).read():print('already',c);return
    open(p,'a').write(o);print('ok',c)
for c in sys.argv[1:]:run(c)
