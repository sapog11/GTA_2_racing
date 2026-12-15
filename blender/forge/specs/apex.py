import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C
def details(G): C.run_details(G)
def opts(G): C.run_opts(G)
def wheels(G): C.run_wheels(G)
TUNE = C.TUNE
ARCH_GAP = 28

# APEX MIRAGE (supka): low mid-engine supercar
L = 4500; PAINT = (.05, .03, .03, 1); GLOW = (1.0, .15, .1, 1); RIM = (.02, .02, .024, 1); SPOKES = 5
WHEELS = [(1000, 335), (3300, 345)]; WHEEL_Z = 340; WR = 340; TRACK = 850; TRACKR = 880; WW = 290
ZB = {0: 130, 300: 110, 4200: 120, 4500: 160}
ZTOP = {0: 420, 60: 490, 300: 600, 700: 700, 1000: 745, 1300: 785, 1950: 1040, 2300: 1090, 2900: 1090, 3300: 1000, 3700: 900, 4200: 860, 4500: 830}
W = {0: 320, 10: 540, 40: 720, 120: 840, 300: 930, 700: 970, 1000: 985, 2000: 960, 3300: 1010, 3700: 1000, 4200: 940, 4400: 860, 4500: 640}
BELT = {0: 360, 700: 520, 1300: 580, 2000: 640, 3000: 660, 4500: 700}
RATIO = {0: .9, 1300: .8, 1900: .66, 2700: .64, 3300: .7, 4500: .85}
ZN = dict(wsb=1300, wst=1950, gl0=1750, mt0=1450, gl1=3050, door0=1500, door1=3000, rg0=3050, rg1=3500)
HL = dict(box=(330, 880, 330, 440), shape='slit', eyes=[(500, 385, 26)])
GRILLE = dict(box=(-380, 380, 170, 300), bars=0, side=(620, 820, 190, 300))
RLAMP = dict(box=(500, 940, 520, 680), shape='arrow', bar=640)
PZ = 330; EXH = [(-250, 180, 45), (250, 180, 45)]; ZSK = 140; SKIRT = (1400, 3100); MIR = (1480, 640); WING = (4300, 600, 180); KITWING = True
RACK = (2000, 2900, 360); HOOD = (500, 1100, 230, 60); ZSPL = 140; ZDIF = 160; ARMZ = 250; SPLW = 800; GLOWY = 600
SH = {0: 0, 700: 24, 1000: 44, 1800: 20, 2600: 30, 3300: 54, 4000: 30, 4500: 0}
