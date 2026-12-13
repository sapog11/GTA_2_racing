#!/usr/bin/env python3
"""koncept_z_platform.md, city_vehicles.md, planes md from node bboxes / defs. Run after glb_parts.py dumps (design/data)."""
import json,os,sys,glob,importlib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','blender','planes_v2'))
import glb_parts
from plane_sheets import Sheet,INK,RED,GR
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');D=os.path.join(ROOT,'design');M=os.path.join(ROOT,'public','models')
def mmv(a):return [round(v*1000) for v in a]
def table(rows,front='+Z'):
    o=["| uzel | materiál | min (x,y,z) mm | max (x,y,z) mm | rozměr š×v×d mm | △ |","|---|---|---|---|---|---|"]
    for r in rows:
        a,b=mmv(r['min']),mmv(r['max']);o.append(f"| {r['name']} | {', '.join(r['mats'])} | {a} | {b} | {b[0]-a[0]} × {b[1]-a[1]} × {b[2]-a[2]} | {r['tris']} |")
    return '\n'.join(o)

def fitdraw(sh,rows,view,box,label=True,grey=()):
    """box=(x0,y0,w,h) px; view side: horizontal=Z (front left), vertical=Y; top: horizontal=X, vertical=Z (front up)"""
    def pr(v):
        return (-v[2],v[1]) if view=='side' else (v[0],-v[2])
    pts=[]
    for r in rows:
        for c in range(4):
            v=[r['min'][0],r['min'][1],r['min'][2]]
            if c&1:v[0]=r['max'][0]
            if c&2:v[1]=r['max'][1];v[2]=r['max'][2]
            pts.append(pr(v));pts.append(pr([r['max'][0],r['max'][1],r['max'][2]]));pts.append(pr([r['min'][0],r['min'][1],r['min'][2]]))
    ax=[p[0] for p in pts];ay=[p[1] for p in pts];x0,x1,y0,y1=min(ax),max(ax),min(ay),max(ay)
    k=min(box[2]/(x1-x0),box[3]/(y1-y0))
    for r in rows:
        a=pr(r['min']);b=pr(r['max'])
        X=lambda v:box[0]+(v-x0)*k;Y=lambda v:box[1]+box[3]-(v-y0)*k if view=='side' else box[1]+(v-y0)*k
        xs=sorted([a[0],b[0]]);ys=sorted([a[1],b[1]])
        g=r['name'] in grey
        sh.line([(X(xs[0]),Y(ys[0])),(X(xs[1]),Y(ys[0])),(X(xs[1]),Y(ys[1])),(X(xs[0]),Y(ys[1]))],2 if g else 3,GR if g else INK,closed=True)
        if label and not g and (xs[1]-xs[0])*k>40:sh.text((X(xs[0])+4,min(Y(ys[0]),Y(ys[1]))+4),r['name'].replace('Interior',''),13,RED)
    return k
# ---- Koncept Z platform
rows=glb_parts.run(os.path.join(M,'koncept','CarConcept.gltf'))
json.dump(rows,open(os.path.join(D,'data','koncept_z_nodes.json'),'w'))
pas=json.load(open(os.path.join(M,'cars','ai','parts','koncept.json')))
inter=[r for r in rows if r['name'].startswith('Interior') or r['name']=='Engine']
body=[r for r in rows if not r['name'].startswith(('Interior','Wheel','node'))]
wh=[r for r in rows if r['name'].startswith('Wheel') or r['name'].startswith('node')]
# interior layout sheet (side: z forward->right? use glTF Z=front, show front left)
def lay(view,fn,title):
    sh=Sheet(title,"uzly InteriorXxx z CarConcept.gltf • osy glTF: X vpravo, Y nahoru, Z dopředu • mm (šedě: kostra/podlaha/sloupky)",1600,1000)
    k=fitdraw(sh,inter,view,(60,130,1480,820),True,('InteriorFloor','InteriorMid','InteriorCage','InteriorPillar','InteriorFloormats','InteriorRearPanels','InteriorRearHatch'))
    sh.text((60,960),f"měřítko {k*0.1:.1f} px/100 mm",16,GR);sh.save(os.path.join(D,'cars','interior',fn))
os.makedirs(os.path.join(D,'cars','interior'),exist_ok=True)
lay('side','koncept_z_bokorys.png','Interiér Koncept Z – bokorys (předek vlevo)');lay('top','koncept_z_pudorys.png','Interiér Koncept Z – půdorys (předek nahoře)')
t=["# ТЗ: платформа Koncept Z (Khronos CarConcept, CC-BY 4.0) – кузов, салон, колёса\n",
"> Все гаражные машины (`R3.ZB`: civka, dzip, krosik, felda, golfik, bavorak, imprezka, koncept, supka) строятся на этой модели и масштабируются (`w`,`sx`,`sy`). Салон и приборная панель у всех **общие** – ниже точные размеры узлов. Источник: `public/models/koncept/CarConcept.gltf`; таблицы генерирует `tools/glb_parts.py`, сырые данные `design/data/koncept_z_nodes.json`.\n",
f"Размеры авто (паспорт `public/models/cars/ai/parts/koncept.json`): **{pas['length_mm']} × {pas['width_mm']} × {pas['height_mm']} мм**. Оси glTF: X вправо, Y вверх, **Z вперёд** (перед = +Z, зад = −Z).\n",
"Колёса: передние ось x≈±(650…1350), z≈+1000…+2000, радиус ≈ 480; задние z≈−1800…−800. Тормозные диски/колодки отдельными узлами (`WheelXxxBrakeDisc/Pad`), шины – узлы `node84/89/94/99` (Tireside/Tiretread). Bbox колёс повёрнут трансформацией узла – для точной геометрии использовать `fit` в паспорте.\n",
"## Салон (палуба изнутри)\n","Чертежи: `design/cars/interior/koncept_z_bokorys.png`, `koncept_z_pudorys.png` (прямоугольники = bbox узлов; серые = каркас/пол/стойки).\n","Ключевые числа руля/педалей (мм, ось Z вперёд):\n",
"- руль (`InteriorSteeringWheel01/02`): диаметр ≈ 370 (x −186…182), высота 497–815, z 861–1007; ступица/эмблема-кольцо y≈613–655; колонка `SteeringColumn` z 1251–1549, высота 456–681; приборка `SteeringDash` 414 × 139 × 365.\n",
"- педали: газ x −105…−45, тормоз x −3…156, высота 129–306 / 191–269, z 1458–1575.\n",
"- сиденья `SeatsColor1/2` x ±791, высота до 1069, z −1345…1082 (два ряда: передние и задняя лавка); рамы `SeatsFrame1/2`.\n",
"- приборная панель `DashMid` 1450 × 720 × 527 (z 1281–1808, высота 133–853), `DashSides` 2050 × 738 × 834.\n","\n### Салон – все узлы\n",table(inter),
"\n## Кузов – все узлы (раздельные детали уже готовы!)\n",table(body),"\n## Колёса и подвеска\n",table(wh),
"\n## Паспорт AI-версии (Blender split, `parts/koncept.json`)\n","| деталь | вид | размер мм | центр | шарнир | угол ° |\n|---|---|---|---|---|---|"]
for k,v in pas['parts'].items():t.append(f"| {k} | {v['kind']} | {v['size_mm']} | {v['center_mm']} | {v.get('hinge')} | pitch {v.get('pitch_deg')} yaw {v.get('yaw_deg')} |")
t.append("\n## Модернизации\nСм. `design/upgrades/` и раздел F в `design/cars/<id>.md` (масштаб: 1 u = длина/46).\n\n## История\n| дата | что |\n|---|---|\n| 2026-12-13 | первая выгрузка всех узлов и размеров |\n")
open(os.path.join(D,'cars','koncept_z_platform.md'),'w').write('\n'.join(t))
# ---- city vehicles
t=["# ТЗ: городские машины (`public/models/cars/*.glb`)\n","> Узловые bbox (мм, оси glTF). Генерирует `tools/glb_parts.py`; сырые данные `design/data/cars_*.json`. Провозные AI-машины `traffic_*` – см. `design/cars/traffic_*.md` (листы деталей).\n"]
for f in sorted(glob.glob(os.path.join(M,'cars','*.glb'))):
    n=os.path.basename(f)[:-4];r=glb_parts.run(f)
    mn=[min(x['min'][i] for x in r) for i in range(3)];mx=[max(x['max'][i] for x in r) for i in range(3)];s=[round((mx[i]-mn[i])*1000) for i in range(3)]
    t.append(f"## {n}\nГабарит модели (в единицах файла ×1000): **{s[0]} × {s[1]} × {s[2]}**, узлов {len(r)}.\n");t.append(table(r[:40]));t.append('')
t.append("## История\n| дата | что |\n|---|---|\n| 2026-12-13 | выгрузка узлов |\n")
open(os.path.join(D,'cars','city_vehicles.md'),'w').write('\n'.join(t))
# ---- planes
NAMES={'koncept':('Koncept Z (letoun)','secret stealth delta, game id koncept'),'jet':('Stíhačka JET',''),'sport':('Sportovní ANDĚL',''),'liner':('LABE AIR',''),'su7':('Su-7B','')}
for id,(t_,_) in NAMES.items():
    m=importlib.import_module(id+'_def');sp=json.load(open(os.path.join(D,'planes',id,'spec.json')))
    L=[f"# ТЗ: самолёт {t_} (`{id}`)\n",f"> Источник истины – `blender/planes_v2/{id}_def.py` (метры, +X нос, +Y левое крыло, +Z вверх). Листы: `design/planes/{id}/*.png` (генерирует `tools/plane_sheets.py`). Любое изменение def → перегенерировать и дописать «История».\n",
       f"**Длина фюзеляжа {sp['length_m']} м, размах {sp['span_m']} м, высота {sp['height_m']} м.**\n","## Листы\n- `01_pudorys.png` – вид сверху (контур фюзеляжа, крылья, фонарь)\n- `02_bokorys.png` – вид сбоку (верх/низ линии, киль, фонарь)\n- `03_celo_rezy.png` – вид спереди + сечения фюзеляжа (выпуклые линии)\n- `04…06_*.png` – крыло/стабилизатор/киль с размерами\n- `07_rezy.png` – все станции сечений с шириной/высотой\n","## Несущие поверхности\n","| поверхность | размах/длина м | хорда корень/конец м | сужение | стреловидность LE/TE ° | V-угол ° | толщина корень/конец мм | площадь половины м² |","|---|---|---|---|---|---|---|---|"]
    for k,v in sp['surfaces'].items():L.append(f"| {k} | {v['span_m']} | {v['root_chord_m']} / {v['tip_chord_m']} | {v['taper']} | {v['le_sweep_deg']} / {v['te_sweep_deg']} | {v['dihedral_deg']} | {v['thick_root_mm']} / {v['thick_tip_mm']} | {v['area_m2']} |")
    L+=["\n## Станции фюзеляжа (сечения, мм)\n","| x | ширина | высота | верх | низ | zc |","|---|---|---|---|---|---|"]
    for s in sp['stations']:L.append(f"| {s['x_mm']} | {s['width_mm']} | {s['height_mm']} | {s['top_mm']} | {s['bottom_mm']} | {s['zc_mm']} |")
    L.append(f"\nПоказатель суперэллипса сечения: **{getattr(m,'SUPER_N',2.0)}** (2 = эллипс, больше = «квадратнее», выпуклые линии).\n")
    L.append("## Остальные параметры def\n```")
    for k in dir(m):
        if k.isupper() and k not in('SECTIONS','WING','HSTAB','STAB','VTAIL','FIN','FUS','WIN_X'):L.append(f"{k} = {getattr(m,k)}")
    L.append("```\n")
    ck=os.path.join(M,'planes','ck_'+id+'.glb')
    if os.path.exists(ck):
        r=glb_parts.run(ck);L+=["## Кабина (интерьер) `public/models/planes/ck_%s.glb`\n"%id,table(r),"\nЦвет/материалы кабины: см. `blender/cockpits/cockpit_build.py`, `cockpit_tex.py`. Лист: `design/planes/%s/08_kabina.png`.\n"%id]
        sh=Sheet(f"{t_} – kabina (uzly, mm)","vlevo bokorys (předek vlevo), vpravo půdorys (předek nahoře) • osy glTF",1600,900)
        fitdraw(sh,r,'side',(40,130,740,700));fitdraw(sh,r,'top',(840,130,720,700))
        sh.save(os.path.join(D,'planes',id,'08_kabina.png'))
    L.append("\n## История\n| дата | что |\n|---|---|\n| 2026-12-13 | чертежи из def: виды, сечения, поверхности |\n")
    open(os.path.join(D,'planes',id+'.md'),'w').write('\n'.join(L))
print('ok')
