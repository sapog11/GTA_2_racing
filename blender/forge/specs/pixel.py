import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C
def details(G): C.run_details(G)
def opts(G): C.run_opts(G)
def wheels(G): C.run_wheels(G)
TUNE = C.TUNE
ARCH_GAP = 28

# PIXEL FURY (felda): cube retro-futuristic city car
L = 3500; PAINT = (.1, .05, .16, 1); GLOW = (1.0, .2, .8, 1); RIM = (.03, .03, .035, 1); SPOKES = 6
WHEELS = [(700, 310), (2780, 310)]; WHEEL_Z = 310; WR = 310; TRACK = 740; WW = 230
ZB = {0: 200, 3500: 230}
ZTOP = {0: 640, 50: 760, 200: 850, 900: 880, 1000: 920, 1450: 1500, 1650: 1540, 2900: 1540, 3200: 1470, 3400: 1300, 3500: 1150}
W = {0: 560, 15: 720, 60: 810, 200: 840, 3300: 830, 3450: 780, 3500: 600}
BELT = {0: 520, 900: 760, 1450: 900, 3500: 930}
RATIO = {0: .92, 1000: .9, 1600: .86, 3000: .86, 3500: .9}
ZN = dict(wsb=1000, wst=1600, gl0=1450, mt0=1100, gl1=3000, door0=1250, door1=2900, rg0=3000, rg1=3350)
HL = dict(box=(260, 780, 470, 650), shape='wide', eyes=[(390, 560, 38), (520, 560, 38), (650, 560, 38)])
GRILLE = dict(box=(-420, 420, 220, 380), bars=3, frame=True)
RLAMP = dict(box=(420, 800, 600, 880), shape='wide', bar=None)
PZ = 420; EXH = [(0, 260, 40)]; ZSK = 230; SKIRT = (1000, 2700); MIR = (1150, 900); WING = (3300, 480, 150); KITWING = False
RACK = (1700, 2900, 330); HOOD = (450, 900, 200, 50); ZSPL = 230; ZDIF = 250; ARMZ = 330; SPLW = 700; GLOWY = 520; GLOWF = (380, 3150)
SMOOTH = 1; CROWN = {0: 16, 9999: 16}; SH = {0: 0, 700: 22, 1800: 8, 2780: 22, 3500: 0}
