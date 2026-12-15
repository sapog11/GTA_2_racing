import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C
def details(G): C.run_details(G)
def opts(G): C.run_opts(G)
def wheels(G): C.run_wheels(G)
TUNE = C.TUNE
ARCH_GAP = 28

# ZEPHYR DRIFT (krosik): long-hood crossover coupe
L = 4600; PAINT = (.04, .06, .07, 1); GLOW = (.1, .9, 1.0, 1); RIM = (.02, .02, .025, 1); SPOKES = 5
WHEELS = [(1000, 370), (3550, 370)]; WHEEL_Z = 370; WR = 370; TRACK = 830; WW = 270
ZB = {0: 210, 300: 180, 4200: 190, 4600: 240}
ZTOP = {0: 660, 60: 730, 300: 820, 1600: 930, 1800: 960, 2550: 1430, 2800: 1470, 3500: 1430, 4100: 1230, 4400: 1090, 4600: 1020}
W = {0: 320, 10: 520, 40: 680, 120: 800, 300: 880, 700: 920, 1000: 935, 2000: 910, 3500: 940, 4100: 880, 4400: 780, 4600: 560}
BELT = {0: 540, 700: 700, 1700: 760, 2500: 790, 3500: 820, 4600: 850}
RATIO = {0: .92, 1800: .8, 2300: .72, 3200: .72, 3800: .76, 4600: .88}
ZN = dict(wsb=1700, wst=2550, gl0=2250, mt0=1950, gl1=3900, door0=2000, door1=3700, rg0=3900, rg1=4350)
HL = dict(box=(330, 860, 520, 660), shape='blade', eyes=[(480, 585, 28)])
GRILLE = dict(box=(-380, 380, 250, 400), bars=0, side=(600, 780, 280, 400))
RLAMP = dict(box=(500, 900, 640, 800), shape='arrow', bar=780)
PZ = 460; EXH = [(-300, 250, 40), (300, 250, 40)]; ZSK = 240; SKIRT = (1400, 3500); MIR = (2000, 900); WING = (4300, 540, 170); KITWING = False
RACK = (2600, 3700, 400); HOOD = (700, 1500, 240, 70); ZSPL = 220; ZDIF = 250; ARMZ = 380; GLOWF = (480, 4250)
SH = {0: 0, 600: 18, 1000: 34, 2000: 12, 3000: 18, 3550: 38, 4200: 12, 4600: 0}
