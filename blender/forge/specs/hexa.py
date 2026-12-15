import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C
def details(G): C.run_details(G)
def opts(G): C.run_opts(G)
def wheels(G): C.run_wheels(G)
TUNE = C.TUNE
ARCH_GAP = 28

# HEXA BLITZ (golfik): hex-lamp hot hatch
L = 4150; PAINT = (.035, .037, .042, 1); GLOW = (.6, 1.0, .1, 1); RIM = (.02, .02, .024, 1); SPOKES = 6
WHEELS = [(870, 330), (3340, 330)]; WHEEL_Z = 330; WR = 330; TRACK = 790
ZB = {0: 210, 300: 170, 3800: 180, 4150: 230}
ZTOP = {0: 640, 60: 710, 300: 790, 1100: 860, 1300: 900, 1900: 1380, 2300: 1420, 3400: 1410, 3800: 1330, 4000: 1220, 4150: 1100}
W = {0: 330, 10: 520, 50: 700, 150: 810, 300: 880, 880: 910, 1300: 890, 2000: 880, 3300: 900, 3900: 860, 4150: 600}
BELT = {0: 540, 900: 740, 1500: 780, 2300: 800, 3500: 830, 4150: 850}
RATIO = {0: .92, 1500: .82, 2000: .74, 3200: .74, 3800: .8, 4150: .9}
ZN = dict(wsb=1300, wst=1900, gl0=1650, mt0=1420, gl1=3600, door0=1550, door1=3050, rg0=3600, rg1=3950)
HL = dict(box=(320, 840, 520, 660), shape='hex', eyes=[(480, 590, 30), (650, 590, 26)])
GRILLE = dict(box=(-400, 400, 260, 400), bars=3, frame=True, side=(580, 760, 280, 400))
RLAMP = dict(box=(500, 880, 640, 800), shape='hex', bar=None)
PZ = 440; EXH = [(-320, 250, 38), (320, 250, 38)]; ZSK = 225; SKIRT = (1250, 3100); MIR = (1560, 880); WING = (3950, 520, 160); KITWING = True
RACK = (1950, 3300, 380); HOOD = (520, 1000, 210, 60); ZSPL = 215; ZDIF = 235; ARMZ = 340
SH = {0: 0, 600: 16, 870: 30, 1700: 10, 2800: 12, 3340: 32, 3900: 10, 4150: 0}
