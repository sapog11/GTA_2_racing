#!/usr/bin/env python3
"""Významné stavby -> public/map/landmarks.js (obrysy © OpenStreetMap contributors, ODbL). Tvar dělá public/landmarks.js."""
import json,os
import blocks
HERE=os.path.dirname(os.path.abspath(__file__))
VET={'name':'Větruše','d':'vetruse','walk':12,'sikma':1,'region':[[26050,100585],[26560,100585],[26560,101120],[26050,101120]],
 'roads':[[1.0,[[26029,100716],[26037,100848],[26036,100996],[25981,101032]]],[2.03,[[25981,101032],[26064,101073]]]],
 'houses':[
  {'p':[(26282,100979),(26221,100986),(26213,100909),(26247,100905),(26243,100874),(26235,100875),(26232,100849),(26241,100848),(26235,100801),(26257,100798),(26251,100744),(26264,100743),(26299,100739),(26300,100765),(26337,100761),(26341,100799),(26351,100798),(26362,100900),(26352,100901),(26355,100939),(26339,100940),(26341,100965),(26323,100967),(26325,100986),(26307,100987),(26307,100991),(26284,100993)],'b':'hotel','lv':3,'s':'Fibichova','o':'25','c':392,'n':'Větruše'},
  {'p':[(26221,100986),(26198,100989),(26201,101017),(26093,101029),(26078,100895),(26102,100892),(26087,100760),(26215,100746),(26214,100738),(26248,100734),(26249,100745),(26251,100744),(26257,100798),(26235,100801),(26166,100808),(26178,100912),(26213,100909)],'b':'hotel','lv':3,'s':'Fibichova','o':'23','c':3547,'n':'Hotel Větruše'},
  {'p':[(26279,100651),(26274,100688),(26123,100667),(26128,100630),(26160,100634),(26162,100622),(26242,100633),(26240,100646)],'b':'transportation','lv':2,'n':'Lanovka Větruše'}]}
H={'Větruše':(102,'vet'),'Hotel Větruše':(102,'vethotel'),'Lanovka Větruše':(46,'lanovka')}
b=blocks.build(VET)
for h in b['h']:
    a=h['H'];h['H'],h['lm']=H[h['n']]
    for e in h['e']:
        if e[4]=='p':e[5]=102
blocks.pack([b])
s='/* vygenerováno: tools/landmarks.py; data © OpenStreetMap contributors (ODbL) */\n(window.BLOCKS=window.BLOCKS||[]).push('+json.dumps(b,ensure_ascii=False,separators=(',',':'))+');\n'
open(HERE+'/../public/map/landmarks.js','w').write(s);print(len(s),'B',[(h['n'],h['x'],h['y'],h['w'],h['h'],h['H'],len(h.get('r',[]))) for h in b['h']])
