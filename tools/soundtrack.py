# Builds public/soundtrack.html and tags public/music/*.mp3 with album metadata.
# python3 tools/soundtrack.py [--tag]
import re, json, subprocess, sys, os
ROOT = os.path.join(os.path.dirname(__file__), '..', 'public')
s = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
blk = s[s.index("macht:{name:'MACHT FM'") - 200: s.index("lofi:{name:") + 400]
ST = {}
for k, n, f, fs in re.findall(r"(\w+):\{name:'([^']+)'[^\n]*?file:'([^']+)'(?:,files:\[([^\]]*)\])?", blk):
    ST[k] = (n, [x.split('?')[0] for x in (re.findall(r"'([^']+)'", fs) if fs else [f])])
INFO = {  # order, color, icon, description
 'rock': ('#ff2e3b', '🤘', 'Metal, industrial, nu-metal a rap-metal. Nejtvrdší stanice ve městě.'),
 'macht': ('#ff8a00', '⚡', 'Eurodance a energie na plný plyn.'),
 'phonk': ('#b04dff', '🌀', 'Drift phonk pro noční smyky.'),
 'disco': ('#ff3fa4', '🪩', 'Disco pod mostem Mariánská.'),
 'synth': ('#5c6bff', '🌃', 'Synthwave pro noční jízdu po Ústí.'),
 'techno': ('#00d0ff', '🏭', 'Techno z továrny, co nikdy nespí.'),
 'oldschool': ('#ffcc00', '🎤', 'Oldschool hip-hop s boom-bap beaty.'),
 'tramp': ('#8bc34a', '🤠', 'Trampská country od Labe.'),
 'labe': ('#29b6f6', '🌊', 'Pop a pohoda podél řeky.'),
 'noc': ('#7e57c2', '🌙', 'Chill na Klíši po půlnoci.'),
 'chem174': ('#00e676', '⚗️', 'Drum & bass 174 BPM.'),
 'dnb': ('#1de9b6', '🔊', 'Tvrdší DnB z Chemičky.'),
 'liquid': ('#4dd0e1', '💧', 'Liquid DnB, plynulý jako Labe.'),
 'jungle': ('#9ccc65', '🌴', 'Jungle ze Střekova.'),
 'lofi': ('#a1887f', '☕', 'Lo-fi na večer.'),
 'classic': ('#e0c068', '🎻', 'Klasika pro gentlemany za volantem.'),
 'polka': ('#ffb74d', '🎺', 'Dechovka, jak se patří.'),
 'chase': ('#ff1744', '🚨', 'Hudba z honiček s policií.'),
 'race': ('#ffea00', '🏁', 'Hudba ze závodů.'),
 'rap': ('#ff7043', '🎙️', 'Rap z Předlic.'),
 'trap': ('#7c4dff', '🔉', 'Bass a 808.'),
}
ROCKN = {'rock_metal': 'Metal', 'rock_industrial': 'Industrial', 'rock_alt': 'Alternative', 'rock_rapmetal': 'Rap-metal', 'rock_groove': 'Groove', 'rock': 'Heavy'}
ROM = ['I', 'II', 'III', 'IV', 'V', 'VI']
def cap(n): return ' '.join(w if w in ('FM', 'DnB', 'LO-FI', 'HIP-HOP') else w.capitalize() for w in n.split())
def dur(p): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout or 0)
stations, num = [], 0
for k in INFO:
    if k in ('classic', 'polka', 'chase', 'race'): continue
    n, L = ST[k]; col, ic, d = INFO[k]; tr = []; r = 0
    for f in L:
        b = os.path.basename(f)[:-4]
        if k == 'rock': t = ROCKN.get(b, b)
        elif b == 'techno_rock': t = 'Old Factory at Night'
        elif b.endswith('_rock'): t = cap(n) + ' (Rock verze)'
        else: t = cap(n) + ' ' + ROM[r]; r += 1
        num += 1; tr.append({'f': f, 't': t, 'd': round(dur(os.path.join(ROOT, f))), 'n': num})
    stations.append({'k': k, 'n': n, 'c': col, 'i': ic, 'd': d, 'tr': tr})
if '--tag' in sys.argv:
    for st in stations:
        for t in st['tr']:
            p = os.path.join(ROOT, t['f']); tmp = p + '.tmp.mp3'
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', p, '-map', '0:a', '-c', 'copy', '-map_metadata', '-1', '-id3v2_version', '3',
                '-metadata', f"title={t['t']}", '-metadata', 'artist=Zoryx Studio', '-metadata', 'album_artist=Zoryx Studio',
                '-metadata', 'album=ÚSTÍ RÁDIO – Soundtrack', '-metadata', f"track={t['n']}", '-metadata', 'date=2026',
                '-metadata', f"genre={st['n']}", '-metadata', 'copyright=℗ 2026 ZORYX Team s.r.o.',
                '-metadata', 'publisher=ZORYX Team s.r.o.', '-metadata', 'comment=Soundtrack ze hry ÚSTÍ – Město andělů • gta-2-racing.web.app', tmp], check=True)
            os.replace(tmp, p)
tpl = open(os.path.join(os.path.dirname(__file__), 'soundtrack.tpl.html'), encoding='utf-8').read()
tot = sum(t['d'] for st in stations for t in st['tr'])
out = tpl.replace('/*DATA*/null', json.dumps(stations, ensure_ascii=False)).replace('{{N}}', str(num)).replace('{{S}}', str(len(stations))).replace('{{H}}', f"{tot // 3600} h {tot % 3600 // 60} min")
open(os.path.join(ROOT, 'soundtrack.html'), 'w', encoding='utf-8').write(out)
print(num, 'tracks', len(stations), 'stations', tot // 60, 'min')
