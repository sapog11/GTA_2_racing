"""Storyboards for the radio clips -> public/clips/tl.json. Run from the repo root."""
import json
R=lambda n:'story/r_'+n;T=lambda n:'story/techno%d'%n;P=lambda n:'story/phonk%d'%n
# [start, frame, caption, level 0 calm / 1 verse / 2 chorus action]
M='Machines are breathing in the dark';S='Steel and fire, every spark'
B='Machines are breathing, breathing in the dark'
# a_* = list 2x2 se 4 fazemi pohybu, listuje se do rytmu (beat = [posun, delka doby])
N=lambda n:'story/a_'+n
# techno: 130 BPM, strih presne na doby. 'takt.doba obrazek uroven'; texty maji vlastni casy (CAP); KICK = useky s basovym bubnem (jinak se listuje pomaleji a obraz neposkakuje)
BEAT=[0.055,60/130];KICK=[[0,12.9],[14.8,57.2],[73.85,116.3],[118.15,123.7]]
# jedna poza = jeden uder bubnu (130 za minutu); rychleji jen skok a reproduktor. V SEQ jsou osminy, proto se kazda poza zdvojuje
D2=lambda s:[int(c) for c in s for _ in(0,1)]
SEQ={'jump':[3,0,2,1],'spk':[2,3],'lever':[0,1,2,3],'robot':D2('1230'),'girls':D2('0121'),'army':D2('0131'),'stompb':D2('0131'),'shufb':D2('0131'),'sologirlb':D2('0131'),'united':D2('0131')}
for _n in 'crew crewb line break jera crane stomp rain levels girlsb arms face shuf bboys bboysb duel sologirl soloboy unitedb mirror press valve lathe conv'.split():SEQ[_n]=D2('0123')
TE="""0 5 0;2 11 0;4 9 1;6 24 0;7 lever 2
8 spk 2;9 22 1;10 mirror 1;12 line 1;14 lathe 1;16 valve 1;18 2 1;19 16 1;19.2 26 1
20 jump 2;21 spk 2;22 crew 2;23 crewb 2;24 press 2;25 jera 2;26 stomp 2;27 stompb 2;28 girls 2;29 girlsb 2;30 21 2
31 25 0;32 crane 0;35 28 0;37 4 0;39 lever 2
40 army 2;41 23 2;42 mirror 1;44 conv 1;46 arms 1;48 24 1;49 lathe 1;50 valve 1;51 spk 1
52 face 2;53 29 2;54 shuf 2;55 press 2;56 bboys 2;57 bboysb 2;58 duel 2;59 21 2;59.2 spk 2
60 sologirl 2;61 sologirlb 2;62 soloboy 2;63 lever 2;64 united 2;65 unitedb 2;66 32 0"""
te=[]
for q in TE.replace('\n',';').split(';'):
    k,f,l=q.split();a,_,c=k.partition('.');te.append([round(BEAT[0]+(int(a)*4+int(c or 0))*BEAT[1],3) if k!='0' else 0,T(int(f)) if f.isdigit() else N(f),'',int(l)])
mv,fe,rh,en,fa='MOVE YOUR BODY!','FEEL THE FACTORY!','WE ARE THE RHYTHM','WE ARE THE ENERGY!','FACTORY!'
CAP=[[14.8,18.1,M,1],[18.14,21.7,S,1],[29.24,32.95,B,1],[33,36.5,S,1],[36.56,38.9,mv,2],[39,42.3,fe,2],[43.2,46.3,rh,2],[46.44,48.6,en,2],[49.4,50.6,fa,2],[50.66,53.6,mv,2],[53.74,55.2,fe,2],[55.26,57.4,rh,2],[57.52,59.6,en,2],
[72.76,77.6,M,1],[77.72,81.2,S,1],[88.36,92.4,B,1],[92.56,95.6,S,1],[95.68,97.9,mv,2],[98.04,100.9,fe,2],[102.46,105.5,rh,2],[105.62,107.2,en,2],[107.26,108.6,fa,2],[109.74,112.8,mv,2],[112.88,114.3,fe,2],[114.34,116.6,rh,2],[116.7,118,en,2],[118.1,120.3,rh,2],[120.4,121.7,en,2],[123.4,125.2,fa,2]]
# rock (Alternative): presne 105 BPM, takt 0 zacina v -0.157 s; sekce po 5/10 taktech: 5 sloka, 15 refren, 25 sloka, 35 refren (po tichu), 45 konec
RBEAT=[-0.1575,60/105];RKICK=[[4.38,78.35],[79.8,102.6]]
RQ="""0 amp 0;2 v8 1;3 gtr 1;4 drum 1
5 run 1;6 lights 1;7 heart 1;8 shade 1;9.2 bass 1;10 gtr 1;11 car 1;12 gauge 1;13.2 heart 1;14 v8 1;14.2 pedal 2
15.1 mic 2;16 band 2;17 crowd 2;18 gate 2;19 car 2;20 drum 2;21 mic 2;22 gate 2;23 bass 2;24 band 2;24.2 v8 2
25 run 1;26 lights 1;27 walls 1;28 gauge 1;29 gtr 1;30 chain 1;32 mon 1;33 car 1;34 shade 1;34.2 pedal 2
35.1 mic 2;36 drum 2;37 band 2;38 gate 2;39 gtr 2;40 v8 2;41 mic 2;42 crowd 2;43 gate 2;44 bass 2;44.2 drum 2
45 heart 0;46 dawn 0"""
rock=[]
for q in RQ.replace('\n',';').split(';'):
    k,f,l=q.split();a,_,c=k.partition('.');rock.append([round(RBEAT[0]+(int(a)*4+int(c or 0))*RBEAT[1],3) if k!='0' else 0,R('dawn') if f=='dawn' else N('r_'+f),'',int(l)])
# pedal: noha nahore, dolu, vybuch presne na refren; dav skace jen jednou (takt 42)
SEQ.update({'r_amp':[0,0,1,1,2,2,3,3],'r_pedal':[3,3,0,2,0,0,1,2],'r_v8':[0,1,2,1,0,1,2,3],'r_heart':[0,1,2,2,0,1,2,3],'r_run':D2('0121'),'r_gtr':D2('0102'),'r_crowd':D2('01230232'),'r_chain':D2('01210123')})
for _n in 'drum mic band lights gauge shade car mon bass gate walls'.split():SEQ['r_'+_n]=D2('0123')
_f,_d,_w="I WON'T FALL!","I WON'T FADE!","I'LL FIND MY WAY TO THIS PLACE!"
RCAP=[[10.86,13.2,'I keep running through the broken streets',1],[13.28,16.1,'Light goes out when the sirens meet',1],[16.18,18.4,'Counting every heartbeat under heavy heat',1],[18.48,22.3,"Shadows in the corner and they don't retreat",1],
[22.4,24.7,'The sky is turning charcoal and the rain is turning cold',1],[24.78,27.15,'Another story finished and another one untold',1],[27.22,29.35,'Pressure in the pipes, yeah, the pressure...',1],[29.42,31.48,'Pressure in the pipes, yeah, the pressure in the chest',1],[31.52,34.1,"No time for the mercy and there's no time for the rest",1],
[35.24,37.4,_f,2],[37.7,41.1,_d,2],[41.2,44.2,_w,2],[48.44,49.62,_f,2],[49.66,52.6,_w,2],[52.64,55.4,"WE'LL FIND OUR WAY TO THIS PLACE!",2],
[56.74,59.4,'I keep running through the broken streets',1],[59.48,61.78,'Light goes out when the sirens meet',1],[61.82,64.14,'Searching for the exit while the walls start to bleed',1],[64.18,68.16,"Everything I'm missing is the only thing I need",1],
[68.2,70.46,'Gravity is heavy on a spirit made of lead',1],[70.5,72.82,'Walking through the graveyard of the secrets in my head',1],[72.86,75.4,'Systematic failure in a systematic mind',1],[75.68,78.6,'Leaving every single bit of innocence behind',1],
[80.32,83.2,_f,2],[83.38,86.7,_d,2],[86.88,89.8,_w,2],[93.94,95.6,_f,2],[95.64,98.3,_w,2],[98.36,101.2,_w,2],[102.6,105.1,"I won't fall...",0],[105.22,106.8,"I won't fade...",0],[106.94,109.4,"I'm gone.",0]]
G='Grinding in the gears while the pavement starts to peel';W='WATCH US TILL THE BREAK OF DAWN!'
ph=[[0,P(1),'',0],[4,'ld_garage','',0],[7.6,'panel_start2','',1],[10.9,P(3),'Sliding through the night, smoke behind the wheels',2],[14.8,'ld_drift','',2],[18.4,P(1),G,1],[22.0,'racestart',G,1],
[25.7,'bridge','Midnight on the bridge, you know how it feels',1],[29.3,P(4),'Static in the brain and the engine is the healer',1],[33.7,P(2),'NIGHT SHIFT, SHADOW IN THE FOG',2],[37.7,'ld_drift','DRIFTING!',2],[40.4,P(3),'SLIDE TILL THE SUN IS GONE',2],[44.0,'panel_cutoff',W,2],[46.2,'panel_chase2',W,2],[48.6,'racestart','',2],
[51.4,P(3),W,2],[54.6,'ld_drift','SIDE TO SIDE, WE DRIFT UNTIL THE DAWN',2],[58.8,'panel_cutoff','SIDE TO SIDE!',2],[63.1,P(5),"Tail lights in the fog and then we're gone",0],
[66.3,'m_dcnoc','Drifting through the shadows in a midnight haze',1],[70.1,'street','Running through the static while the world is fast asleep',0],[73.7,'bridge','Promises of midnight are the only ones I keep',0],
[77.8,P(2),'NIGHT SHIFT, SHADOW IN THE FOG',2],[81.1,'ld_drift','DRIFTING!',2],[84.7,P(3),'SLIDE UNTIL THE SUN IS GONE',2],[88.4,'panel_cutoff',W,2],[90.5,'panel_chase2',W,2],[93.4,'m_vanov','',2],[96.0,P(3),W,2],[99.4,'racestart','',1],[103.0,'ld_drift','',1],[106.4,'m_dcnoc','',1],[109.5,P(5),'Tail lights...',0],[112.3,P(5),"...then we're gone",0]]
# stations without lyric clip: calm / verse / loud frames
F=lambda *a:list(a)
st={
'rock':[F(R('sky'),R('black'),R('grave'),N('r_lights'),N('r_shade'),N('r_chain')),F(N('r_run'),N('r_gauge'),N('r_car'),N('r_heart'),N('r_gtr'),N('r_bass'),N('r_walls'),N('r_mon'),'st_rock',R('run'),R('nomercy')),F(N('r_mic'),N('r_band'),N('r_drum'),N('r_v8'),N('r_gate'),N('r_gtr'),N('r_crowd'),N('r_bass'),N('r_car'),N('r_pedal'),R('gate'),R('jump'),R('roof'))],
'macht':[F('st_macht','m_vanov'),F('panel_start2','ld_garage','m_dcnoc'),F('st_macht','ld_drift','panel_cutoff','racestart','m_zamek')],
'phonk':[F(P(1),P(5),'ld_garage'),F(P(4),'st_phonk','bridge'),F(P(3),'ld_drift','panel_cutoff','panel_chase2','racestart')],
'disco':[F('st_disco','m_dcnoc'),F('st_disco','panel_start2','street'),F('st_disco','m_zamek','end_zavod')],
'techno':[F(T(17),T(4),T(11),T(24),T(30),T(22)),F(T(9),T(2),T(1),T(14),N('line'),T(19),T(20),T(28)),F(N('jump'),T(10),T(26),N('crew'),T(12),T(27),N('robot'),T(29),N('spk'),T(15),N('break'),T(18),N('jera'),N('stomp'),N('rain'),N('levels'),N('girls'),N('girlsb'),N('mirror'),N('lever'),N('press'),N('valve'),N('lathe'),N('conv'),N('crewb'),N('stompb'),N('bboysb'),N('unitedb'),N('arms'),N('army'),N('face'),N('shuf'),N('shufb'),N('bboys'),N('duel'),N('sologirl'),N('sologirlb'),N('soloboy'),N('united'),T(21),N('crane'),T(25))],
'chem174':[F('st_chem174',T(4)),F('ld_garage','panel_chase2','keyart'),F('st_chem174','shootout','panel_cutoff','ld_drift')],
'dnb':[F('bridge','street'),F('st_dnb','m_decin','keyart'),F('panel_chase2','st_dnb','m_konvoj','ld_drift','m_sky')],
'liquid':[F('st_liquid','m_labe','plane_jet'),F('st_liquid','m_zamek','bridge'),F('st_liquid','m_vanov','m_labe','ld_flares')],
'jungle':[F('m_zamek','m_labe'),F('st_jungle','street','m_vanov'),F('st_jungle','zombie','m_konvoj')],
'trap':[F('street','m_trmice'),F('st_trap','m_labsky','m_hlidka'),F('st_trap','heist','m_labsky','panel_chase2')],
'rap':[F('street','m_trmice'),F('st_rap','rap','m_labsky'),F('gang','st_rap','heist','m_decin')],
'oldschool':[F('st_oldschool','street'),F('st_oldschool','m_pizza','ld_garage'),F('st_oldschool','gang','street')],
'lofi':[F('story/lofi4','street','panel_plaza'),F('story/lofi2','story/lofi5','story/lofi1'),F('story/lofi5','bridge','story/lofi1')],
'noc':[F('street','st_noc','panel_plaza'),F('m_hlidka','bridge','st_noc'),F('keyart','m_dcnoc','bridge','m_decin')],
'labe':[F('st_labe','panel_river','plane_jet'),F('m_labe','bridge','m_zamek'),F('m_labe','panel_chase2','m_decin','keyart')],
'synth':[F('st_synth','street'),F('panel_car','ld_garage','ld_lock'),F('ld_drift','ld_lock','m_dcnoc','ld_flares')],
'tramp':[F('panel_plaza','m_trmice'),F('st_tramp','m_taxi','m_vanov'),F('st_tramp','m_zamek','bridge')]}
json.dump({'songs':{'rock_alt':rock,'techno_v1':te,'phonk_v1':ph},'beat':{'techno_v1':BEAT,'rock_alt':RBEAT},'kick':{'techno_v1':KICK,'rock_alt':RKICK},'cap':{'techno_v1':CAP,'rock_alt':RCAP},'seq':{'story/a_'+k:v for k,v in SEQ.items()},'st':st},open('public/clips/tl.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
import os
al={x[1] for s in(rock,te,ph) for x in s}|{f for s in st.values() for l in s for f in l}
print([a for a in al if not os.path.exists('public/art/'+a+('.webp' if a.startswith('story/') else '.jpg'))]);print(sorted(st))
