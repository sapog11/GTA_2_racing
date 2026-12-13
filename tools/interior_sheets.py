#!/usr/bin/env python3
"""Interior (dashboard) sheets from the Figma/AI cockpit art public/art/cockpit/{old,mid,sport,future}.webp.
Scale: real steering-wheel diameter assumed per style (orientační); zones are fractions of the image."""
import os,sys,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');OUT=os.path.join(ROOT,'design','cars','interior')
RED=(190,40,40);INK=(34,34,34);PAPER=(243,239,228)
CARS={'old':'civka, felda, golfik','mid':'dzip, krosik, bavorak','sport':'imprezka, supka','future':'koncept'}
# wheel: (x0,x1 fraction of width, real diameter mm)
WHEEL={'old':(.06,.75,380),'mid':(.11,.89,370),'sport':(.05,.88,350),'future':(.06,.90,350)}
# zones: name -> (x0,y0,x1,y1) fractions
Z={'old':{'budíky (rychloměr+otáčkoměr)':(.22,.52,.62,.68),'volant':(.06,.50,.75,1.0),'větrací mřížky střed':(.76,.52,.92,.58),'rádio/klimatizace':(.78,.62,.98,.82),'zpětné zrcátko':(.83,.08,.98,.18),'řadicí páka':(.86,.85,.97,1.0)},
 'mid':{'přístrojový panel (2 kruhy)':(.25,.49,.60,.58),'dotykový displej':(.72,.42,1.0,.58),'volant':(.11,.50,.89,1.0),'klimatizace – tlačítka':(.75,.68,.95,.74),'řadicí páka':(.82,.82,.96,1.0),'větrací mřížka vlevo':(.02,.47,.18,.54)},
 'sport':{'digitální budíky':(.20,.47,.76,.60),'volant (plochý spodek)':(.05,.46,.88,.98),'větrací mřížka vlevo':(.0,.52,.12,.60),'větrací mřížka vpravo':(.88,.52,1.0,.60),'středový displej':(.40,.79,.60,.87),'pádla':(.12,.60,.88,.67)},
 'future':{'zahnutý digitální panel':(.20,.44,.80,.62),'volant (Z logo)':(.06,.46,.90,.98),'větrací mřížky':(.88,.50,1.0,.57),'logo Z střed':(.45,.66,.56,.74)}}
def F(s):
    for p in('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',):
        if os.path.exists(p):return ImageFont.truetype(p,s)
    return ImageFont.load_default()
def edges(im):
    g=np.asarray(im.convert('L')).astype(float);g=np.clip((g/255)**0.45*255*1.6,0,255)
    gx=np.abs(np.diff(g,axis=1,prepend=g[:,:1]));gy=np.abs(np.diff(g,axis=0,prepend=g[:1]));e=(gx+gy)>38
    return Image.fromarray((~e*255).astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(3))
def build(st):
    im=Image.open(os.path.join(ROOT,'public','art','cockpit',st+'.webp')).convert('RGB');W,H=im.size
    wx0,wx1,D=WHEEL[st];mmpx=D/((wx1-wx0)*W)
    S=1000/W;K=int(H*S)
    sheet=Image.new('RGB',(1600,K+170),PAPER);d=ImageDraw.Draw(sheet)
    e=edges(im).resize((1000,K)).convert('RGB');sheet.paste(e,(30,120))
    d.text((30,20),f"Interiér – styl „{st}“ (auta: {CARS[st]})",fill=INK,font=F(30));d.text((30,64),f"podklad: public/art/cockpit/{st}.webp (Figma/AI), obrys z obrazu • měřítko z průměru volantu {D} mm (orientační) • 1 px výšky listu = {mmpx/S:.2f} mm",fill=(90,90,90),font=F(17))
    rows=[]
    for n,(a,b,c,dd) in Z[st].items():
        x0,y0,x1,y1=30+a*1000,120+b*K,30+c*1000,120+dd*K
        d.rectangle([x0,y0,x1,y1],outline=RED,width=3);d.text((x0+4,y0+3),n,fill=RED,font=F(15))
        w=(c-a)*W*mmpx;h=(dd-b)*H*mmpx;rows.append((n,round(w),round(h),round((a+c)/2*W*mmpx-W*mmpx/2),round((1-dd)*H*mmpx)))
    d.text((1070,130),"zóna – šířka × výška (mm)",fill=INK,font=F(20));y=170
    for n,w,h,cx,dy in rows:
        d.text((1070,y),f"{n}: {w} × {h}",fill=INK,font=F(18));d.text((1090,y+24),f"střed {cx:+d} mm od osy, spodek +{dy} mm",fill=(90,90,90),font=F(15));y+=62
    d.text((1070,y+20),"Poznámky: perspektivní pohled řidiče, rozměry platí pro rovinu volantu;\nhloubky/tvary v 3D viz koncept_z_platform.md (uzly Interior*).",fill=(90,90,90),font=F(15))
    os.makedirs(OUT,exist_ok=True);sheet.save(os.path.join(OUT,f'palubka_{st}.png'));return rows
if __name__=='__main__':
    md=["# Interiéry (palubky) – čtyři styly z Figmy/AI\n","> `tools/interior_sheets.py` → `palubka_<styl>.png`. Mapování styl → auto je v `public/index.html` (`ckStyle`/`st={…}`). Rozměry zón = orientační (škála z průměru volantu), přesné 3D uzly Koncept Z viz `design/cars/koncept_z_platform.md`.\n"]
    for st in CARS:
        rows=build(st);md.append(f"## {st} – auta: {CARS[st]}\n![](palubka_{st}.png)\n\n| zóna | š × v mm | střed od osy mm | spodek nad okrajem mm |\n|---|---|---|---|")
        for n,w,h,cx,dy in rows:md.append(f"| {n} | {w} × {h} | {cx:+d} | {dy} |")
        md.append('')
    open(os.path.join(OUT,'README.md'),'w').write('\n'.join(md));print('ok')
