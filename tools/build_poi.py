# Real shop/amenity positions from OpenStreetMap tiles -> public/map/poi.js  ([tx,ty,kind,name], tile coords).
# Business names are INVENTED (deterministic by OSM id); only landmarks (attractions/museums/castles...) keep their real names.
import glob,json,math,xml.etree.ElementTree as ET
LA1,LO0,TM=50.80,13.98,9.6;MY=111320;MX=111320*math.cos(math.radians(50.66))
P=lambda la,lo:((lo-LO0)*MX/TM,(LA1-la)*MY/TM)
TAIL=['U ANDĚLA','U LABE','ZORYX','U KOCOURA','NA ROHU','U TŘÍ HRUŠEK','U ŠIMONA','MODRÁ KOČKA','NA VLEČCE','VČELKA','U MOSTU','ÚSTECKÝ DVŮR','ANDĚLSKÁ','U PLEŠATÉHO','NA SKALCE','VELRYBA','U LOKOMOTIVY','NOVÝ SVĚT']
BASE={'bakery':'PEKÁRNA','hairdresser':'KADEŘNICTVÍ','clothes':'MÓDA','shoes':'OBUV','chemist':'DROGERIE','florist':'KVĚTINY','kiosk':'TRAFIKA','tobacco':'TABÁK','newsagent':'TRAFIKA','mobile_phone':'MOBILY','hardware':'ŽELEZÁŘSTVÍ','doityourself':'ŽELEZÁŘSTVÍ','car_repair':'AUTOSERVIS','car':'AUTOBAZAR','butcher':'ŘEZNICTVÍ','convenience':'POTRAVINY','supermarket':'SUPERMARKET','greengrocer':'ZELENINA','beauty':'KOSMETIKA','optician':'OPTIKA','jewelry':'ZLATNICTVÍ','books':'KNIHKUPECTVÍ','stationery':'PAPÍRNICTVÍ','toys':'HRAČKY','sports':'SPORT','bicycle':'CYKLO','electronics':'ELEKTRO','computer':'POČÍTAČE','furniture':'NÁBYTEK','alcohol':'VINOTÉKA','beverages':'NÁPOJE','pet':'ZVERIMEX','second_hand':'BAZAR','variety_store':'SMÍŠENÉ ZBOŽÍ','department_store':'OBCHODNÍ DŮM','mall':'OC','laundry':'PRÁDELNA','tailor':'KRAVECTVÍ','photo':'FOTO','massage':'MASÁŽE','tattoo':'TETOVÁNÍ','gift':'DARKY','confectionery':'CUKRÁRNA','bag':'KABELKY','craft':'DÍLNA'}
AM={'restaurant':'RESTAURACE','fast_food':'BISTRO','cafe':'KAVÁRNA','pub':'HOSPODA','bar':'BAR','pharmacy':'LÉKÁRNA','fuel':'BENZINA','bank':'BANKA','cinema':'KINO','post_office':'POŠTA','ice_cream':'ZMRZLINA','biergarten':'PIVNICE'}
LAND={'attraction','museum','viewpoint','gallery','zoo','theme_park'}
def nm(oid,base):h=abs(hash((oid)))%1000003;return f'{base} {TAIL[(int(oid)*2654435761>>7)%len(TAIL)]}'
nodes={};ways={};els=[]
for f in sorted(glob.glob('design/osm/tiles/*.xml')):
    for ev,el in ET.iterparse(f):
        if el.tag=='node':
            nodes[el.get('id')]=(float(el.get('lat')),float(el.get('lon')))
            tg={x.get('k'):x.get('v') for x in el.findall('tag')}
            if tg:els.append((el.get('id'),nodes[el.get('id')],tg))
            el.clear()
        elif el.tag=='way':
            tg={x.get('k'):x.get('v') for x in el.findall('tag')}
            if tg.get('shop') or tg.get('amenity') in AM or tg.get('tourism') in LAND or tg.get('historic'):
                pts=[nodes[n.get('ref')] for n in el.findall('nd') if n.get('ref') in nodes]
                if pts:els.append((el.get('id'),(sum(p[0] for p in pts)/len(pts),sum(p[1] for p in pts)/len(pts)),tg))
            el.clear()
out=[];seen=set()
for oid,(la,lo),tg in els:
    k=None;name=None
    if tg.get('tourism') in LAND or tg.get('historic') in('castle','monument','church'):
        if tg.get('name'):k='land';name=tg['name']
    elif tg.get('shop') :k='shop';name=nm(oid,BASE.get(tg['shop'],'OBCHOD'))
    elif tg.get('amenity') in AM:
        a=tg['amenity'];k={'pub':'bar','bar':'bar','restaurant':'cafe','fast_food':'cafe','cafe':'cafe','ice_cream':'cafe','biergarten':'bar'}.get(a,'shop');name=nm(oid,AM[a])
    if not k:continue
    x,y=P(la,lo)
    if x<0 or y<0:continue
    key=(round(x),round(y))
    if key in seen:continue
    seen.add(key);out.append([round(x,2),round(y,2),k,name])
x,y=P(50.6593435,14.0047271);out.append([round(x,2),round(y,2),'land','POLIKLINIKA U VLEČKY'])  # own company (U Vlečky 3086/6), real name allowed
open('public/map/poi.js','w',encoding='utf8').write('window.POI='+json.dumps(out,ensure_ascii=False,separators=(',',':'))+';')
import collections;print(len(out),collections.Counter(o[2] for o in out),[o for o in out if o[2]=='land'][:12])
