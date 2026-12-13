#!/usr/bin/env python3
"""Writes the ТЗ documents: design/cars/*.md (+F upgrades), koncept_z_platform.md, city_vehicles.md, design/planes/*.md.
Run from the pipeline scratch dir for the car sections (needs gen_md.doc + <id>_an.json) - see tools/pipeline/README.md."""
import json,os,sys,re,math
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');D=os.path.join(ROOT,'design')
KITS=json.load(open(os.path.join(D,'upgrades','kits.json')))
ZB={ # from public/r3.js R3.ZB (Z-platform garage config)
'dzip':dict(w=1,sx=1,sy=1.3,kit=[],hl='round',tl='slim',cls='hatch'),
'krosik':dict(w=1,sx=1,sy=1.2,kit=[],hl='slim',tl='slim',cls='hatch'),
'civka':dict(w=.95,sx=.86,sy=1.17,kit=['lip','duck'],hl='oval',tl='round',cls='hatch'),
'felda':dict(w=.95,sx=.85,sy=1.15,kit=['rally','flaps'],hl='stock',tl='vertical',cls='hatch'),
'golfik':dict(w=.97,sx=.86,sy=1.14,kit=['lip','skirts'],hl='blade',tl='split',cls='hatch'),
'bavorak':dict(w=1,sx=1,sy=1.07,kit=['duck','skirts'],hl='angel',tl='split',cls='sedan'),
'imprezka':dict(w=1,sx=.96,sy=1.09,kit=['wing','scoop','flaps'],hl='oval',tl='round',cls='rally'),
'koncept':dict(w=1,sx=1,sy=1.09,kit=[],hl='led',tl='bar',cls='sport'),
'supka':dict(w=1.02,sx=1,sy=1.1,kit=['wing','skirts'],hl='popup',tl='round',cls='sport')}
L_MM={'golfik':4149,'bavorak':4471,'imprezka':4340,'felda':3855,'supka':4520,'civka':4000,'dzip':4400,'krosik':4300,'koncept':4650}
STOCK_MAP={'wing':'wing','duck':'duck','skirts':'skirts','scoop':'scoop','flaps':'flaps','blower':'blower','pipes':'pipes','rally':'rally','lip':None}
TL_MAP={'bar':'tail_bar','split':'tail_split','round':'tail_round','vertical':'tail_vertical'}
MARK='<!-- UPGRADES -->'
def upgrades_md(id):
    z=ZB.get(id)
    if not z:return "## F. Modernizace\nPro provozní vozy (`traffic_*`) hra tuning-kity nepoužívá – žádné modernizace.\n"
    f=L_MM[id]/46;fy=f*z['sy']/z['sx'];fz=f*z['w']/z['sx']
    o=[f"## F. Modernizace / tuning (design/upgrades/*.png, katalog `design/upgrades/kits.json`)\n",
       f"Platforma Koncept Z: hra staví toto auto na modelu Koncept Z a škáluje ho (`R3.ZB.{id}`): **w = {z['w']}**, **sx = {z['sx']}**, **sy = {z['sy']}**, třída `{z['cls']}`. Přepočet: 1 u (jednotka kitu) = **{f:.1f} mm** podélně, **{fy:.1f} mm** svisle, **{fz:.1f} mm** příčně (délka auta {L_MM[id]} mm / 46; výška × sy/sx; šířka × w/sx).\n",
       f"Základní výbava (stock): kit = {z['kit'] or '–'}, přední světla `{z['hl']}`, zadní světla `{z['tl']}`.\n",
       "| modernizace | list | rozměr na tomto autě (d × v × š, mm) | poznámka |","|---|---|---|---|"]
    for k,v in KITS.items():
        mn,mx=v['bbox_u'];gx,gy,gz=v['group_scale']
        dx=(mx[0]-mn[0])*f;dy=(mx[1]-mn[1])*fy;dz=(mx[2]-mn[2])*fz
        stock=' (stock)' if k in z['kit'] or k==TL_MAP.get(z['tl']) else ''
        o.append(f"| {v['name']}{stock} | `design/upgrades/{k}.png` | {round(dx)} × {round(dy)} × {round(dz)} | {v['note'][:110]} |")
    o+=["\nDalší volby tuning-menu (`SAVE.tune[id]`): `wing`, `low` (snížení 0.8·zs), `tint`, `armor` (pancíř, šířka ×1.04), `nos`, `eng`, `gbx`, `turbo`, `aero`, `zkit`, `grill` (none/front/both), `rims` (stock/five/mesh/deep/turbine/split/te/multi – `public/models/parts/rim_*.glb`, jednotkový poloměr 0.95 u), `hl` (stock/led/angel/eye/slim), `tl`, `cal` (barva třmenů), `roof`/`hood`/`mir` (barva dílu), `pat`/`graf` (polepy), `spz` (SPZ text), `sw` (volant).\n"]
    return '\n'.join(o)
def put_section(path,sec):
    t=open(path).read()
    if MARK in t:t=t.split(MARK)[0].rstrip()+'\n'
    open(path,'w').write(t.rstrip()+f"\n\n{MARK}\n{sec}\n")
if __name__=='__main__':
    for c in ZB:
        p=os.path.join(D,'cars',c+'.md')
        if os.path.exists(p):put_section(p,upgrades_md(c))
    print('ok')
