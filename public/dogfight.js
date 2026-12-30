/* ---------- VZDUŠNÝ BOJ: free-for-all s boty ---------- */
const DF={on:false,bots:[],t:0,dur:180,n:4,hp:160,maxhp:160,inv:0,kills:0,deaths:0,cash:0,streak:0,lastK:-99,feed:[],gT:0};
const DFN=['Sokol','Výr','Kavka','Orel','Racek','Čáp','Sýček','Datel','Strnad','Krahujec','Moták','Dudek'];
const DFC=['#ff4d4d','#ffb020','#4dd8ff','#7bd34a','#ff6bd6','#b08cff','#ffe14d','#4dffb8','#ff8a4d','#8ab4ff','#d0ff4d','#ff4d9a'];
const DFHP={sport:70,jet:100,su7:110,koncept:90};
const DFDMG={m:6,c:10,r:55,g:40,b:60};

function dfCss(){if($('dfCss'))return;const s=document.createElement('style');s.id='dfCss';s.textContent=`
#dfB{position:fixed;right:calc(max(12px,env(safe-area-inset-right)) + 176px);top:calc(max(8px,env(safe-area-inset-top)) + 54px);z-index:31;display:none;padding:4px 11px;border-radius:12px;border:2px solid #fff;background:linear-gradient(135deg,#ff4d4d,#a0101c);color:#fff;font:400 16px Bangers,sans-serif;letter-spacing:1.5px;box-shadow:0 4px 18px rgba(0,0,0,.5);cursor:pointer}
@media (max-aspect-ratio:1/1){#dfB{right:auto;left:182px;top:auto;bottom:calc(max(10px,env(safe-area-inset-bottom)) + 196px);font-size:14px}}
body.flying #dfB{display:block}body.df #dfB{display:none}
#dfSel,#dfRes{position:fixed;left:50%;top:50%;transform:translate(-50%,-50%);z-index:45;display:none;background:rgba(8,10,20,.96);border:2px solid #ff4d4d;border-radius:14px;padding:14px 16px;width:min(92vw,440px);color:#fff;font-family:Oswald,sans-serif;text-align:center}
#dfSel.on,#dfRes.on{display:block}
#dfSel h3,#dfRes h3{font:400 30px Bangers,sans-serif;letter-spacing:2px;margin:0 0 6px;color:#ff8080}
#dfSel p{margin:4px 0 8px;font-size:13px;color:#ccd}
#dfSel .row{display:flex;gap:6px;justify-content:center;margin:6px 0 10px;flex-wrap:wrap}
#dfSel .row button{min-width:52px;padding:7px 10px;border-radius:9px;border:1px solid rgba(255,255,255,.3);background:rgba(255,255,255,.07);color:#fff;font:400 20px Bangers,sans-serif;letter-spacing:1px;cursor:pointer}
#dfSel .row button.on{background:#ff4d4d;border-color:#fff}
#dfSel .go,#dfRes .go{margin:8px 4px 0;padding:9px 22px;border-radius:10px;border:2px solid #fff;background:linear-gradient(135deg,#ff4d4d,#a0101c);color:#fff;font:400 22px Bangers,sans-serif;letter-spacing:2px;cursor:pointer}
#dfSel .x,#dfRes .x{background:rgba(255,255,255,.1)}
#dfSel small{display:block;color:#aab;font-size:12px;margin-top:2px}
#dfSel{max-height:92vh;overflow-y:auto}#dfSel .mis{display:block;width:100%;text-align:left;margin:6px 0;padding:8px 12px;border-radius:10px;border:1px solid rgba(255,255,255,.25);background:linear-gradient(90deg,rgba(255,77,77,.25),rgba(255,255,255,.04));color:#fff;cursor:pointer}#dfSel .mis b{font:400 19px Bangers,sans-serif;letter-spacing:1px}#dfSel .mis.boss{border-color:#ffcc1a;background:linear-gradient(90deg,rgba(140,40,200,.5),rgba(20,0,30,.6))}
.dfTag.boss{font:16px Bangers,sans-serif;letter-spacing:1px}.dfTag.boss i{width:70px;height:6px}
#dfRes table{width:100%;border-collapse:collapse;margin:6px 0;font-size:15px}#dfRes td{padding:3px 6px;border-bottom:1px solid rgba(255,255,255,.1)}#dfRes tr.me td{color:#ffcc1a;font-weight:700}
#dfHud{position:fixed;left:50%;transform:translateX(-50%);top:calc(max(8px,env(safe-area-inset-top)) + 66px);z-index:15;display:none;gap:10px;align-items:center;background:rgba(40,6,10,.75);border:1px solid rgba(255,120,120,.6);border-radius:10px;padding:5px 12px;color:#fff;font:15px Oswald,sans-serif;white-space:nowrap}
body.df #dfHud{display:flex}#dfHud b{font:400 20px Bangers,sans-serif;letter-spacing:1px;color:#ffcc1a}
#dfHud .hp{width:90px;height:9px;border-radius:5px;background:rgba(255,255,255,.15);overflow:hidden}#dfHud .hp i{display:block;height:100%;background:linear-gradient(90deg,#ff3b3b,#7bd34a)}
#dfLb{position:fixed;left:max(10px,env(safe-area-inset-left));top:calc(max(8px,env(safe-area-inset-top)) + 210px);z-index:14;display:none;background:rgba(5,8,16,.6);border-radius:8px;padding:4px 8px;color:#fff;font:12px Oswald,sans-serif;line-height:1.45;pointer-events:none}
body.df #dfLb{display:block}#dfLb .me{color:#ffcc1a}
#dfFeed{position:fixed;right:max(10px,env(safe-area-inset-right));top:calc(max(8px,env(safe-area-inset-top)) + 210px);z-index:14;color:#fff;font:13px Oswald,sans-serif;text-align:right;pointer-events:none;text-shadow:0 1px 3px #000}
.dfTag{position:fixed;z-index:12;pointer-events:none;transform:translate(-50%,-100%);font:700 15px Oswald,sans-serif;color:#fff;text-shadow:0 0 3px #000,0 1px 3px #000,0 0 8px #000;text-align:center;white-space:nowrap;display:none}
.dfTag u{display:block;text-decoration:none;font-size:12px;opacity:.9}.dfTag.off{opacity:1}.dfTag.off:after{background:rgba(0,0,0,.35)}.dfTag i{display:block;width:44px;height:5px;margin:2px auto 0;background:rgba(255,255,255,.25);border-radius:2px;overflow:hidden}.dfTag i b{display:block;height:100%}
.dfTag:after{content:'';display:block;width:14px;height:14px;margin:3px auto 0;border:3px solid currentColor;box-shadow:0 0 6px #000;transform:rotate(45deg)}
#dfDmg{position:fixed;inset:0;z-index:11;pointer-events:none;box-shadow:inset 0 0 120px 40px rgba(255,0,0,.75);opacity:0;transition:opacity .25s}
@media (max-width:700px){#dfHud{font-size:13px;gap:7px;padding:4px 8px}#dfHud .hp{width:60px}#dfLb,#dfFeed{top:calc(max(8px,env(safe-area-inset-top)) + 150px)}}
`;document.head.appendChild(s)}

function dfUI(){dfCss();if($('dfB'))return;const mk=(id,tag)=>{const e=document.createElement(tag||'div');e.id=id;document.body.appendChild(e);return e};
 const b=mk('dfB','button');b.textContent='⚔ BOJ / MISE';b.onclick=e=>{e.stopPropagation();Snd.click&&Snd.click();dfSel()};
 mk('dfSel');mk('dfRes');mk('dfHud');mk('dfLb');mk('dfFeed');mk('dfDmg')}

function dfSel(){dfUI();if(G.mode!=='roam'||G.zombie||G.vs){toast('⚔ Vzdušný boj jde jen ve volné jízdě');return}const el=$('dfSel');DF.selN=DF.selN||4;DF.selT=DF.selT||3;
 const r=()=>{el.innerHTML=`<h3>⚔ VZDUŠNÝ BOJ</h3><p>Každý sám za sebe! Boti létají a střílí po sobě i po tobě. Za každý sestřel dostaneš peníze.</p>
<div>KOLIK SOUPEŘŮ?</div><div class="row">${[2,4,6,8,10].map(n=>`<button data-n="${n}" class="${DF.selN===n?'on':''}">${n}</button>`).join('')}</div>
<div>JAK DLOUHO?</div><div class="row">${[2,3,5,8].map(n=>`<button data-t="${n}" class="${DF.selT===n?'on':''}">${n} min</button>`).join('')}</div>
<small>Odměna: ${dfRew(DF.selN).toLocaleString('cs-CZ')} Kč za sestřel • série = ×2 • vítěz +${(DF.selN*1500).toLocaleString('cs-CZ')} Kč</small>
<button class="go" data-go="1">▶ DO BOJE</button><button class="go x" data-x="1">ZAVŘÍT</button><h3 style="margin-top:12px;font-size:24px">✈ LETECKÉ MISE</h3>${DFMIS.filter(m=>!m.hide).map(m=>`<button class="mis${m.boss?' boss':''}" data-mis="${m.id}"><b>${m.ic} ${m.n}${SAVE.dfMis&&SAVE.dfMis[m.id]?' ✅':''}</b><small>${m.d} • ${m.bots.length} nepřátel • ${m.t} min • ${m.lives} životy • odměna ${m.rew.toLocaleString('cs-CZ')} Kč</small></button>`).join('')}`;
  if(typeof airMenu==='function')airMenu(el);
  el.querySelectorAll('[data-n]').forEach(e=>e.onclick=ev=>{ev.stopPropagation();DF.selN=+e.dataset.n;r()});
  el.querySelectorAll('[data-t]').forEach(e=>e.onclick=ev=>{ev.stopPropagation();DF.selT=+e.dataset.t;r()});
  el.querySelector('[data-x]').onclick=ev=>{ev.stopPropagation();el.classList.remove('on')};
  el.querySelectorAll('[data-mis]').forEach(e=>e.onclick=ev=>{ev.stopPropagation();el.classList.remove('on');dfMisGo(e.dataset.mis)});
  el.querySelector('[data-go]').onclick=ev=>{ev.stopPropagation();el.classList.remove('on');dfGo(DF.selN,DF.selT)}};
 r();el.classList.add('on');if(typeof FLY!=='undefined'){FLY.open=false;flyDraw()}}

function dfRew(n){return DF.mis?1000:1500+n*100}
const DFMIS=[
 {id:'hlidka',n:'Hlídka nad Labem',ic:'🛩',d:'Nad Labem krouží 4 letečtí piráti a strašej turisty. Sestřel je všechny.',t:4,rew:15000,lives:3,bots:[['sport','Pirát Kudla'],['sport','Pirát Šroubek'],['jet','Pirát Brejle'],['jet','Pirát Kapitán']]},
 {id:'eskadra',n:'Kájova eskadra',ic:'🚀',d:'Kájův gang si koupil stíhačky. Šest strojů letí nad Střekov. Zastav je!',t:5,rew:30000,lives:3,bots:[['jet','Kájův Jestřáb'],['jet','Kájův Sup'],['su7','Kájův Kondor'],['su7','Kájův Raroh'],['koncept','Kájův Fantom'],['jet','Kájův Ostříž']]},
 {id:'rap',n:'Doktor Rap: Vzdušný koncert',ic:'🎤',d:'Doktor Rap ukradl černo-fialovou stíhačku a chce z oblohy pouštět jen svůj rap na celé Ústí. Má 4 kumpány. Sestřel celou kapelu!',t:6,rew:60000,lives:4,boss:1,bots:[['koncept','DOKTOR RAP',1],['su7','MC Vrtule'],['su7','DJ Sirka'],['jet','Lil Turbo'],['jet','Beat Bombér']]}];
const DFTAUNT=['🎤 „Ústí bude poslouchat jen můj rap!“','🎤 „Tvoje letadlo nemá žádnej flow!“','🎤 „Tohle je můj koncert, ty seš jen předskokan!“','🎤 „Slyšíš ten beat? To je zvuk tvý porážky!“','🎤 „Mikrofon je zlatej, ty seš plechovej!“','🎤 „Refrén: padáš, padáš, padáš dolů!“'];
function dfMisGo(id){const M=DFMIS.find(m=>m.id===id);if(!M)return;const w=G.world,p=w&&w.player;if(!p)return;if(!FLY.on){const o=flyOwned();flyStart(o.includes(SAVE.plane)?SAVE.plane:'jet')}if(!FLY.on)return;dfStart(M.bots.length,M.t,M)}

function dfGo(n,min){const w=G.world,p=w&&w.player;if(!p)return;
 if(!FLY.on){const o=flyOwned();flyStart(o.includes(SAVE.plane)?SAVE.plane:'sport')}if(!FLY.on)return;dfStart(n,min)}

function dfStart(n,min,mis){dfUI();dfClear();const w=G.world,p=w.player;Object.assign(DF,{on:true,won:0,n,mis:mis||null,lives:mis?mis.lives:0,dur:min*60,t:min*60,hp:DF.maxhp,inv:3,kills:0,deaths:0,cash:0,streak:0,lastK:-99,feed:[],tauntT:6});
 const types=['sport','jet','su7','koncept'];for(const t of types)flyLoadGlb(t);
 for(let i=0;i<n;i++){const ms=mis&&mis.bots[i];const b={dfb:true,boss:!!(ms&&ms[2]),name:ms?ms[1]:DFN[i%DFN.length],col:ms?(ms[2]?'#ffcc1a':'#ff5a5a'):DFC[i%DFC.length],type:ms?ms[0]:types[(i+(Math.random()*4|0))%4],kills:0,deaths:0,cd:0,rc:rr(3,8),rt:0,tg:null,gT:0,gh:0,dead:false,fall:0,resp:0,a:0,pitch:0,roll:0,spd:0,x:0,y:0,z:0,vx:0,vy:0,vz:0};
  b.mesh=flyModel(b.type);if(b.boss)b.mesh.scale.setScalar(1.5);R3.scene.add(b.mesh);const tag=document.createElement('div');tag.className='dfTag'+(b.boss?' boss':'');tag.style.color=b.col;tag.innerHTML=b.name+'<u></u><i><b style="background:'+b.col+'"></b></i>';document.body.appendChild(tag);b.tag=tag;dfSpawn(b,p,i);DF.bots.push(b)}
 document.body.classList.add('df');floatMsg(mis?mis.ic+' '+mis.n.toUpperCase():'⚔ VZDUŠNÝ BOJ! SESTŘEL JE!',2.4);if(mis)dfFeed(mis.boss?'Doktor Rap startuje svůj koncert!':'Sestřel všechny ('+n+')');Snd.pb&&Snd.pb('blowoff',.4,.6);AN&&AN.ev&&AN.ev('dogfight_start',{bots:n,min})}

function dfSpawn(b,p,i){const P=PLANES[b.type],a=Math.random()*6.28,d=rr(1800,3600);
 b.x=p.x+Math.cos(a)*d;b.y=p.y+Math.sin(a)*d;b.z=rr(600,1200);b.a=Math.atan2(p.y-b.y,p.x-b.x)+rr(-1,1);b.pitch=0;b.roll=0;b.spd=P.cruise;
 b.maxhp=b.hp=b.boss?700:(DFHP[b.type]||90)*(DF.mis?1.2:1);if(b.boss){b.rc=3}b.dead=false;b.fall=0;b.inv=2;b.tg=null;b.rt=0;b.zz=b.z;if(b.mesh)b.mesh.visible=true}

function dfClear(){for(const b of DF.bots){if(b.mesh)R3.scene.remove(b.mesh);if(b.tag)b.tag.remove()}DF.bots.length=0}

function dfEnd(quiet){if(!DF.on)return;DF.on=false;document.body.classList.remove('df');const res=DF.bots.map(b=>({n:b.name,k:b.kills,d:b.deaths,c:b.col}));dfClear();
 if(typeof FLY!=='undefined')for(let i=FLY.shots.length-1;i>=0;i--)if(FLY.shots[i].o)FLY.shots.splice(i,1);
 const dm=$('dfDmg');if(dm)dm.style.opacity=0;if(quiet)return;
 if(DF.mis){const M=DF.mis,won=!!DF.won,first=won&&!(SAVE.dfMis&&SAVE.dfMis[M.id]);let rew=0;if(won){rew=first?M.rew:Math.round(M.rew*.3);SAVE.cash+=rew;DF.cash+=rew;window.SK&&SK.add(first?120:40);SAVE.dfMis=SAVE.dfMis||{};SAVE.dfMis[M.id]=1;save();AN&&AN.ev&&AN.ev('airmission_win',{id:M.id})}
  const el=$('dfRes');el.innerHTML=`<h3>${won?'🏆 MISE SPLNĚNA!':'☠ MISE NESPLNĚNA'}</h3><p style="margin:4px 0 8px">${M.ic} ${M.n}</p>${won&&M.boss?'<p style="color:#ffcc1a">Doktor Rap skončil v Labi i se zlatým mikrofonem. Ústí si zase pustí, co chce!</p>':''}${won?'':`<p>${DF.t<=0?'Došel čas.':'Sestřelili tě '+DF.deaths+'×.'} Zkus to znovu!</p>`}
<div>Sestřelů: <b>${DF.kills}</b> / ${DF.n} • Vyděláno: <b style="color:#7bd34a">${DF.cash.toLocaleString('cs-CZ')} Kč</b>${rew?` (odměna za misi ${rew.toLocaleString('cs-CZ')} Kč${first?'':' — opakování'})`:''}</div>
<button class="go" data-a="1">${won?'🔁 ZNOVU':'⚔ ZKUSIT ZNOVU'}</button><button class="go x" data-x="1">ZAVŘÍT</button>`;
  el.querySelector('[data-a]').onclick=e=>{e.stopPropagation();el.classList.remove('on');dfMisGo(M.id)};el.querySelector('[data-x]').onclick=e=>{e.stopPropagation();el.classList.remove('on')};el.classList.add('on');return}
 res.push({n:'TY',k:DF.kills,d:DF.deaths,me:1});res.sort((a,b)=>b.k-a.k||a.d-b.d);const win=res[0].me;let bonus=0;if(win&&DF.kills>0){bonus=DF.n*1500;SAVE.cash+=bonus;DF.cash+=bonus;save()}
 const el=$('dfRes');el.innerHTML=`<h3>${win?'🏆 VYHRÁL JSI!':'⏱ KONEC BOJE'}</h3><table>${res.map((r,i)=>`<tr class="${r.me?'me':''}"><td>${i+1}.</td><td style="text-align:left;color:${r.me?'':r.c}">${r.n}</td><td>💥 ${r.k}</td><td>☠ ${r.d}</td></tr>`).join('')}</table>
<div>Vyděláno: <b style="color:#7bd34a">${DF.cash.toLocaleString('cs-CZ')} Kč</b>${bonus?` (vítězný bonus ${bonus.toLocaleString('cs-CZ')} Kč)`:''}</div>
<button class="go" data-a="1">⚔ ZNOVU</button><button class="go x" data-x="1">ZAVŘÍT</button>`;
 el.querySelector('[data-a]').onclick=e=>{e.stopPropagation();el.classList.remove('on');dfGo(DF.n,DF.dur/60)};el.querySelector('[data-x]').onclick=e=>{e.stopPropagation();el.classList.remove('on')};el.classList.add('on')}

function dfAlive(o,w){return o&&(o===w.player?DF.inv<=0&&!!w.player.air:!o.dead&&!o.fall)}

function dfBot(w,b,dt){const P=PLANES[b.type],p=w.player;
 if(b.dead){if(DF.mis)return;b.resp-=dt;if(b.resp<=0)dfSpawn(b,p);return}
 if(b.fall>0){b.fall-=dt;b.pitch=Math.max(-1.1,b.pitch-dt*.8);b.roll+=dt*5;b.spd=Math.max(P.min,b.spd*(1-dt*.2));dfMove(b,P,dt);if(Math.random()<dt*25)FLY.trail.push({x:b.x,y:b.y,z:b.z,t:0,max:rr(1.4,2.4),s:rr(14,26),fire:Math.random()<.4});
  const gh=flyGround(b.x,b.y);if(b.fall<=0||b.z<=gh+4){dfBoom(b.x,b.y,Math.max(gh,b.z),1.4);b.dead=true;b.resp=4;b.mesh.visible=false}return}
 b.inv=Math.max(0,(b.inv||0)-dt);
 // target
 b.rt-=dt;if(b.rt<=0||!dfAlive(b.tg,w)){b.rt=rr(2,4);let best=null,bd=1e18;const C=DF.mis?[]:DF.bots.filter(o=>o!==b&&dfAlive(o,w));if(dfAlive(p,w))C.push(p);for(const o of C){let d=Math.hypot(o.x-b.x,o.y-b.y,o.z-b.z);if(o===p)d*=.8;d*=rr(.7,1.3);if(d<bd){bd=d;best=o}}b.tg=best}
 const t=b.tg;let tx,ty,tz;
 if(t){const d=Math.hypot(t.x-b.x,t.y-b.y,t.z-b.z),lt=Math.min(1.2,d/2900);tx=t.x+(t.vx||0)*lt;ty=t.y+(t.vy||0)*lt;tz=t.z+(t.vz||0)*lt}else{tx=p.x+Math.cos(b.a)*3000;ty=p.y+Math.sin(b.a)*3000;tz=800}
 b.gT-=dt;if(b.gT<=0){b.gT=.25;const la=1.2;b.gh=Math.max(flyGround(b.x,b.y),flyGround(b.x+b.vx*la,b.y+b.vy*la))}
 const floor=b.gh+220;if(b.z<floor+150)tz=Math.max(tz,floor+500);tz=clamp(tz,b.gh+180,2600);
 if(typeof inKraj==='function'&&!inKraj(b.x,b.y)){tx=p.x;ty=p.y}
 const da=wrapA(Math.atan2(ty-b.y,tx-b.x)-b.a),dh=Math.hypot(tx-b.x,ty-b.y);
 b.roll+=(clamp(da*2.2,-1.1,1.1)-b.roll)*Math.min(1,dt*P.roll*.6);
 b.a+=P.turn*.92*Math.sin(b.roll)*dt*(.55+.45*Math.cos(b.pitch));
 const dp=clamp(Math.atan2(tz-b.z,Math.max(60,dh)),-.75,.75);b.pitch+=(dp-b.pitch)*Math.min(1,dt*P.pitch*.9);
 const far=t&&Math.hypot(t.x-b.x,t.y-b.y)>2400,ts=far?P.cruise+(P.max-P.cruise)*.6:P.cruise*.95;b.spd+=(ts-b.spd)*Math.min(1,dt*.6);b.spd-=Math.sin(b.pitch)*150*dt;b.spd=clamp(b.spd,P.min*.9,P.max);
 dfMove(b,P,dt);
 if(b.z<b.gh+P.len*.12+4){b.z=b.gh+P.len*.12+4;b.pitch=.4}
 // weapons
 b.cd-=dt;b.rc-=dt;if(t){const f=flyFwd(b),dx=t.x-b.x,dy=t.y-b.y,dz=t.z-b.z,d=Math.hypot(dx,dy,dz)||1,dot=(dx*f.x+dy*f.y+dz*f.z)/d;
  if(dot>.975&&d<1500&&b.cd<=0){b.cd=b.type==='sport'?rr(.09,.14):rr(.11,.17);if(Math.random()<.06)b.cd=rr(.6,1.2);const can=b.type!=='sport',v=b.spd+(can?2600:2900),sp=.035,sa=Math.sin(b.a),ca=Math.cos(b.a);
   const ax=f.x+(Math.random()-.5)*sp,ay=f.y+(Math.random()-.5)*sp,az=f.z+(Math.random()-.5)*sp;FLY.shots.push({k:can?'c':'m',o:b,x:b.x+ca*P.len*.45,y:b.y+sa*P.len*.45,z:b.z+f.z*P.len*.45-2,vx:ax*v,vy:ay*v,vz:az*v,life:1.4})}
  if(b.type!=='sport'&&b.rc<=0&&dot>.9&&d>500&&d<2600){b.rc=b.boss?rr(2.5,4.5):rr(6,11);const v=Math.max(1600,b.spd+1000);FLY.shots.push({k:'r',o:b,m:1,x:b.x,y:b.y,z:b.z-4,vx:f.x*v,vy:f.y*v,vz:f.z*v,life:4.5,tg:t,sm:0});if(t===p)floatMsg('🚀 RAKETA NA TEBE! ZATÁČEJ!',1.2)}}}

function dfMove(b,P,dt){const h=b.spd*Math.cos(b.pitch);b.vx=Math.cos(b.a)*h;b.vy=Math.sin(b.a)*h;b.vz=b.spd*Math.sin(b.pitch);b.x+=b.vx*dt;b.y+=b.vy*dt;b.z=Math.min(3000,b.z+b.vz*dt);b.zz=b.z}

function dfBoom(x,y,z,s){for(let i=0;i<10;i++)FLY.trail.push({x:x+rr(-25,25)*s,y:y+rr(-25,25)*s,z:z+rr(-15,25)*s,t:0,max:rr(1.2,2.6),s:rr(18,40)*s,fire:i<6});const w=G.world,p=w.player;if(p&&Math.hypot(x-p.x,y-p.y,z-p.z)<2500){Snd.boom&&Snd.boom();shake(4)}}

/* hit test for a projectile (called from flyShots) */
function dfHit(w,s){if(!DF.on)return false;const p=w.player,rk=s.k==='r'?30:s.k==='g'||s.k==='b'?25:0;
 for(const b of DF.bots){if(b===s.o||b.dead||b.fall)continue;const r=PLANES[b.type].len*(b.boss?.75:.5)+rk+(s.o?0:14);if(Math.abs(b.x-s.x)<r&&Math.abs(b.y-s.y)<r&&Math.abs(b.z-s.z)<r&&Math.hypot(b.x-s.x,b.y-s.y,b.z-s.z)<r){dfFx(s);dfDmg(b,(DFDMG[s.k]||6)*(s.o?1:(SAVE.hero==='marek'?1.6:1)*(fwu('fgun','dmg')||1)),s.o||'P');return true}}
 if(s.o&&p&&p.air){const r=PLANES[p.air].len*.42+rk;if(Math.hypot(p.x-s.x,p.y-s.y,p.z-s.z)<r){dfFx(s);dfDmg(p,(DFDMG[s.k]||6)*.55,s.o);return true}}
 return false}
function dfFx(s){if(s.k==='m'||s.k==='c'){if(Math.random()<.5)FLY.trail.push({x:s.x,y:s.y,z:s.z,t:0,max:.6,s:rr(4,8)})}else dfBoom(s.x,s.y,s.z,.6)}
function dfAt(x,y,z){for(const b of DF.bots){if(b.dead||b.fall)continue;const r=PLANES[b.type].len*.55+16;if(Math.hypot(b.x-x,b.y-y,b.z-z)<r)return b}return null}

function dfDmg(v,d,by){const w=G.world,p=w.player;
 if(v===p){if(DF.inv>0)return;DF.hp-=d;const dm=$('dfDmg');if(dm){dm.style.opacity=.8;clearTimeout(DF.dmT);DF.dmT=setTimeout(()=>dm.style.opacity=0,180)}shake(2);if(DF.hp<=0)dfKill(p,by);return}
 if(v.inv>0)return;v.hp-=d;if(by!=='P'&&by)v.tg=by;if(v.hp<=0)dfKill(v,by)}

function dfKill(v,by){const w=G.world,p=w.player,kn=by==='P'?'TY':by&&by.name?by.name:'';
 if(by==='P'){DF.kills++;DF.streak=w.t-DF.lastK<10?DF.streak+1:1;DF.lastK=w.t;const c=dfRew(DF.n)*(DF.streak>1?2:1);SAVE.cash+=c;DF.cash+=c;window.SK&&SK.add(25);save();floatMsg('💥 SESTŘELEN '+v.name+'! +'+c.toLocaleString('cs-CZ')+' Kč'+(DF.streak>1?' (SÉRIE ×'+DF.streak+')':''),1.8);Snd.cash&&Snd.cash()}
 else if(by&&by.dfb)by.kills++;
 dfFeed(kn?`${kn} 💥 ${v===p?'TY':v.name}`:`${v===p?'TY':v.name} havaroval`);
 if(v===p){DF.deaths++;DF.streak=0;dfBoom(p.x,p.y,p.z,1.5);if(DF.mis&&DF.deaths>=DF.lives){floatMsg('☠ MISE NESPLNĚNA',2);setTimeout(()=>dfEnd(0),50);return}floatMsg('☠ SESTŘELIL TĚ '+(kn||'NĚKDO')+'!'+(DF.mis?' ŽIVOTY: '+(DF.lives-DF.deaths):' NOVÉ LETADLO…'),2);
  const a=Math.random()*6.28;p.x+=Math.cos(a)*rr(1500,3000);p.y+=Math.sin(a)*rr(1500,3000);p.z=1000;p.pitch=0;p.roll=0;p.spd=PLANES[p.air].cruise;DF.hp=DF.maxhp;DF.inv=3;FLY.cam=null;return}
 v.deaths++;v.fall=2.2;v.tg=null;if(v.boss)floatMsg('🎤💥 DOKTOR RAP PADÁ! MIKROFON MÁ V PŮLCE!',2.5);if(DF.mis&&DF.bots.every(b=>b.dead||b.fall)){DF.won=1;setTimeout(()=>dfEnd(0),2400)}}

function dfFeed(t){DF.feed.unshift({t,ti:5});if(DF.feed.length>5)DF.feed.pop()}

/* per-frame (called at end of flyPhys) */
function dfTick(w,dt){if(!DF.on)return;const p=w.player;if(!FLY.on||!p||!p.air){dfEnd(1);return}
 DF.t-=dt;DF.inv=Math.max(0,DF.inv-dt);if(DF.t<=0){dfEnd(0);return}
 for(const b of DF.bots)dfBot(w,b,dt);
 if(DF.mis&&DF.mis.boss){DF.tauntT-=dt;if(DF.tauntT<=0){DF.tauntT=rr(11,16);const B=DF.bots.find(b=>b.boss);if(B&&!B.dead&&!B.fall)floatMsg(DFTAUNT[Math.random()*DFTAUNT.length|0],2.2)}}
 // aim assist for player's guns
 for(const s of FLY.shots){if(s.o||s.aa||(s.k!=='m'&&s.k!=='c'))continue;s.aa=1;const v=Math.hypot(s.vx,s.vy,s.vz);let best=null,bs=.975;for(const b of DF.bots){if(b.dead||b.fall)continue;const dx=b.x-s.x,dy=b.y-s.y,dz=b.z-s.z,d=Math.hypot(dx,dy,dz);if(d>2600)continue;const k=(dx*s.vx+dy*s.vy+dz*s.vz)/(d*v);if(k>bs){bs=k;best=b}}
  if(best){const d=Math.hypot(best.x-s.x,best.y-s.y,best.z-s.z),lt=d/v,lx=best.x+best.vx*lt-s.x,ly=best.y+best.vy*lt-s.y,lz=best.z+best.vz*lt-s.z,L=Math.hypot(lx,ly,lz)||1,sp=.012;s.vx=(lx/L+(Math.random()-.5)*sp)*v;s.vy=(ly/L+(Math.random()-.5)*sp)*v;s.vz=(lz/L+(Math.random()-.5)*sp)*v}}
 for(const f of DF.feed)f.ti-=dt;DF.feed=DF.feed.filter(f=>f.ti>0);
 dfRender(w)}

function dfRender(w){const p=w.player,cam=R3.cam;const V=dfRender.v||(dfRender.v=new THREE.Vector3());
 for(const b of DF.bots){const g=b.mesh;if(!g)continue;if(b.boss&&!(DF.uiT>1))g.traverse(o=>{if(o.isMesh&&o.material&&!o.material.userData.dfT&&o.material.color&&!o.material.transparent){const m=o.material.clone();m.userData.dfT=1;const L=m.color.r*.3+m.color.g*.55+m.color.b*.15;m.color.setRGB(.12+L*.35,.02+L*.08,.2+L*.45);if(m.emissive)m.emissive.setRGB(.05,0,.09);o.material=m}});if(b.dead){b.tag.style.display='none';continue}g.position.set(b.x,b.z,b.y);g.rotation.order='YZX';g.rotation.set(b.roll,-b.a,b.pitch);const U=g.userData;if(U.prop)U.prop.rotation.x+=.6;
  const d=Math.hypot(b.x-p.x,b.y-p.y,b.z-p.z);if(cam&&!b.fall){V.set(b.x,b.z+TERR.h(b.x,b.y)+PLANES[b.type].len*.4,b.y).project(cam);let vx=V.x,vy=V.y,off=false;if(V.z>1){vx=-vx;vy=-vy;off=true}if(Math.abs(vx)>.9||Math.abs(vy)>.86){const m=Math.max(Math.abs(vx)/.9,Math.abs(vy)/.86)||1;vx/=m;vy/=m;off=true}const t=b.tag;t.style.display='block';t.classList.toggle('off',off);t.style.left=((vx+1)/2*VW)+'px';t.style.top=((1-vy)/2*VH)+'px';const hb=t.querySelector('i b');hb.style.width=Math.max(0,b.hp/b.maxhp*100)+'%';const dm=t.querySelector('u');if(dm)dm.textContent=Math.round(d*.1)+' m';t.style.opacity=d>5000?.75:1;continue}
  b.tag.style.display='none'}
 DF.uiT=(DF.uiT||0)-1;if(DF.uiT>0)return;DF.uiT=6;
 const s=Math.max(0,Math.ceil(DF.t)),h=$('dfHud');h.innerHTML=`<b>⏱ ${s/60|0}:${String(s%60).padStart(2,'0')}</b><span>💥 ${DF.kills}</span><span>☠ ${DF.deaths}</span>${DF.mis?'<span>❤ '+Math.max(0,DF.lives-DF.deaths)+'</span><span>🎯 '+DF.bots.filter(b=>!b.dead&&!b.fall).length+'</span>':''}<span style="color:#7bd34a">+${DF.cash.toLocaleString('cs-CZ')} Kč</span><div class="hp"><i style="width:${Math.max(0,DF.hp/DF.maxhp*100)}%"></i></div>${DF.inv>0?'<span>🛡</span>':''}`;
 const L=DF.bots.map(b=>({n:b.name,k:b.kills,c:b.col})).concat([{n:'TY',k:DF.kills,me:1}]).sort((a,b)=>b.k-a.k).slice(0,6);
 $('dfLb').innerHTML=L.map((r,i)=>`<div class="${r.me?'me':''}" style="${r.me?'':'color:'+r.c}">${i+1}. ${r.n} — ${r.k}</div>`).join('');
 $('dfFeed').innerHTML=DF.feed.map(f=>`<div>${f.t}</div>`).join('')}

/* minimap: called after restore, in screen space */
function dfMini(g,p,k,W){if(!DF.on)return;for(const b of DF.bots){if(b.dead)continue;let dx=(b.x-p.x)*MS*k,dy=(b.y-p.y)*MS*k;const o=Math.abs(dx)>W/2-7||Math.abs(dy)>W/2-7;if(o){const sc=(W/2-8)/Math.max(Math.abs(dx),Math.abs(dy));dx*=sc;dy*=sc}
 g.save();g.translate(W/2+dx,W/2+dy);g.rotate(b.a);g.fillStyle=b.col;g.strokeStyle='#000';g.lineWidth=1.5;g.beginPath();g.moveTo(7,0);g.lineTo(-5,-5);g.lineTo(-3,0);g.lineTo(-5,5);g.closePath();g.fill();g.stroke();g.restore()}}

setTimeout(dfUI,0);
