import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C
def details(G): C.run_details(G)
def opts(G): C.run_opts(G)
def wheels(G): C.run_wheels(G)
TUNE = C.TUNE
ARCH_GAP = 28

# Z-ZERO II (koncept2): glass-canopy hypercar
L = 4300; PAINT = (.04, .04, .05, 1); GLOW = (.1, 1.0, .75, 1); RIM = (.02, .02, .02, 1); SPOKES = 7
WHEELS = [(900, 360), (3350, 370)]; WHEEL_Z = 365; WR = 365; TRACK = 900; TRACKR = 920; WW = 310
ZB = {0: 150, 4300: 170}
ZTOP = {0: 460, 60: 540, 300: 650, 700: 760, 900: 800, 1500: 1120, 2000: 1200, 2700: 1190, 3300: 1020, 3800: 900, 4300: 820}
W = {0: 360, 10: 600, 40: 780, 120: 900, 300: 990, 700: 1020, 1000: 1030, 2000: 1000, 3300: 1040, 3800: 1020, 4300: 700}
BELT = {0: 380, 800: 540, 1500: 640, 2300: 700, 3300: 720, 4300: 700}
RATIO = {0: .9, 1000: .82, 1500: .6, 2400: .56, 3300: .62, 4300: .85}
ZN = dict(wsb=1000, wst=1500, gl0=1350, mt0=1100, gl1=3300, door0=1250, door1=3200, rg0=3300, rg1=3750)
HL = dict(box=(350, 930, 400, 520), shape='blade', eyes=[(520, 450, 26), (700, 460, 22)])
GRILLE = dict(box=(-350, 350, 180, 300), bars=0, side=(640, 840, 200, 320))
RLAMP = dict(box=(400, 1000, 520, 720), shape='wide', bar=640)
PZ = 350; EXH = [(-260, 220, 45), (260, 220, 45)]; ZSK = 150; SKIRT = (1300, 3100); MIR = (1250, 680); WING = (4100, 640, 190); KITWING = True
RACK = (1900, 2800, 360); HOOD = (450, 950, 240, 60); ZSPL = 150; ZDIF = 175; ARMZ = 260; SPLW = 820; GLOWY = 650
SH = {0: 0, 700: 28, 900: 48, 1700: 22, 2600: 30, 3350: 58, 4000: 30, 4300: 0}
