/* Letecké mise II – 5 misí navržených přímo pro letadlo: prstence, nízký průlet pod mosty, bombardování, lov uprchlíka, noční přepad.
   Ovládání je stejné jako při letu (nic nového). Menu: ⚔ BOJ / MISE → LETECKÉ MISE. */
const AM={on:false,id:null,t:0,rings:[],ri:0,tg:[],car:null,mk:null,cash:0,hit:0};
const AIRM=[
 {id:'prstence',ic:'🌀',n:'Prstence nad Labem',d:'Proleť 9 prstenci nad městem. Neomezené zatáčky, žádné střelby – čistý pilotní kumšt.',kind:'ring',h:[300,380],r:230,t:170,rew:22000,tiles:'zavod',cnt:9},
 {id:'podmosty',ic:'🌉',n:'Pod mosty',d:'Nízký průlet prstenci těsně nad zemí, podél mostů. Zpomal a drž nos dole!',kind:'ring',h:[55,85],r:170,t:150,rew:30000,tiles:'mosty',cnt:8},
 {id:'bomby',ic:'💣',n:'Kájovy sklady',d:'Gang schoval 6 aut po městě. Najdi je podle šipky a zničí je bombami, raketami nebo palbou.',kind:'bomb',cnt:6,t:210,rew:35000},
 {id:'uprchlik',ic:'🏎',n:'Uprchlík',d:'Gangster v rychlém autě ujíždí po ulicích. Dohoň ho ze vzduchu a znič dřív, než zmizí.',kind:'chase',t:120,rew:28000},
 {id:'noc',ic:'🌙',n:'Noční přepad',d:'Osm dronů gangu krouží nad Ústím. Sestřel je všechny!',kind:'df',rew:42000}];
if(typeof DFMIS!=='undefined')DFMIS.push({id:'noc',n:'Noční přepad',ic:'🌙',d:'',t:5,rew:42000,lives:3,hide:1,bots:[['sport','Dron 1'],['sport','Dron 2'],['sport','Dron 3'],['jet','Dron 4'],['jet','Dron 5'],['sport','Dron 6'],['jet','Dron 7'],['su7','Dron-vůdce']]});
{const s=document.createElement('style');s.textContent=`#amHud{position:fixed;left:50%;transform:translateX(-50%);top:calc(max(8px,env(safe-area-inset-top)) + 100px);z-index:16;display:none;gap:10px;align-items:center;background:rgba(6,20,40,.78);border:1px solid rgba(120,200,255,.6);border-radius:10px;padding:5px 12px;color:#fff;font:15px Oswald,sans-serif;white-space:nowrap;pointer-events:none}body.am #amHud{display:flex}#amHud b{font:400 20px Bangers,sans-serif;letter-spacing:1px;color:#ffcc1a}#amHud .ar{display:inline-block;font-size:22px;color:#4dd8ff;transition:transform .1s}@media (max-width:700px){#amHud{font-size:13px;gap:7px;padding:4px 8px}}
#dfSel .amh{margin-top:10px;font:400 24px Bangers,sans-serif;letter-spacing:2px;color:#8fd0ff}#dfSel .mis.am{border-color:#4dd8ff;background:linear-gradient(90deg,rgba(77,216,255,.22),rgba(255,255,255,.04))}`;document.head.appendChild(s)}
function airMenu(el){const d=document.createElement('div');d.innerHTML='<div class="amh">🛩 PILOTNÍ MISE</div>'+AIRM.map(m=>`<button class="mis am" data-am="${m.id}"><b>${m.ic} ${m.n}${(SAVE.airMis&&SAVE.airMis[m.id])||(m.kind==='df'&&SAVE.dfMis&&SAVE.dfMis.noc)?' ✅':''}</b><small>${m.d} • ${m.kind==='df'?'3 životy • 5 min':Math.round(m.t/60*10)/10+' min'} • odměna ${m.rew.toLocaleString('cs-CZ')} Kč</small></button>`).join('');el.appendChild(d);
 d.querySelectorAll('[data-am]').forEach(e=>e.onclick=ev=>{ev.stopPropagation();el.classList.remove('on');airGo(e.dataset.am)})}
function airHud(){let h=$('amHud');if(!h){h=document.createElement('div');h.id='amHud';document.body.appendChild(h)}return h}
function airRingMesh(col){const T3=THREE,g=AM.geo||(AM.geo=new T3.TorusGeometry(1,.045,8,36)),m=new T3.Mesh(g,new T3.MeshBasicMaterial({color:col,transparent:true,opacity:.9,depthWrite:false,fog:false}));return m}
function airClear(){for(const m of AM.rings)if(m.mesh)R3.scene.remove(m.mesh);AM.rings=[];if(AM.mk){R3.scene.remove(AM.mk);AM.mk=null}
 const w=G.world;if(w){for(const c of AM.tg)if(w.cars.includes(c)){w.cars.splice(w.cars.indexOf(c),1)}if(AM.car&&w.cars.includes(AM.car))w.cars.splice(w.cars.indexOf(AM.car),1)}AM.tg=[];AM.car=null;document.body.classList.remove('am');const h=$('amHud');if(h)h.style.display=''}
function airGo(id){const M=AIRM.find(m=>m.id===id);if(!M)return;const w=G.world,p=w&&w.player;if(!p||G.mode!=='roam')return;if(AM.on)airEnd(1);
 if(!FLY.on){const o=flyOwned();flyStart(o.includes(SAVE.plane)?SAVE.plane:'jet')}if(!FLY.on)return;
 if(M.kind==='df'){dfMisGo('noc');return}
 Object.assign(AM,{on:true,id,M,t:M.t,ri:0,cash:0,hit:0,won:0,px:p.x,py:p.y,pz:p.z});airHud();document.body.classList.add('am');
 if(M.kind==='ring'){const L=LEVELS.find(l=>l.id===M.tiles),pts=L.route.map(q=>q.x!==undefined?{x:q.x,y:q.y}:{x:IX(q[0]),y:IX(q[1])});let seq=[];
  // rings along the route, spread evenly; first ring ahead of the plane
  for(let i=0;i<M.cnt;i++){const f=i/(M.cnt-1)*(pts.length-1),a=pts[Math.floor(f)],b=pts[Math.min(pts.length-1,Math.floor(f)+1)],u=f-Math.floor(f);seq.push({x:a.x+(b.x-a.x)*u,y:a.y+(b.y-a.y)*u})}
  const s0=Math.hypot(seq[0].x-p.x,seq[0].y-p.y);if(s0>2500){p.x=seq[0].x-Math.cos(0)*600;p.y=seq[0].y+0;}
  AM.rings=seq.map((q,i)=>{const n=seq[Math.min(seq.length-1,i+1)],pv=seq[Math.max(0,i-1)],dx=(n.x-pv.x)||1,dy=(n.y-pv.y)||0,gh=flyGround(q.x,q.y)||0;return{x:q.x,y:q.y,z:gh+rr(M.h[0],M.h[1]),yaw:Math.atan2(dx,dy),done:0}});
  p.z=Math.max(p.z,AM.rings[0].z+60);p.a=Math.atan2(AM.rings[0].y-p.y,AM.rings[0].x-p.x)}
 else if(M.kind==='bomb'){const es=RG.edges.filter(E=>E.w>=1&&E.pts.length>1),far=es.filter(E=>{const m=E.pts[E.pts.length>>1],d=Math.hypot(m.x-p.x,m.y-p.y);return d>1200&&d<4200});let tries=0;
  while(AM.tg.length<M.cnt&&tries++<300){const E=pick(far.length?far:es),m=E.pts[E.pts.length>>1];if(AM.tg.some(c=>Math.hypot(c.x-m.x,c.y-m.y)<500))continue;
   const c=makeCar({col:'#ff3040',max:100,acc:100,turn:2,grip:6,hp:90,L:42,Wd:19},m.x,m.y,Math.random()*6.28,'rival');c.gang=1;c.airT=1;c.name='Sklad';c.col='#ff3040';w.cars.push(c);AM.tg.push(c)}}
 else if(M.kind==='chase'){const es=RG.edges.filter(E=>E.w>=1&&E.pts.length>1),far=es.filter(E=>{const m=E.pts[E.pts.length>>1],d=Math.hypot(m.x-p.x,m.y-p.y);return d>900&&d<2200}),E=pick(far.length?far:es),dir=1,pts=lanePts(E,dir),j=Math.max(1,pts.length>>1),p0=pts[j-1],p1=pts[j];
  const c=makeCar({tid:'traffic_taxi',col:'#ffcc1a',max:170,acc:190,turn:2.6,grip:6.2,hp:240,L:42,Wd:19},p1.x,p1.y,Math.atan2(p1.y-p0.y,p1.x-p0.x),'rival');Object.assign(c,{bot:1,airM:1,gang:1,name:'Uprchlík',col:'#ffcc1a',aiId:'traffic_taxi',tT:9e9,fT:9e9,burst:0,kills:0});c.path=pts.slice(j);c.pi=0;c.rgE=E;c.rgEnd=E.b;c.v=90;c.vx=Math.cos(c.a)*90;c.vy=Math.sin(c.a)*90;w.cars.push(c);AM.car=c}
 floatMsg(M.ic+' '+M.n.toUpperCase(),2.2);AN&&AN.ev&&AN.ev('airmis_start',{id})}
function airEnd(quiet){if(!AM.on)return;AM.on=false;const M=AM.M;airClear();if(quiet)return;
 const won=!!AM.won,first=won&&!(SAVE.airMis&&SAVE.airMis[M.id]);let rew=0;if(won){rew=first?M.rew:Math.round(M.rew*.3);SAVE.cash+=rew;window.SK&&SK.add(first?120:40);SAVE.airMis=SAVE.airMis||{};SAVE.airMis[M.id]=1;save();AN&&AN.ev&&AN.ev('airmis_win',{id:M.id})}
 dfUI();const el=$('dfRes');el.innerHTML=`<h3>${won?'🏆 MISE SPLNĚNA!':'⏱ MISE NESPLNĚNA'}</h3><p style="margin:4px 0 8px">${M.ic} ${M.n}</p>${won?`<div>Odměna: <b style="color:#7bd34a">${rew.toLocaleString('cs-CZ')} Kč</b>${first?'':' (opakování)'}</div>`:'<p>Došel čas. Zkus to znovu!</p>'}<button class="go" data-a="1">${won?'🔁 ZNOVU':'▶ ZKUSIT ZNOVU'}</button><button class="go x" data-x="1">ZAVŘÍT</button>`;
 el.querySelector('[data-a]').onclick=e=>{e.stopPropagation();el.classList.remove('on');airGo(M.id)};el.querySelector('[data-x]').onclick=e=>{e.stopPropagation();el.classList.remove('on')};el.classList.add('on')}
function airTick(w,dt){if(!AM.on)return;const p=w.player,M=AM.M;if(!p||!p.air){airEnd(1);return}AM.t-=dt;const h=airHud();let txt='',tx=null,ty=null;
 if(M.kind==='ring'){const r=AM.rings[AM.ri];if(r){
   // 3D rings: current (cyan) + next (dim)
   for(let k=0;k<2;k++){const q=AM.rings[AM.ri+k];if(!q){if(q===undefined&&AM.rings[AM.ri+k-1]&&k===1&&AM.mk){AM.mk.visible=false}continue}const mm=k?(AM.mk||(AM.mk=airRingMesh(0x9fb0ff))):(r.mesh||(r.mesh=airRingMesh(0x4dd8ff)));if(k&&!mm.parent)R3.scene.add(mm);if(!k&&!mm.parent)R3.scene.add(mm);mm.visible=true;mm.position.set(q.x,q.z,q.y);mm.scale.setScalar(M.r);mm.rotation.set(0,q.yaw,0);mm.material.opacity=k?.35:.5+.4*Math.sin(w.t*8)**2}
   // crossing test (segment distance, so high speed can't skip through)
   const ax=AM.px-r.x,ay=AM.py-r.y,az=AM.pz-r.z,bx=p.x-r.x,by=p.y-r.y,bz=p.z-r.z,dx=bx-ax,dy=by-ay,dz=bz-az,l2=dx*dx+dy*dy+dz*dz||1,u=clamp(-(ax*dx+ay*dy+az*dz)/l2,0,1),d=Math.hypot(ax+dx*u,ay+dy*u,az+dz*u);
   if(d<M.r){if(r.mesh){R3.scene.remove(r.mesh);r.mesh=null}AM.ri++;Snd.click&&Snd.click();const nx=AM.rings[AM.ri];if(AM.mk){AM.mk.visible=false}if(!nx){AM.won=1;airEnd(0);return}floatMsg(`✔ ${AM.ri}/${AM.rings.length}`,.8);AM.t+=6}
   tx=r.x;ty=r.y;txt=`<b>${AM.ri}/${AM.rings.length}</b> prstenců • výška ${Math.round(p.z-(flyGround(p.x,p.y)||0))} m`}}
 else if(M.kind==='bomb'){const al=AM.tg.filter(c=>!c.wreck&&c.hp>0);if(!al.length){AM.won=1;airEnd(0);return}let b=null,bd=1e18;for(const c of al){const d=Math.hypot(c.x-p.x,c.y-p.y);if(d<bd){bd=d;b=c}}tx=b.x;ty=b.y;txt=`<b>${AM.tg.length-al.length}/${AM.tg.length}</b> zničeno • nejbližší ${Math.round(bd)} m`;for(const c of al)if(c.hp<=0)c.wreck=c.wreck||1}
 else if(M.kind==='chase'){const c=AM.car;if(!c||c.wreck||c.hp<=0){AM.won=1;airEnd(0);return}tx=c.x;ty=c.y;txt=`🏎 Uprchlík • ${Math.round(Math.hypot(c.x-p.x,c.y-p.y))} m • zdraví <b>${Math.round(c.hp/c.maxhp*100)}%</b>`}
 if(tx!==null){const ang=Math.atan2(ty-p.y,tx-p.x)-p.a-Math.PI/2;h.innerHTML=`<span class="ar" style="transform:rotate(${ang}rad)">➤</span><span>${txt}</span><span>⏱ <b>${Math.max(0,Math.ceil(AM.t))}</b> s</span>`}
 AM.px=p.x;AM.py=p.y;AM.pz=p.z;if(AM.t<=0){airEnd(0)}}
