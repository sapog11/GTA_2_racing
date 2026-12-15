import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C
def details(G): C.run_details(G)
def opts(G): C.run_opts(G)
def wheels(G): C.run_wheels(G)
TUNE = C.TUNE
ARCH_GAP = 28

# RALLY WRAITH (imprezka): rally 4-door with huge scoop
L = 4450; PAINT = (.04, .045, .07, 1); GLOW = (1.0, .85, .1, 1); RIM = (.8, .6, .1, 1); SPOKES = 6
WHEELS = [(950, 350), (3450, 350)]; WHEEL_Z = 350; WR = 350; TRACK = 830; WW = 270
ZB = {0: 230, 300: 200, 4100: 200, 4450: 250}
ZTOP = {0: 660, 70: 740, 300: 830, 1200: 910, 1450: 960, 2150: 1400, 2500: 1430, 3400: 1420, 3750: 1300, 4100: 1120, 4300: 1070, 4450: 1050}
W = {0: 360, 10: 560, 50: 740, 150: 860, 320: 930, 950: 965, 1300: 925, 2000: 910, 3450: 960, 3800: 915, 4300: 850, 4450: 620}
BELT = {0: 560, 900: 740, 1500: 790, 2300: 810, 3500: 820, 4450: 850}
RATIO = {0: .92, 1500: .85, 2200: .74, 3300: .74, 3800: .8, 4450: .9}
ZN = dict(wsb=1450, wst=2150, gl0=1900, mt0=1650, gl1=3800, door0=1700, door1=3750, rg0=3800, rg1=4150)
HL = dict(box=(300, 860, 520, 680), shape='blade', eyes=[(440, 600, 32), (620, 610, 26)])
GRILLE = dict(box=(-400, 400, 250, 430), bars=3, frame=True, side=(600, 820, 280, 420))
RLAMP = dict(box=(520, 900, 660, 820), shape='wide', bar=None)
PZ = 450; EXH = [(-330, 270, 42), (330, 270, 42)]; ZSK = 235; SKIRT = (1350, 3700); MIR = (1700, 900); WING = (4200, 560, 230); KITWING = True
RACK = (2250, 3300, 380); HOOD = (600, 1350, 260, 110); ZSPL = 225; ZDIF = 245; ARMZ = 360; FLW = 90
SH = {0: 0, 600: 22, 950: 44, 1700: 14, 3000: 16, 3450: 46, 4100: 14, 4450: 0}
CROWN = {0: 24, 9999: 24}
