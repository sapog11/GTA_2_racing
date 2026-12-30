"""Lamp atlas 1024x1024: 2x4 cells of 512x256 (alpha = lamp outline). python lamptex.py out.png out_e.png"""
import sys,math,random
from PIL import Image,ImageDraw,ImageFilter,ImageChops
S=2; W,H=512*S,256*S
def rad(sz,c0,c1,p=1.0,off=(-.2,-.25)):
    im=Image.new('RGB',(64,64)); px=im.load()
    for y in range(64):
        for x in range(64):
            d=min(1,math.hypot((x-32)/32-off[0],(y-32)/32-off[1])/1.25)**p; px[x,y]=tuple(int(a+(b-a)*d) for a,b in zip(c0,c1))
    return im.resize((sz,sz),Image.BICUBIC)
class L:
    def __init__(s,base): s.im=Image.new('RGB',(W,H),base); s.e=Image.new('RGB',(W,H),(0,0,0)); s.d=ImageDraw.Draw(s.im); s.ed=ImageDraw.Draw(s.e)
    def disc(s,cx,cy,r,c0,c1,rim=None,em=None,p=1):
        cx,cy,r=[int(v*S) for v in(cx,cy,r)]
        if rim: s.d.ellipse((cx-r*1.13,cy-r*1.13,cx+r*1.13,cy+r*1.13),fill=rim); s.d.ellipse((cx-r*1.04,cy-r*1.04,cx+r*1.04,cy+r*1.04),fill=(18,18,20))
        m=Image.new('L',(2*r,2*r),0); ImageDraw.Draw(m).ellipse((0,0,2*r-1,2*r-1),fill=255); s.im.paste(rad(2*r,c0,c1,p),(cx-r,cy-r),m)
        if em: s.ed.ellipse((cx-r,cy-r,cx+r,cy+r),fill=em)
    def rrect(s,x0,y0,x1,y1,r,c,em=None,grad=None):
        b=[v*S for v in(x0,y0,x1,y1)]; s.d.rounded_rectangle(b,r*S,fill=c)
        if em: s.ed.rounded_rectangle(b,r*S,fill=em)
    def ribs(s,x0,y0,x1,y1,n,a=26,vert=True):
        o=Image.new('L',(W,H),0); d=ImageDraw.Draw(o)
        for i in range(n):
            t=(i+.5)/n
            if vert: x=(x0+(x1-x0)*t)*S; d.line((x,y0*S,x,y1*S),fill=a,width=2*S)
            else: y=(y0+(y1-y0)*t)*S; d.line((x0*S,y,x1*S,y),fill=a,width=2*S)
        s.im=Image.composite(Image.new('RGB',(W,H),(255,255,255)),s.im,o); s.d=ImageDraw.Draw(s.im)
    def done(s,pts):
        m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m); d.polygon([(x*S,y*S) for x,y in pts],fill=255); m=m.filter(ImageFilter.GaussianBlur(7*S)).point(lambda v:255 if v>127 else 0)
        # dark seal around the edge + top sheen
        inn=m.filter(ImageFilter.GaussianBlur(5*S)).point(lambda v:max(0,min(255,int((v-150)*4)))); s.im=Image.composite(s.im,Image.new('RGB',(W,H),(14,14,16)),inn)
        sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).ellipse((-W*.2,-H*.75,W*1.1,H*.42),fill=34); sh=ImageChops.multiply(sh.filter(ImageFilter.GaussianBlur(10*S)),inn); s.im=Image.composite(Image.new('RGB',(W,H),(255,255,255)),s.im,sh)
        a=s.im.convert('RGBA'); a.putalpha(m); return a.resize((512,256),Image.LANCZOS),ImageChops.multiply(s.e,Image.merge('RGB',(inn,)*3)).resize((512,256),Image.LANCZOS)
RED=(255,60,45); RD=(120,4,6); C=[]
box=lambda i=14:[(i,i),(512-i,i),(512-i,256-i),(i,256-i)]
# 0 supka rear: dark oval with four round lamps (outer edge right)
l=L((26,24,27)); l.ribs(20,20,490,236,40,8)
l.disc(98,130,66,(255,120,95),RD,(150,150,155),(255,40,25)); l.disc(250,128,66,(255,120,95),RD,(150,150,155),(255,40,25)); l.disc(98,130,22,(255,190,170),(190,20,16)); l.disc(250,128,22,(255,190,170),(190,20,16)); l.disc(380,122,48,(255,205,120),(190,84,8),(140,140,145),(90,40,0)); l.disc(464,116,26,(250,250,250),(130,134,140),(120,120,125))
C.append(l.done([(18,120),(40,44),(110,18),(330,26),(440,46),(496,84),(500,140),(470,190),(360,224),(120,238),(44,214)]))
# 1 golfik rear: smoked red, two rings, reverse light
l=L((96,8,10)); l.rrect(20,16,500,120,20,(168,14,16),(120,10,6)); l.rrect(20,126,250,240,16,(120,8,10),(60,4,3)); l.ribs(20,16,500,240,46,14); l.disc(390,120,74,(255,110,90),(130,6,8),(70,10,12),(255,40,25)); l.disc(390,120,26,(255,180,160),(200,24,20)); l.disc(150,72,40,(255,190,110),(176,70,8),(80,14,12),(70,30,0)); l.rrect(40,150,226,216,14,(206,208,212)); l.ribs(40,150,226,216,18,60)
C.append(l.done([(12,60),(60,12),(500,12),(500,244),(150,244),(16,236)]))
# 2 civka rear: red band, amber, white
l=L((150,10,14)); l.rrect(14,14,498,242,12,(176,12,16),(120,8,6)); l.rrect(200,30,300,226,8,(205,208,212)); l.rrect(306,30,398,226,8,(226,112,18),(60,26,0)); l.ribs(14,14,498,242,52,16); l.ribs(14,14,498,242,6,20,False); l.d.line((196*S,14*S,196*S,242*S),fill=(40,6,8),width=5*S); l.d.line((302*S,14*S,302*S,242*S),fill=(40,6,8),width=5*S); l.d.line((402*S,14*S,402*S,242*S),fill=(40,6,8),width=5*S)
C.append(l.done([(12,14),(470,14),(502,60),(502,200),(470,242),(12,242)]))
# 3 bavorak rear: red, amber top outer, white strip
l=L((150,10,14)); l.rrect(14,14,498,242,12,(172,12,16),(120,8,6)); l.rrect(280,24,498,104,8,(230,120,24),(60,26,0)); l.rrect(20,110,210,160,6,(214,216,220)); l.ribs(14,14,498,242,44,18); l.d.line((14*S,108*S,498*S,108*S),fill=(50,6,8),width=5*S); l.d.line((276*S,14*S,276*S,242*S),fill=(50,6,8),width=4*S)
C.append(l.done([(10,22),(480,14),(502,60),(498,190),(440,238),(12,240)]))
def head(pts,parts,base=(58,62,68)):
    l=L(base)
    for y in range(0,256): 
        k=y/255; c=tuple(int(150-70*k+j) for j in(0,6,14)); l.d.line((0,y*S,W,y*S),fill=c,width=S)
    for p in parts: p(l)
    return l.done(pts)
def refl(cx,cy,r): return lambda l:(l.disc(cx,cy,r,(250,252,255),(74,80,90),(205,208,214),(255,244,214),.9),l.disc(cx,cy,r*.36,(255,255,255),(120,130,142)),)
amb=lambda x0,y0,x1,y1:(lambda l:l.rrect(x0,y0,x1,y1,16,(232,126,28),(50,22,0)))
rib=lambda *a:(lambda l:l.ribs(*a))
# 4 golfik front, 5 felda front, 6 imprezka front   (outer edge right)
C.append(head([(26,150),(34,70),(90,24),(300,14),(430,30),(494,96),(498,170),(450,232),(200,240),(70,220)],[refl(140,132,82),refl(330,126,92),amb(452,60,505,210)]))
C.append(head(box(10),[refl(150,128,96),refl(320,128,70),amb(410,8,506,250),rib(10,10,404,246,34,22)]))
C.append(head([(20,190),(50,90),(150,26),(330,14),(470,40),(500,110),(486,190),(380,232),(150,244),(50,232)],[refl(150,150,78),refl(300,120,70),amb(392,30,505,230)]))
# 7 civka front: one long reflector lamp + amber corner
C.append(head([(14,196),(30,110),(110,40),(250,14),(470,30),(500,90),(500,200),(440,236),(120,240)],[refl(150,140,74),refl(300,128,80),rib(20,10,400,246,30,16),amb(402,14,506,246)]))
A=Image.new('RGBA',(1024,1024),(60,10,12,0)); E=Image.new('RGB',(1024,1024))
for i,(a,e) in enumerate(C): p=(i%2*512,i//2*256); A.paste(a,p); E.paste(e,p)
A.save(sys.argv[1]); E.save(sys.argv[2])
