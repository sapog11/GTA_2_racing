/* ---------------- ONLINE VERSUS (1v1 / 2v2, driver + gunner) ----------------
   Rooms live in online/lobby/<rid> with type:'vs'. Live state rides in online/players/<uid>
   (extra fields rid/tm/role/hp/ga/hit/fx). Damage is shooter-authoritative: each shooter
   publishes a cumulative damage counter per target, the target applies the delta. */
const VS={rooms:{},rid:null,room:null,lis:0,open:false,dmg:{},seen:{},lastFx:{},fxN:0,fx:null,raw:new Map(),spw:null,starting:0};
const VS_THR=50,VS_HPX=4,VS_SEATS=['t0d','t0g','t1d','t1g'],VS_TN=['ČERVENÍ','MODŘÍ'],VS_TC=['#ff3a52','#2e8bff'];
function vsMe(){return NET.user&&NET.user.uid}
function vsNm(){return((NET.user&&NET.user.displayName)||'Hráč').split(' ')[0].slice(0,14)}
function vsEsc(s){return String(s||'').replace(/[<>&"]/g,c=>({'<':'&lt;','>':'&gt;','&':'&amp;','"':'&quot;'}[c]))}
function vsListen(){if(VS.lis||!NET.db)return;VS.lis=1;NET.db.ref('online/lobby').on('value',s=>{const v=s.val()||{},now=Date.now();VS.rooms={};
  for(const id in v){const L=v[id];if(!L||L.type!=='vs')continue;if(L.state==='open'&&now-(L.ts||now)>1800000)continue;VS.rooms[id]=L}
  if(VS.rid){VS.room=VS.rooms[VS.rid]||null;if(!VS.room||!(VS.room.members||{})[vsMe()]){const was=VS.rid;VS.rid=null;VS.room=null;if(G.vs&&G.vs.rid===was&&!G.vs.over)vsOver(null,'Místnost byla zrušena')}}
  else for(const id in VS.rooms)if((VS.rooms[id].members||{})[vsMe()]&&VS.rooms[id].state!=='end'){VS.rid=id;VS.room=VS.rooms[id]}
  vsDraw();vsSync()})}
/* ---- lobby actions ---- */
function vsCreate(){const u=NET.user,ref=NET.db.ref('online/lobby').push();VS.rid=ref.key;
  ref.set({type:'vs',host:u.uid,hn:vsNm(),state:'open',win:5,ts:firebase.database.ServerValue.TIMESTAMP,members:{[u.uid]:{n:vsNm(),car:SAVE.car,seat:'t0d'}}});ref.onDisconnect().remove();toast('⚔ Místnost vytvořena — čekej na soupeře')}
function vsJoin(id){const u=NET.user;NET.db.ref('online/lobby/'+id+'/members').transaction(m=>{m=m||{};if(m[u.uid])return m;const used=Object.values(m).map(x=>x.seat);const s=['t1d','t0g','t1g','t0d'].find(x=>!used.includes(x));if(!s)return;m[u.uid]={n:vsNm(),car:SAVE.car,seat:s};return m})
  .then(r=>{if(r.committed){VS.rid=id;NET.db.ref('online/lobby/'+id+'/members/'+u.uid).onDisconnect().remove();toast('✔ Jsi v místnosti')}else toast('Místnost je plná')})}
function vsSeat(s){const u=NET.user;if(!VS.rid)return;NET.db.ref('online/lobby/'+VS.rid+'/members').transaction(m=>{m=m||{};if(Object.values(m).some(x=>x.seat===s))return;if(!m[u.uid])return;m[u.uid].seat=s;m[u.uid].car=SAVE.car;return m})}
function vsLeave(){if(!VS.rid)return;const id=VS.rid,me=vsMe();if(VS.room&&VS.room.host===me)NET.db.ref('online/lobby/'+id).remove();else NET.db.ref('online/lobby/'+id+'/members/'+me).remove();VS.rid=null;VS.room=null;vsDraw()}
function vsReady(L){const s=Object.values((L||{}).members||{}).map(x=>x.seat);return s.includes('t0d')&&s.includes('t1d')}
function vsGo(){const L=VS.room;if(!L||L.host!==vsMe()||!vsReady(L))return;NET.db.ref('online/lobby/'+VS.rid).update({state:'run',startAt:Date.now()+4000,score:{a:0,b:0},winT:null})}
/* ---- UI ---- */
function vsBtn(){let b=document.getElementById('vsBtn');if(!b){b=document.createElement('button');b.id='vsBtn';b.innerHTML='⚔ VERSUS<small>1v1 • 2v2</small>';b.onclick=e=>{e.stopPropagation();Snd.click&&Snd.click();VS.open=!VS.open;vsDraw()};document.body.appendChild(b)}return b}
function vsPanel(){let p=document.getElementById('vsPanel');if(!p){p=document.createElement('div');p.id='vsPanel';p.addEventListener('pointerdown',e=>e.stopPropagation());p.addEventListener('touchstart',e=>e.stopPropagation(),{passive:true});document.body.appendChild(p)}return p}
const VS_RULES=`<ul class="vsr"><li>💥 <b>Náraz zraňuje jen od ${VS_THR} km/h</b> — chceš ublížit? Rozjeď se!</li><li>🔫 Střílej po soupeřích (kulomet, rakety, granáty)</li><li>❤ Zdraví ×${VS_HPX} • 🔄 respawn za 3 s</li><li>🚗+🔫 Ve dvou: jeden řídí, druhý střílí ze stejného auta. Sám řídíš i střílíš.</li><li>🏆 Vyhrává tým, který první zničí soupeře tolikrát, kolik je cíl</li></ul>`;
function vsDraw(){const b=vsBtn(),show=NET.on&&G.mode==='roam'&&!G.vs&&!G.coop&&!G.zombie;b.classList.toggle('on',!!show);b.classList.toggle('hot',!!VS.rid);
  const p=vsPanel();if(!VS.open||!show){p.classList.remove('on');return}p.classList.add('on');const me=vsMe();
  if(VS.rid&&VS.room){const L=VS.room,M=L.members||{},host=L.host===me,who=s=>{const u=Object.keys(M).find(k=>M[k].seat===s);return u?{u,n:M[u].n}:null};
    let h=`<div class="vsh"><b>⚔ MÍSTNOST ${vsEsc(L.hn)}</b><button class="vsx" id="vsClose">✖</button></div><div class="vst">`;
    for(const t of[0,1]){h+=`<div class="vsc" style="border-color:${VS_TC[t]}"><i style="background:${VS_TC[t]}">${VS_TN[t]}</i>`;for(const r of['d','g']){const s='t'+t+r,o=who(s);h+=`<div class="vss"><span>${r==='d'?'🚗 ŘIDIČ':'🔫 STŘELEC'}</span>${o?`<em${o.u===me?' class="me"':''}>${vsEsc(o.n)}</em>`:`<button data-seat="${s}">SEDNOUT</button>`}</div>`}h+='</div>'}
    h+=`</div>${VS_RULES}<div class="vsf">`;if(host){h+=`<span>Cíl: ${[3,5,10].map(k=>`<button class="vsw${(L.win||5)===k?' sel':''}" data-win="${k}">${k}</button>`).join('')}</span><button id="vsStart" ${vsReady(L)?'':'disabled'}>▶ START</button>`}else h+=`<span>Cíl: ${L.win||5} zničení • čeká se na start hostitele…</span>`;
    h+=`<button class="vsl" id="vsLeave">ODEJÍT</button></div>${vsReady(L)?'':'<p class="vsn">Každý tým potřebuje řidiče.</p>'}`;p.innerHTML=h;
    p.querySelectorAll('[data-seat]').forEach(e=>e.onclick=()=>vsSeat(e.dataset.seat));p.querySelectorAll('[data-win]').forEach(e=>e.onclick=()=>NET.db.ref('online/lobby/'+VS.rid+'/win').set(+e.dataset.win));
    if(document.getElementById('vsStart'))document.getElementById('vsStart').onclick=vsGo;document.getElementById('vsLeave').onclick=vsLeave}
  else{const R=Object.entries(VS.rooms).filter(([,L])=>L.state==='open');let h=`<div class="vsh"><b>⚔ VERSUS</b><button class="vsx" id="vsClose">✖</button></div>${VS_RULES}<button id="vsNew" class="vsbig">➕ VYTVOŘIT MÍSTNOST</button>`;
    h+=R.length?R.map(([id,L])=>`<div class="vsrow"><span><b>${vsEsc(L.hn)}</b> • ${Object.keys(L.members||{}).length}/4 • cíl ${L.win||5}</span><button data-join="${id}">PŘIDAT SE ▶</button></div>`).join(''):'<p class="vsn">Zatím žádná místnost. Vytvoř ji a pošli kamarádovi odkaz na hru.</p>';
    h+=`<div class="vsh2">🏁 ZÁVOD S OSTATNÍMI</div><button id="vsRace" class="vsbig alt">🏁 ZALOŽIT ZÁVOD MĚSTEM</button><p class="vsn">Kdo dorazí první, bere nejvíc. Ostatní online hráči se můžou přidat 20 s. Totéž funguje s misemi — najeď na kruh mise a spoluhráči se přidají (nepřátelé jsou silnější).</p>`;
    p.innerHTML=h;document.getElementById('vsNew').onclick=vsCreate;p.querySelectorAll('[data-join]').forEach(e=>e.onclick=()=>vsJoin(e.dataset.join));
    document.getElementById('vsRace').onclick=()=>{const RL=LEVELS.filter(L=>L.type==='race');if(!RL.length)return;VS.open=false;vsDraw();enterMission(RL[(Math.random()*RL.length)|0])}}
  document.getElementById('vsClose').onclick=()=>{VS.open=false;vsDraw()}}
/* ---- match lifecycle ---- */
function vsSync(){const L=VS.room;if(!L)return;
  if(L.state==='run'&&!G.vs&&!VS.starting&&(L.members||{})[vsMe()]){VS.starting=1;VS.open=false;vsDraw();vsRules(Math.max(0,L.startAt-Date.now()));setTimeout(()=>{VS.starting=0;if(VS.room&&VS.room.state==='run')vsStart()},Math.max(0,L.startAt-Date.now()))}
  if(G.vs&&!G.vs.over&&L.state==='run'){const sc=L.score||{};G.vs.score=[sc.a||0,sc.b||0];
    if(L.host===vsMe()){const S=Object.values(L.members||{}).map(x=>x.seat);let wt=null;if(G.vs.score[0]>=(L.win||5))wt=0;else if(G.vs.score[1]>=(L.win||5))wt=1;else if(G.vs.t>5&&!S.includes('t0d'))wt=1;else if(G.vs.t>5&&!S.includes('t1d'))wt=0;
      if(wt!==null)NET.db.ref('online/lobby/'+VS.rid).update({state:'end',winT:wt})}}
  if(G.vs&&!G.vs.over&&L.state==='end')vsOver(L.winT,null)}
function vsSpawns(){if(VS.spw)return VS.spw;const A={x:HOME.x,y:HOME.y,a:HOME.a};let best=null,bd=1e9;
  for(const E of RG.edges){if(E.w<1.6||E.pts.length<3)continue;const i=E.pts.length>>1,m=E.pts[i],s=Math.abs(Math.hypot(m.x-A.x,m.y-A.y)-2300);if(s<bd){bd=s;best=[E,i]}}
  if(!best)return VS.spw=[A,{x:A.x+600,y:A.y,a:Math.PI}];const[E,i]=best,m=E.pts[i],n=E.pts[i+1],o=E.pts[i-1];return VS.spw=[A,{x:m.x,y:m.y,a:Math.atan2(n.y-o.y,n.x-o.x)}]}
function vsStart(){const L=VS.room,me=vsMe();if(!L||!(L.members||{})[me])return;const M=L.members,seat=M[me].seat,team=+seat[1],role=seat[2]==='d'?'drv':'gun',drv=Object.keys(M).find(u=>M[u].seat==='t'+team+'d');
  const sp=vsSpawns()[team];G.vsKeep=1;startRoam(sp);G.vsKeep=0;G.online=true;const w=G.world;let p=w.player;w.civMax=isTouch?16:20;
  G.vs={rid:VS.rid,team,role,drv,score:[0,0],win:L.win||5,dead:0,inv:3,t:0,sp,kills:0,deaths:0,lastBy:null,ramCD:0,over:false,hint:0};
  if(role==='drv'){p.maxhp=p.hp=Math.round(p.maxhp*VS_HPX);if(p.maxArm)p.arm=p.maxArm=Math.round(p.maxArm*2)}
  else{const st=CARS.find(c=>c.id===(M[drv]||{}).car)||CARS[0];w.cars.splice(w.cars.indexOf(p),1);p=makeCar(Object.assign({},st),sp.x,sp.y,sp.a,'player');p.frozen=true;p.maxhp=p.hp=Math.round(p.maxhp*VS_HPX);w.player=p;w.cars.push(p);w.cam={x:p.x,y:p.y}}
  VS.dmg={};VS.seen={};VS.lastFx={};VS.fx=null;document.body.classList.toggle('vsgun',role==='gun');RS.nitro=1;
  for(const[id,o]of NET.others){const i=w.cars.indexOf(o);if(i>=0)w.cars.splice(i,1);NET.others.delete(id)}
  toast(role==='drv'?'⚔ ŘÍDÍŠ'+(Object.values(M).some(x=>x.seat==='t'+team+'g')?' — kamarád střílí':' A STŘÍLÍŠ'):'⚔ STŘÍLÍŠ — dotkni se obrazovky a miř');AN.ev&&AN.ev('vs_start',{role})}
function vsRules(ms){let o=document.getElementById('vsRul');if(!o){o=document.createElement('div');o.id='vsRul';document.body.appendChild(o)}
  o.innerHTML=`<b>⚔ VERSUS</b>${VS_RULES}<i id="vsCnt"></i>`;o.classList.add('on');o.classList.remove('end');const t0=Date.now(),tick=()=>{const l=Math.ceil((ms-(Date.now()-t0))/1000);const c=document.getElementById('vsCnt');if(c)c.textContent=l>0?'Start za '+l+' s':'JEĎ!';if(Date.now()-t0<ms+2500)setTimeout(tick,250);else o.classList.remove('on')};tick()}
function vsOver(wt,why){const V=G.vs;if(!V||V.over)return;V.over=true;document.body.classList.remove('vsgun');const win=wt===V.team,cash=why?0:(win?2500:800)+V.kills*300;if(cash){SAVE.cash+=cash;save()}
  let o=document.getElementById('vsRul');if(!o){o=document.createElement('div');o.id='vsRul';document.body.appendChild(o)}
  o.innerHTML=why?`<b>⚔ KONEC</b><p>${vsEsc(why)}</p><button id="vsBack">ZPĚT ONLINE</button>`:`<b style="color:${win?'#9dff00':'#ff5a6a'}">${win?'🏆 VÍTĚZSTVÍ!':'💀 PROHRA'}</b><p>${VS_TN[0]} ${V.score[0]} : ${V.score[1]} ${VS_TN[1]}</p><p>Tvoje zničení: ${V.kills} • smrti: ${V.deaths}</p><p class="vsc2">+${cash.toLocaleString('cs-CZ')} Kč</p><button id="vsBack">ZPĚT ONLINE</button>`;
  o.classList.add('on','end');if(win)Snd.pb&&Snd.pb();document.getElementById('vsBack').onclick=()=>{o.classList.remove('on');vsBackOnline()};
  if(VS.room&&VS.room.host===vsMe()&&VS.rid){const id=VS.rid;setTimeout(()=>NET.db.ref('online/lobby/'+id).remove(),8000)}}
function vsBackOnline(){const rid=VS.rid;if(rid&&VS.room&&VS.room.host!==vsMe())NET.db.ref('online/lobby/'+rid+'/members/'+vsMe()).remove();VS.rid=null;VS.room=null;G.vs=null;VS.lis=0;document.body.classList.remove('vsgun');if(NET.user){NET.on=true;startOnline()}else startRoam(HOME)}
/* ---- per-frame ---- */
function vsHit(c,d){if(!(d>0))return;VS.dmg[c.netId]=(VS.dmg[c.netId]||0)+d;c.hitT=.12;if(!VS.hm||G.world.t-VS.hm>.25){VS.hm=G.world.t;Snd.ping&&Snd.ping(.05)}}
function vsFx(x,y){if(G.vs)VS.fx=[Math.round(x),Math.round(y),++VS.fxN]}
function vsPost(w,p){const V=G.vs;if(!V)return{};const h={};for(const k in VS.dmg)h[k]=Math.round(VS.dmg[k]);return{rid:V.rid,tm:V.team,role:V.role,hp:Math.max(0,Math.round(p.hp)),mhp:Math.round(p.maxhp),ga:+(RS.ga!==undefined?RS.ga:p.a).toFixed(2),hit:h,fx:VS.fx||0,dead:V.dead>0?1:0}}
function vsSkip(id,d){if(G.vs){if(d.rid!==G.vs.rid||d.role==='gun')return true;if(G.vs.role==='gun'&&id===G.vs.drv)return true;return false}return!!d.rid}
function vsNet(id,d){VS.raw.set(id,d);const V=G.vs,w=G.world;if(!V||d.rid!==V.rid||!w)return;const p=w.player,me=vsMe();
  if(V.role==='drv'&&d.hit&&d.tm!==V.team){const cum=d.hit[me]||0,prev=VS.seen[id]||0;VS.seen[id]=Math.max(prev,cum);const dl=cum-prev;if(dl>0&&!V.dead&&V.inv<=0){hurt(p,dl);p.hitT=.15;V.lastBy={id,n:d.n,t:w.t};shake(Math.min(6,dl/8))}}
  if(d.fx&&d.fx[2]!==VS.lastFx[id]){const had=VS.lastFx[id]!==undefined;VS.lastFx[id]=d.fx[2];if(had)explode(w,d.fx[0],d.fx[1])}
  const o=NET.others.get(id);if(o){o.vsTeam=d.tm;o.netGa=d.ga;o.netId=id;o.vsDead=d.dead}}
function vsCarOf(team){const V=G.vs,w=G.world;if(team===V.team)return w.player;for(const o of NET.others.values())if(o.vsTeam===team)return o;return null}
function vsTick(w,p,dt){const V=G.vs;if(!V)return;V.t+=dt;V.inv=Math.max(0,V.inv-dt);V.ramCD=Math.max(0,V.ramCD-dt);const me=vsMe();
  for(const[id,o]of NET.others){const d=VS.raw.get(id);if(d){o.vsTeam=d.tm;o.netId=id}}
  if(V.role==='gun'){const d=VS.raw.get(V.drv);if(d&&d.rid===V.rid){const k=Math.min(1,dt*9);p.x+=(d.x-p.x)*k;p.y+=(d.y-p.y)*k;p.a+=wrapA(d.a-p.a)*k;p.v=d.v||0;p.vx=Math.cos(p.a)*p.v;p.vy=Math.sin(p.a)*p.v;p.hp=d.hp;p.maxhp=d.mhp||p.maxhp;if(Math.hypot(d.x-p.x,d.y-p.y)>600){p.x=d.x;p.y=d.y}}p.frozen=true}
  else{if(p.hp<=0&&!V.dead){V.dead=3;V.deaths++;explode(w,p.x,p.y);p.frozen=true;p.vx=p.vy=p.v=0;const by=V.lastBy&&w.t-V.lastBy.t<8?V.lastBy:null;
      NET.db.ref('online/lobby/'+V.rid+'/score/'+(V.team?'a':'b')).transaction(x=>(x||0)+1);NET.db.ref('online/lobby/'+V.rid+'/kf').set({k:by?by.n:'',v:vsNm(),kt:1-V.team,t:Date.now()});floatMsg(by?'💀 ZNIČIL TĚ '+by.n.toUpperCase():'💀 ZNIČEN',2.5)}
    if(V.dead){V.dead-=dt;p.frozen=true;if(V.dead<=0){V.dead=0;const s=V.sp;p.x=s.x;p.y=s.y;p.a=s.a;p.vx=p.vy=p.v=0;p.hp=p.maxhp;if(p.maxArm)p.arm=p.maxArm;p.frozen=false;p.wreck=0;V.inv=2.5;w.cam={x:p.x,y:p.y};toast('🔄 ZPĚT VE HŘE')}}
    // ramming enemy cars: only hurts above VS_THR km/h closing speed
    for(const o of NET.others.values()){if(o.vsTeam===undefined||o.vsTeam===V.team||o.vsDead||V.dead)continue;const dx=o.x-p.x,dy=o.y-p.y,d=Math.hypot(dx,dy),r=(p.L+o.L)*.3;if(d>=r||d<.01)continue;const nx=dx/d,ny=dy/d;p.x-=nx*(r-d);p.y-=ny*(r-d);
      const ovx=Math.cos(o.a)*(o.v||0),ovy=Math.sin(o.a)*(o.v||0),vn=(ovx-p.vx)*nx+(ovy-p.vy)*ny;if(vn>=0)continue;p.vx+=vn*nx*1.1;p.vy+=vn*ny*1.1;p.v*=.8;const kmh=-vn*.42;
      if(V.ramCD>0)continue;V.ramCD=.5;sparks(w,p.x+nx*r*.5,p.y+ny*r*.5,10);Snd.crash&&Snd.crash(Math.min(1,-vn/500));
      if(kmh>=VS_THR){const ps=Math.hypot(p.vx,p.vy),os=Math.abs(o.v||0),sh=os/(ps+os+1);const dmg=(kmh-VS_THR+12)*1.5*(.35+sh*1.3);if(V.inv<=0){hurt(p,dmg);V.lastBy={id:o.netId,n:o.netName,t:w.t}}shake(Math.min(10,kmh/12));floatMsg('💥 NÁRAZ '+Math.round(kmh)+' km/h',.9)}
      else if(V.hint<=0){V.hint=4;floatMsg('Náraz pod '+VS_THR+' km/h — bez poškození',1.2)}}
    V.hint=Math.max(0,V.hint-dt)}
  // gunner shots shown as tracers from the car they ride in
  for(const[id,d]of VS.raw){if(id===me||d.rid!==V.rid||d.role!=='gun'||!d.sh||Date.now()-(d.ts||0)>4000)continue;const c=vsCarOf(d.tm);if(!c||Math.random()>dt*14)continue;const a=d.ga||c.a,ca=Math.cos(a),sa=Math.sin(a);w.bullets.push({x:c.x+ca*c.L*.3,y:c.y+sa*c.L*.3,vx:ca*950+(c.vx||0),vy:sa*950+(c.vy||0),life:.45,dmg:0,net:1})}
  // HUD
  $('hMainL').textContent='SKÓRE';$('hMain').innerHTML=`<span style="color:${VS_TC[0]}">${V.score[0]}</span> : <span style="color:${VS_TC[1]}">${V.score[1]}</span>`;
  $('obj').textContent=V.dead?'💀 Respawn za '+Math.ceil(V.dead)+' s':`⚔ VERSUS • ${V.role==='drv'?'ŘIDIČ':'STŘELEC'} • ${VS_TN[V.team]} • cíl ${V.win} • náraz bolí od ${VS_THR} km/h`;
  const kf=VS.room&&VS.room.kf;if(kf&&kf.t!==V.kfT){V.kfT=kf.t;if(kf.v!==vsNm()){if(kf.k===vsNm()){V.kills++;floatMsg('🎯 ZNIČIL JSI '+kf.v.toUpperCase(),2)}else toast('💀 '+(kf.k?kf.k+' → ':'')+kf.v)}}
  if(p.hp<=0&&V.role==='gun')$('obj').textContent='💀 Tvůj řidič je zničen — respawn…'}
/* gunner: touch anywhere on the scene to aim + fire */
(function(){const set=(t,on)=>{if(!G.vs||G.vs.role!=='gun')return;ZG.mx=t.clientX;ZG.my=t.clientY;ZG.mT=performance.now();ZG.mfire=on;G.keys.mf=on};
  addEventListener('touchstart',e=>{if(!G.vs||G.vs.role!=='gun'||e.target.tagName!=='CANVAS')return;set(e.touches[e.touches.length-1],true)},{passive:true});
  addEventListener('touchmove',e=>{if(!G.vs||G.vs.role!=='gun')return;for(const t of e.touches)if(t.target.tagName==='CANVAS'){set(t,true);break}},{passive:true});
  addEventListener('touchend',e=>{if(!G.vs||G.vs.role!=='gun')return;let any=false;for(const t of e.touches)if(t.target.tagName==='CANVAS')any=true;if(!any){ZG.mfire=false;G.keys.mf=false}},{passive:true})})();
setInterval(()=>{if(typeof NET==='undefined')return;if(NET.on&&!VS.lis)vsListen();if(G.vs&&!G.vs.over&&G.mode!=='roam'){const rid=VS.rid;G.vs=null;document.body.classList.remove('vsgun');if(rid){if(VS.room&&VS.room.host===vsMe())NET.db.ref('online/lobby/'+rid).remove();else NET.db.ref('online/lobby/'+rid+'/members/'+vsMe()).remove()}VS.rid=null;VS.room=null}vsDraw()},1000);
(function(){const s=document.createElement('style');s.textContent=`
#vsBtn{position:fixed;left:max(12px,env(safe-area-inset-left));bottom:calc(max(14px,env(safe-area-inset-bottom)) + 360px);z-index:31;display:none;flex-direction:column;align-items:center;padding:8px 14px;border-radius:14px;border:2px solid #fff;background:linear-gradient(135deg,#e01b3c,#2e6bff);color:#fff;font:400 20px Bangers,sans-serif;letter-spacing:1.5px;box-shadow:0 4px 18px rgba(0,0,0,.5);cursor:pointer}
#vsBtn small{font:600 10px Oswald,sans-serif;opacity:.9;letter-spacing:.5px}#vsBtn.on{display:flex}#vsBtn.hot{animation:vsPulse 1.2s infinite}@keyframes vsPulse{50%{box-shadow:0 0 0 6px rgba(255,204,26,.6)}}
#vsPanel{position:fixed;left:50%;top:50%;transform:translate(-50%,-50%);z-index:60;display:none;width:min(560px,94vw);max-height:86vh;overflow:auto;padding:14px 16px;border-radius:16px;background:rgba(14,16,24,.96);border:2px solid #ffcc1a;color:#eef;font-family:Oswald,sans-serif;box-shadow:0 10px 40px rgba(0,0,0,.7)}
#vsPanel.on{display:block}.vsh{display:flex;justify-content:space-between;align-items:center}.vsh b{font:400 28px Bangers;letter-spacing:1.5px;color:#ffcc1a}.vsh2{font:400 22px Bangers;letter-spacing:1px;color:#9dff00;margin-top:14px}
.vsx{border:0;background:rgba(255,255,255,.12);color:#fff;border-radius:10px;padding:6px 10px;font:700 16px Oswald}.vsr{margin:8px 0;padding-left:18px;font-size:14px;line-height:1.45;color:#ccd}.vsr b{color:#ffcc1a}
.vsbig{width:100%;margin:6px 0;padding:12px;border:0;border-radius:12px;background:#ffcc1a;color:#111;font:400 22px Bangers;letter-spacing:1px;cursor:pointer}.vsbig.alt{background:#9dff00}
.vsrow{display:flex;justify-content:space-between;align-items:center;gap:8px;padding:8px 10px;margin:6px 0;border-radius:10px;background:rgba(255,255,255,.07)}.vsrow button,.vss button,.vsf button{border:0;border-radius:9px;padding:6px 12px;background:#ffcc1a;color:#111;font:700 14px Oswald;cursor:pointer}
.vst{display:flex;gap:10px;margin:8px 0}.vsc{flex:1;border:2px solid;border-radius:12px;padding:6px 8px;background:rgba(255,255,255,.04)}.vsc i{display:block;font:400 20px Bangers;letter-spacing:1px;font-style:normal;text-align:center;border-radius:8px;color:#fff;margin-bottom:4px}
.vss{display:flex;justify-content:space-between;align-items:center;padding:5px 0;font-size:14px}.vss em{font-style:normal;font-weight:700}.vss em.me{color:#9dff00}
.vsf{display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:space-between}.vsf .vsw{background:rgba(255,255,255,.15);color:#fff;margin-left:4px}.vsf .vsw.sel{background:#ffcc1a;color:#111}.vsf #vsStart{background:#9dff00;font-size:18px}.vsf #vsStart:disabled{opacity:.4}.vsf .vsl{background:rgba(255,255,255,.15);color:#fff}.vsn{font-size:13px;color:#99a;margin:6px 0}
#vsRul{position:fixed;left:50%;top:50%;transform:translate(-50%,-50%);z-index:61;display:none;width:min(520px,92vw);padding:16px 18px;border-radius:16px;background:rgba(10,12,20,.94);border:3px solid #ffcc1a;color:#eef;font-family:Oswald,sans-serif;text-align:center;box-shadow:0 10px 40px rgba(0,0,0,.7)}
#vsRul.on{display:block;pointer-events:none}#vsRul.on.end{pointer-events:auto}#vsRul>b{font:400 40px Bangers;letter-spacing:2px;color:#ffcc1a}#vsRul .vsr{text-align:left}#vsRul i{display:block;font:400 30px Bangers;color:#9dff00;font-style:normal;margin-top:6px}#vsRul p{margin:6px 0;font-size:17px}#vsRul .vsc2{font:400 30px Bangers;color:#ffcc1a}
#vsRul button{margin-top:8px;border:0;border-radius:12px;padding:10px 20px;background:#ffcc1a;color:#111;font:400 22px Bangers;letter-spacing:1px;cursor:pointer}
body.vsgun #kL,body.vsgun #kR,body.vsgun #kU,body.vsgun #kD,body.vsgun #keyB,body.vsgun #apB{display:none!important}`;document.head.appendChild(s)})();
