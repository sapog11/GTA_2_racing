import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C
def details(G): C.run_details(G)
def opts(G): C.run_opts(G)
def wheels(G): C.run_wheels(G)
TUNE = C.TUNE
ARCH_GAP = 28

# BRUTUS REX (dzip): boxy armoured SUV
L = 4700; PAINT = (.06, .065, .05, 1); GLOW = (1.0, .45, .05, 1); RIM = (.03, .03, .03, 1); SPOKES = 8
WHEELS = [(1000, 420), (3700, 420)]; WHEEL_Z = 420; WR = 420; TRACK = 860; WW = 300
ZB = {0: 300, 500: 270, 4200: 270, 4700: 330}
ZTOP = {0: 940, 40: 1010, 150: 1080, 500: 1100, 1450: 1130, 1560: 1180, 2050: 1800, 2250: 1840, 4150: 1840, 4350: 1780, 4560: 1580, 4700: 1420}
W = {0: 720, 20: 880, 80: 960, 300: 985, 1000: 1000, 2000: 990, 3700: 1000, 4600: 960, 4700: 900}
BELT = {0: 640, 1000: 1000, 1450: 1150, 2050: 1260, 4700: 1300}
RATIO = {0: .9, 1500: .88, 2050: .82, 2300: .8, 4150: .8, 4600: .85, 4700: .9}
ZN = dict(wsb=1450, wst=2050, gl0=1900, mt0=1500, gl1=4150, door0=1650, door1=4000, rg0=4150, rg1=4560)
HL = dict(box=(560, 880, 720, 900), shape='wide', eyes=[(650, 810, 40), (800, 810, 40)])
GRILLE = dict(box=(-480, 480, 430, 700), bars=4, frame=True)
RLAMP = dict(box=(600, 930, 800, 1250), shape='tall', bar=None)
PZ = 700; EXH = [(-600, 380, 45), (600, 380, 45)]; ZSK = 400; SKIRT = (1100, 3900); MIR = (1560, 1250); WING = (4450, 650, 220); KITWING = False
RACK = (2150, 4100, 550); HOOD = (650, 1250, 260, 90); ZSPL = 380; ZDIF = 380; ARMZ = 450; SPLW = 880; FLW = 90; GLOWY = 700; GLOWF = (480, 4300)
SMOOTH = 1; CROWN = {0: 14, 9999: 14}; SH = {0: 0, 900: 20, 1000: 28, 1700: 10, 3500: 10, 3700: 28, 4700: 0}
