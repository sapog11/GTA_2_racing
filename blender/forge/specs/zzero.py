import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C
def details(G): C.run_details(G)
def opts(G): C.run_opts(G)
def wheels(G): C.run_wheels(G)
TUNE = C.TUNE
ARCH_GAP = 28

# Z-ZERO (koncept): manta-ray concept, lime glow
L = 4400; PAINT = (.03, .03, .035, 1); GLOW = (.7, 1.0, .1, 1); RIM = (.02, .02, .02, 1); SPOKES = 12
WHEELS = [(980, 350), (3300, 360)]; WHEEL_Z = 355; WR = 355; TRACK = 880; TRACKR = 910; WW = 300
ZB = {0: 140, 4400: 170}
ZTOP = {0: 380, 60: 460, 300: 580, 700: 700, 1000: 745, 1250: 790, 1900: 1050, 2250: 1110, 2800: 1100, 3250: 1000, 3700: 900, 4100: 850, 4400: 800}
W = {0: 340, 10: 560, 40: 740, 120: 860, 300: 950, 700: 990, 1000: 1000, 2000: 975, 3200: 1040, 3700: 1030, 4200: 960, 4400: 700}
BELT = {0: 340, 700: 500, 1300: 570, 2000: 640, 3000: 660, 4400: 690}
RATIO = {0: .9, 1300: .78, 1900: .6, 2600: .58, 3300: .65, 4400: .85}
ZN = dict(wsb=1250, wst=1900, gl0=1700, mt0=1400, gl1=3150, door0=1450, door1=3100, rg0=3150, rg1=3700)
HL = dict(box=(330, 900, 320, 420), shape='slit', eyes=[(520, 360, 24)])
GRILLE = dict(box=(-300, 300, 160, 270), bars=0)
RLAMP = dict(box=(450, 1000, 520, 700), shape='arrow', bar=700)
PZ = 340; EXH = [(0, 200, 50)]; ZSK = 140; SKIRT = (1400, 3100); MIR = (1450, 630); WING = (4200, 620, 180); KITWING = True
RACK = (2000, 2900, 360); HOOD = (500, 1000, 230, 60); ZSPL = 140; ZDIF = 170; ARMZ = 250; SPLW = 800; GLOWY = 620
SH = {0: 0, 700: 26, 1000: 46, 1800: 20, 2600: 30, 3300: 56, 4000: 30, 4400: 0}
