import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C
def details(G): C.run_details(G)
def opts(G): C.run_opts(G)
def wheels(G): C.run_wheels(G)
TUNE = C.TUNE
ARCH_GAP = 28

# NORDIC PHANTOM (bavorak): long fastback coupe
L = 4900; PAINT = (.03, .035, .05, 1); GLOW = (.5, .6, 1.0, 1); RIM = (.025, .025, .03, 1); SPOKES = 12
WHEELS = [(1050, 350), (3800, 360)]; WHEEL_Z = 355; WR = 355; TRACK = 840; WW = 265
ZB = {0: 200, 300: 160, 4500: 170, 4900: 210}
ZTOP = {0: 600, 80: 690, 300: 780, 1700: 880, 1950: 910, 2650: 1320, 3100: 1380, 3700: 1320, 4300: 1100, 4700: 980, 4900: 920}
W = {0: 330, 10: 540, 40: 700, 120: 810, 300: 890, 700: 930, 1050: 945, 2000: 920, 3800: 950, 4400: 880, 4700: 780, 4900: 560}
BELT = {0: 520, 700: 700, 1800: 750, 2600: 780, 3500: 800, 4900: 830}
RATIO = {0: .92, 1900: .8, 2500: .72, 3300: .7, 4100: .76, 4900: .88}
ZN = dict(wsb=1800, wst=2650, gl0=2350, mt0=2050, gl1=4000, door0=2100, door1=3600, rg0=4000, rg1=4550)
HL = dict(box=(320, 860, 500, 630), shape='slit', eyes=[(450, 555, 28)])
GRILLE = dict(box=(-300, 300, 260, 420), bars=5, frame=True, side=(560, 760, 270, 390))
RLAMP = dict(box=(540, 930, 470, 640), shape='wide', bar=None)
PZ = 420; EXH = [(-380, 230, 38), (380, 230, 38), (-290, 230, 38), (290, 230, 38)]; ZSK = 220; SKIRT = (1500, 3700); MIR = (2080, 880); WING = (4750, 560, 170); KITWING = False
RACK = (2800, 4000, 380); HOOD = (800, 1650, 230, 70); ZSPL = 215; ZDIF = 235; ARMZ = 340; GLOWF = (480, 4450)
SH = {0: 0, 700: 16, 1050: 32, 2200: 10, 3200: 16, 3800: 36, 4500: 10, 4900: 0}
