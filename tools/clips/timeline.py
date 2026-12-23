"""Storyboards for the radio clips -> public/clips/tl.json. Run from the repo root."""
import json
R=lambda n:'story/r_'+n;T=lambda n:'story/techno%d'%n;P=lambda n:'story/phonk%d'%n
# [start, frame, caption, level 0 calm / 1 verse / 2 chorus action]
rock=[[0,R('sky'),'',0],[3.8,R('black'),'',0],[7.4,'bridge','',1],
[10.8,R('run'),'I keep running through the broken streets',1],[13.0,R('black'),'Light goes out when the sirens meet',1],
[15.7,R('heart'),'Counting every heartbeat under heavy heat',1],[18.5,R('shadow'),"Shadows in the corner and they don't retreat",1],
[22.4,R('sky'),'The sky is turning charcoal and the rain is turning cold',0],[24.8,R('grave'),'Another story finished and another one untold',0],
[27.0,R('pipes'),'Pressure in the pipes, yeah, the pressure in the chest',1],[29.4,R('heart'),'The pressure in the chest',1],
[31.5,R('nomercy'),"No time for the mercy and there's no time for the rest",1],
[35.2,R('jump'),"I WON'T FALL!",2],[37.7,R('roof'),"I WON'T FADE!",2],[41.2,R('drift'),"I'LL FIND MY WAY",2],[43.1,R('gate'),'TO THIS PLACE!',2],[45.8,'panel_chase2','',2],
[48.4,R('jump'),"I WON'T FALL!",2],[50.4,R('drift'),"I'LL FIND MY WAY TO THIS PLACE!",2],[52.6,R('gate'),"WE'LL FIND OUR WAY TO THIS PLACE!",2],[55.0,'shootout','',2],
[56.7,R('run'),'I keep running through the broken streets',1],[59.4,R('black'),'Light goes out when the sirens meet',1],
[61.8,R('tunnel'),'Searching for the exit while the walls start to bleed',1],[64.2,R('shadow'),"Everything I'm missing is the only thing I need",1],
[68.2,R('grave'),'Gravity is heavy on a spirit made of lead',0],[70.5,R('grave'),'Walking through the graveyard of the secrets in my head',0],
[72.9,R('control'),'Systematic failure in a systematic mind',1],[75.7,R('leave'),'Leaving every single bit of innocence behind',0],
[80.3,R('hammer'),"I WON'T FALL!",2],[83.4,R('roof'),"I WON'T FADE!",2],[85.4,'shootout','',2],[86.9,R('drift'),"I'LL FIND MY WAY",2],[88.8,R('jump'),'TO THIS PLACE!',2],[91.3,'panel_chase2','',2],
[93.9,R('hammer'),"I WON'T FALL!",2],[96.4,R('gate'),"I'LL FIND MY WAY TO THIS PLACE!",2],[98.4,R('drift'),"I'LL FIND MY WAY",2],[100.2,R('jump'),'TO THIS PLACE!',2],
[102.6,R('leave'),"I won't fall... I won't fade...",0],[106.7,R('gone'),"I'm gone.",0]]
M='Machines are breathing in the dark';S='Steel and fire, every spark'
te=[[0,T(5),'',0],[4.2,T(11),'',0],[9.0,T(17),'',0],[11.9,T(1),'',1],[14.8,T(17),M,0],[18.1,T(2),S,1],[20.0,T(16),S,1],[22.4,T(9),'',1],[25.8,T(1),'',1],
[29.2,T(17),'Machines are breathing, breathing in the dark',0],[31.6,T(4),'Machines are breathing, breathing in the dark',0],[33.0,T(2),S,1],[34.9,T(16),S,1],
[36.5,T(10),'MOVE YOUR BODY!',2],[37.8,T(13),'MOVE YOUR BODY!',2],[39.0,T(9),'FEEL THE FACTORY!',2],[40.4,T(15),'FEEL THE FACTORY!',2],[41.7,T(16),'',2],[43.0,T(14),'',2],[44.8,T(15),'WE ARE THE RHYTHM',2],[46.4,T(12),'WE ARE THE ENERGY!',2],[48.0,T(5),'WE ARE THE ENERGY!',2],[49.4,T(3),'FACTORY!',2],
[50.8,T(13),'MOVE YOUR BODY!',2],[52.2,T(10),'MOVE YOUR BODY!',2],[53.7,T(14),'FEEL THE FACTORY!',2],[55.3,T(9),'WE ARE THE RHYTHM',2],[56.4,T(15),'WE ARE THE RHYTHM',2],[57.5,T(12),'WE ARE THE ENERGY!',2],[59.0,T(10),'',2],[60.3,T(16),'',2],[61.6,T(3),'',2],[62.9,T(13),'',2],[64.2,T(8),'',2],[65.5,T(15),'',2],[67.0,T(11),'',1],[70.0,T(4),'',0],
[72.8,T(17),M,0],[77.7,T(2),S,1],[79.2,T(16),S,1],[81.4,T(1),'',1],[85.0,T(9),'',1],[88.4,T(17),'Machines are breathing, breathing in the dark',0],[90.8,T(4),'Machines are breathing, breathing in the dark',0],[92.6,T(2),S,1],[94.3,T(16),S,1],
[95.7,T(13),'MOVE YOUR BODY!',2],[96.9,T(10),'MOVE YOUR BODY!',2],[98.0,T(15),'FEEL THE FACTORY!',2],[99.4,T(14),'FEEL THE FACTORY!',2],[100.9,T(16),'',2],[102.5,T(9),'WE ARE THE RHYTHM',2],[104.1,T(3),'WE ARE THE RHYTHM',2],[105.6,T(12),'WE ARE THE ENERGY!',2],[107.3,T(5),'FACTORY!',2],[108.5,T(8),'',2],
[109.7,T(10),'MOVE YOUR BODY!',2],[111.3,T(13),'MOVE YOUR BODY!',2],[112.9,T(14),'FEEL THE FACTORY!',2],[114.3,T(15),'WE ARE THE RHYTHM',2],[115.5,T(9),'WE ARE THE RHYTHM',2],[116.7,T(12),'WE ARE THE ENERGY!',2],[118.1,T(3),'WE ARE THE RHYTHM',2],[119.3,T(10),'WE ARE THE RHYTHM',2],[120.4,T(12),'WE ARE THE ENERGY!',2],[121.8,T(13),'',2],[123.4,T(11),'FACTORY',0]]
G='Grinding in the gears while the pavement starts to peel';W='WATCH US TILL THE BREAK OF DAWN!'
ph=[[0,P(1),'',0],[4,'ld_garage','',0],[7.6,'panel_start2','',1],[10.9,P(3),'Sliding through the night, smoke behind the wheels',2],[14.8,'ld_drift','',2],[18.4,P(1),G,1],[22.0,'racestart',G,1],
[25.7,'bridge','Midnight on the bridge, you know how it feels',1],[29.3,P(4),'Static in the brain and the engine is the healer',1],[33.7,P(2),'NIGHT SHIFT, SHADOW IN THE FOG',2],[37.7,'ld_drift','DRIFTING!',2],[40.4,P(3),'SLIDE TILL THE SUN IS GONE',2],[44.0,'panel_cutoff',W,2],[46.2,'panel_chase2',W,2],[48.6,'racestart','',2],
[51.4,P(3),W,2],[54.6,'ld_drift','SIDE TO SIDE, WE DRIFT UNTIL THE DAWN',2],[58.8,'panel_cutoff','SIDE TO SIDE!',2],[63.1,P(5),"Tail lights in the fog and then we're gone",0],
[66.3,'m_dcnoc','Drifting through the shadows in a midnight haze',1],[70.1,'street','Running through the static while the world is fast asleep',0],[73.7,'bridge','Promises of midnight are the only ones I keep',0],
[77.8,P(2),'NIGHT SHIFT, SHADOW IN THE FOG',2],[81.1,'ld_drift','DRIFTING!',2],[84.7,P(3),'SLIDE UNTIL THE SUN IS GONE',2],[88.4,'panel_cutoff',W,2],[90.5,'panel_chase2',W,2],[93.4,'m_vanov','',2],[96.0,P(3),W,2],[99.4,'racestart','',1],[103.0,'ld_drift','',1],[106.4,'m_dcnoc','',1],[109.5,P(5),'Tail lights...',0],[112.3,P(5),"...then we're gone",0]]
# stations without lyric clip: calm / verse / loud frames
F=lambda *a:list(a)
st={
'rock':[F(R('sky'),R('black'),R('grave'),R('shadow')),F(R('run'),R('nomercy'),R('tunnel'),'st_rock',R('pipes')),F(R('gate'),R('drift'),'st_rock',R('jump'),'shootout',R('roof'),R('hammer'))],
'macht':[F('st_macht','m_vanov'),F('panel_start2','ld_garage','m_dcnoc'),F('st_macht','ld_drift','panel_cutoff','racestart','m_zamek')],
'phonk':[F(P(1),P(5),'ld_garage'),F(P(4),'st_phonk','bridge'),F(P(3),'ld_drift','panel_cutoff','panel_chase2','racestart')],
'disco':[F('st_disco','m_dcnoc'),F('st_disco','panel_start2','street'),F('st_disco','m_zamek','end_zavod')],
'techno':[F(T(17),T(4),T(11)),F(T(9),T(2),T(1),T(14)),F(T(10),T(13),T(15),T(3),T(12),T(16),T(8),T(5))],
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
json.dump({'songs':{'rock_alt':rock,'techno_v1':te,'phonk_v1':ph},'st':st},open('public/clips/tl.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
import os
al={x[1] for s in(rock,te,ph) for x in s}|{f for s in st.values() for l in s for f in l}
print([a for a in al if not os.path.exists('public/art/'+a+('.webp' if a.startswith('story/') else '.jpg'))]);print(sorted(st))
