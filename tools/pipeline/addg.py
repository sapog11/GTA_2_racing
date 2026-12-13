#!/usr/bin/env python3
"""addg.py <id> <manual.md> [issues.md]: insert G-MANUAL section into design/cars/<id>.md and append issues to OPEN_ISSUES.md"""
import sys,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','design','cars')
id=sys.argv[1];sec=open(sys.argv[2]).read();p=os.path.join(R,id+'.md');t=open(p).read()
if '<!-- G-MANUAL -->' in t:
    a=t.index('<!-- G-MANUAL -->');b=t.index('<!-- G-AUTO -->');t=t[:a]+t[b:]
t=t.replace('<!-- G-AUTO -->','<!-- G-MANUAL -->\n'+sec.rstrip()+'\n\n<!-- G-AUTO -->',1);open(p,'w').write(t)
if len(sys.argv)>3:
    o=os.path.join(R,'OPEN_ISSUES.md');x=open(o).read().rstrip()+f"\n\n## {id}\n"+open(sys.argv[3]).read().strip()+"\n";open(o,'w').write(x)
