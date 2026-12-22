/* Investice do města: hráč vloží pevnou částku do čtvrti, čtvrť má společnou stupnici (součet všech hráčů) a odemyká stavby:
   chodníky → supermarket → hřiště s hrazdami → stadion → malí podnikatelé. Vše se ukládá do Firebase Realtime Database (invest/*),
   offline se vklad uloží lokálně (SAVE.invPend) a odešle se později. Otevírá se z velké mapy tlačítkem „INVESTICE“. */
const INV={
 TIERS:[{v:20000,i:'🚧',n:'Oprava chodníků'},{v:35000,i:'🌳',n:'Park s lavičkami a fontánou'},{v:60000,i:'🛒',n:'Supermarket'},{v:100000,i:'🏋️',n:'Hřiště s hrazdami a workoutem'},{v:250000,i:'🏟',n:'Fotbalový stadion'},{v:500000,i:'☕',n:'Malí podnikatelé: kavárny a dílny'}],
 AMTS:[1000,5000,10000,50000],
 DB:'https://gta-2-racing-default-rtdb.europe-west1.firebasedatabase.app',
 st:{dist:{},total:0,mine:{},on:false,uid:null,err:'',ref:null},sel:null,list:[],amt:5000,el:null,
 key(n){return String(n||'').replace(/^Ústí nad Labem-?/,'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z0-9]+/g,'_').replace(/^_|_$/g,'').slice(0,40)||'centrum'},
 label(n){const t=String(n||'').replace(/^Ústí nad Labem-?/,'')||'Centrum';return t.charAt(0).toUpperCase()+t.slice(1)},
 districts(){if(this.list.length)return this.list;const seen=new Set(),L=[];for(const p of(typeof DPL!=='undefined'?DPL:[])){if(!/suburb|quarter/.test(p.t||'suburb'))continue;const k=this.key(p.n);if(seen.has(k))continue;seen.add(k);L.push({k,n:this.label(p.n),x:p.x,y:p.y})}
  if(!L.length)for(const p of(typeof DPL!=='undefined'?DPL:[])){const k=this.key(p.n);if(!seen.has(k)){seen.add(k);L.push({k,n:this.label(p.n),x:p.x,y:p.y})}}return this.list=L},
 amount(k){const l=(SAVE.inv&&SAVE.inv[k])||0;return Math.max(this.st.dist[k]||0,0)||l},
 tierInfo(v){let done=0;for(const t of this.TIERS)if(v>=t.v)done++;const nx=this.TIERS[done]||null,prev=done?this.TIERS[done-1].v:0;return{done,nx,prev}},
 fmt(n){return Math.round(n).toLocaleString('cs-CZ')+' Kč'},
 // ---------- Firebase ----------
 async connect(){if(this.st.on||this.st.busy)return;this.st.busy=true;try{
   if(typeof netInit!=='function')throw new Error('net');const fb=await netInit();
   try{if(!fb.app().options.databaseURL)fb.app().options.databaseURL=this.DB}catch(e){}
   const A=fb.auth();let u=A.currentUser;if(!u)u=await new Promise(ok=>{const un=A.onAuthStateChanged(x=>{un();ok(x)})});
   if(!u){try{u=(await A.signInAnonymously()).user}catch(e){this.st.err='Přihlášení selhalo – vložit lze, odešle se později.'}}
   if(!u)throw new Error(this.st.err||'auth');this.st.uid=u.uid;const db=fb.database();this.st.db=db;
   db.ref('invest/d').on('value',s=>{this.st.dist=s.val()||{};this.draw()},e=>{this.st.err='Banka není dostupná';this.draw()});
   db.ref('invest/total').on('value',s=>{this.st.total=+s.val()||0;this.draw()});
   db.ref('invest/u/'+u.uid).on('value',s=>{this.st.mine=s.val()||{};this.draw()});
   this.st.on=true;this.flush()}catch(e){this.st.err=this.st.err||'Offline – vklady se uloží a odešlou později.';console.warn('INV',e)}this.st.busy=false;this.draw()},
 add(k,n){const db=this.st.db;if(!db||!this.st.uid)return false;const inc=(r)=>r.transaction(v=>(+v||0)+n);try{inc(db.ref('invest/d/'+k));inc(db.ref('invest/total'));inc(db.ref('invest/u/'+this.st.uid+'/'+k));return true}catch(e){return false}},
 flush(){const P=SAVE.invPend;if(!P||!this.st.on)return;for(const k of Object.keys(P)){if(P[k]>0&&this.add(k,P[k]))delete P[k]}try{save()}catch(e){}},
 // ---------- bonus a výnos ----------
 mineSum(){const M=this.st.mine||{},I=SAVE.inv||{};let t=0;for(const k of new Set([...Object.keys(M),...Object.keys(I)]))t+=Math.max(+M[k]||0,+I[k]||0);return t},
 divPending(){const m=this.mineSum();if(!m||!SAVE.invDivT)return 0;const h=Math.min(24,(Date.now()-SAVE.invDivT)/3600000);return Math.floor(m*0.0025*h/10)*10},
 claimDiv(){const n=this.divPending();if(n<=0)return;SAVE.cash+=n;SAVE.invDivT=Date.now();try{save()}catch(e){}if(typeof toast==='function')toast('💸 Výnos z investic +'+this.fmt(n));this.draw()},
 bonuses(){const I=SAVE.inv||{},C=SAVE.invClaim=SAVE.invClaim||{};let got=0;for(const k of Object.keys(I)){const my=Math.max(+(this.st.mine[k])||0,+I[k]||0),d=this.tierInfo(this.amount(k)).done,c=C[k]||0;if(d>c&&my>0){got+=Math.round(my*0.1*(d-c)/10)*10;C[k]=d}}
  if(got>0){SAVE.cash+=got;try{save()}catch(e){}if(typeof toast==='function')toast('🎁 Bonus za dokončenou stavbu +'+this.fmt(got))}},
 // ---------- vklad ----------
 invest(k,n){if(!k||!(n>0))return;if(SAVE.cash<n){if(typeof toast==='function')toast('Nemáš dost peněz');return}
  if(!SAVE.invDivT)SAVE.invDivT=Date.now();SAVE.cash-=n;SAVE.inv=SAVE.inv||{};SAVE.inv[k]=(SAVE.inv[k]||0)+n;SAVE.invTotal=(SAVE.invTotal||0)+n;
  const before=this.amount(k);if(!this.add(k,n)){SAVE.invPend=SAVE.invPend||{};SAVE.invPend[k]=(SAVE.invPend[k]||0)+n;this.st.dist[k]=(this.st.dist[k]||0)+n}
  try{save()}catch(e){}try{Snd.pb&&Snd.pb('cash',.6)}catch(e){}
  const a=this.tierInfo(before).done,b=this.tierInfo(before+n).done;if(b>a&&typeof toast==='function')toast('🏗 Postaveno: '+this.TIERS[b-1].i+' '+this.TIERS[b-1].n+'!');this.draw()},
 // ---------- UI ----------
 css(){if(document.getElementById('invCss'))return;const s=document.createElement('style');s.id='invCss';s.textContent=`
#invM{position:fixed;inset:0;z-index:70;background:#0b0d14;display:none;flex-direction:column;color:#fff;font-family:Oswald,system-ui,sans-serif}#invM.on{display:flex}
#invM .top{display:flex;align-items:center;gap:8px;padding:calc(8px + env(safe-area-inset-top)) 12px 8px;background:#12141f;border-bottom:2px solid #ffcc1a}
#invM .top b{font-family:Bangers,Impact,sans-serif;font-weight:400;font-size:24px;letter-spacing:.05em;color:#ffcc1a;flex:1}
#invM .bank{display:flex;gap:8px;padding:8px 12px;flex-wrap:wrap}#invM .bank span{background:#1a1c28;border:1px solid #2c2f44;border-radius:999px;padding:3px 12px;font-size:14px}#invM .bank b{color:#ffcc1a}
#invCh{display:flex;gap:6px;overflow-x:auto;padding:6px 10px;background:#0e1019;scrollbar-width:none}#invCh button{flex:none;font:inherit;font-size:13px;color:#fff;background:#1a1c28;border:1px solid #2c2f44;border-radius:999px;padding:3px 11px}#invCh button.on{background:#ffcc1a;color:#111;border-color:#ffcc1a}
#invC{flex:1;min-height:150px;width:100%;touch-action:manipulation}
#invCard{background:#12141f;border-top:2px solid #2c2f44;padding:10px 14px calc(12px + env(safe-area-inset-bottom));max-height:46%;overflow:auto}
#invCard h3{font-family:Bangers,Impact,sans-serif;font-weight:400;font-size:26px;margin:0;letter-spacing:.04em}
.ibar{position:relative;height:22px;background:#242738;border-radius:11px;overflow:hidden;margin:8px 0 4px}.ibar i{position:absolute;left:0;top:0;bottom:0;background:linear-gradient(90deg,#ff9d00,#ffcc1a)}.ibar i.g{background:repeating-linear-gradient(45deg,#6fe08a,#6fe08a 6px,#3fb862 6px,#3fb862 12px);opacity:.9}
.ibar em{position:absolute;inset:0;display:grid;place-items:center;font-style:normal;font-size:13px;text-shadow:0 1px 2px #000}
.itr{display:flex;gap:8px;align-items:center;padding:3px 0;font-size:14px;color:#aab}.itr.ok{color:#8f8}.itr.nx{color:#fff}
.iam{display:flex;gap:8px;flex-wrap:wrap;margin:10px 0 6px}.iam button{flex:1;min-width:64px;font:inherit;font-weight:700;font-size:16px;padding:8px 4px;border-radius:10px;border:2px solid #2c2f44;background:#1a1c28;color:#fff}.iam button.on{border-color:#ffcc1a;background:#3a3010}
#invGo{width:100%;font-family:Bangers,Impact,sans-serif;font-size:22px;letter-spacing:.06em;padding:10px;border:2px solid #000;border-radius:10px;background:#ffcc1a;color:#111;box-shadow:3px 3px 0 #000}#invGo:disabled{opacity:.4}
#invX{font:inherit;color:#fff;background:#262838;border:0;border-radius:8px;padding:6px 12px;font-size:16px}.imsg{font-size:12px;color:#f9a;margin-top:6px}`;document.head.appendChild(s)},
 open(){this.css();if(!this.el){const d=document.createElement('div');d.id='invM';d.innerHTML='<div class="top"><b>💰 INVESTICE DO MĚSTA</b><button id="invX">✖</button></div><div class="bank" id="invB"></div><canvas id="invC"></canvas><div id="invCh"></div><div id="invCard"></div>';document.body.appendChild(d);this.el=d;
   d.querySelector('#invX').onclick=()=>this.close();d.querySelector('#invC').addEventListener('pointerdown',e=>this.pick(e));window.addEventListener('resize',()=>this.draw())}
  this.el.classList.add('on');if(!this.sel){const L=this.districts();const p=typeof G!=='undefined'&&G.world&&(G.world.player||G.world.cam);if(p&&L.length){let b=null,bd=1e18;for(const q of L){const d=(q.x-p.x)**2+(q.y-p.y)**2;if(d<bd){bd=d;b=q}}this.sel=b}else this.sel=L[0]||null}
  this.draw();this.connect()},
 close(){if(this.el)this.el.classList.remove('on')},
 pick(e){const L=this.districts(),cv=this.el.querySelector('#invC'),r=cv.getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top;let b=null,bd=1e9;for(const q of L){if(q._sx==null)continue;const d=Math.hypot(q._sx-x,q._sy-y);if(d<bd){bd=d;b=q}}if(b&&bd<46){this.sel=b;this.draw()}},
 draw(){if(!this.el||!this.el.classList.contains('on'))return;const L=this.districts(),S=this.st;this.bonuses();
  const mine=Object.values(S.mine).reduce((a,b)=>a+(+b||0),0)||SAVE.invTotal||0;
  this.el.querySelector('#invB').innerHTML=`<span>🌍 Společná banka hráčů: <b>${this.fmt(S.total||Object.values(S.dist).reduce((a,b)=>a+(+b||0),0))}</b></span><span>👤 Tvoje investice: <b>${this.fmt(mine)}</b></span><span>💵 Peněženka: <b>${this.fmt(SAVE.cash||0)}</b></span>${this.mineSum()?`<span>📈 Výnos 6 % denně: <b>${this.fmt(this.divPending())}</b> <button id="invDv" style="font:inherit;margin-left:6px;background:#6fe08a;border:0;border-radius:8px;padding:0 8px" ${this.divPending()>0?'':'disabled'}>VYBRAT</button></span>`:''}`;{const b=this.el.querySelector('#invDv');if(b)b.onclick=()=>this.claimDiv()}
  const cv=this.el.querySelector('#invC'),dpr=Math.min(2,devicePixelRatio||1),W=cv.clientWidth,H=cv.clientHeight;if(!W||!H){requestAnimationFrame(()=>this.draw());return}if(cv.width!==W*dpr||cv.height!==H*dpr){cv.width=W*dpr;cv.height=H*dpr}
  const g=cv.getContext('2d');g.setTransform(dpr,0,0,dpr,0,0);g.fillStyle='#07090e';g.fillRect(0,0,W,H);
  if(L.length){let x0=1e18,y0=1e18,x1=-1e18,y1=-1e18;for(const q of L){x0=Math.min(x0,q.x);x1=Math.max(x1,q.x);y0=Math.min(y0,q.y);y1=Math.max(y1,q.y)}const pad=34,sc=Math.min((W-pad*2)/Math.max(1,x1-x0),(H-pad*2)/Math.max(1,y1-y0));const ox=(W-(x1-x0)*sc)/2,oy=(H-(y1-y0)*sc)/2;
   g.font='700 11px Oswald,sans-serif';g.textAlign='center';
   for(const q of L){q._sx=ox+(q.x-x0)*sc;q._sy=oy+(q.y-y0)*sc}
   const LB=[];for(const q of L.slice().sort((a,b)=>(this.sel&&b.k===this.sel.k)-(this.sel&&a.k===this.sel.k)||this.amount(b.k)-this.amount(a.k))){const v=this.amount(q.k),ti=this.tierInfo(v),sel=this.sel&&this.sel.k===q.k,r=5+ti.done*1.6+(sel?3:0);g.beginPath();g.arc(q._sx,q._sy,r,0,7);g.fillStyle=ti.done?['#7a6a20','#8a7a24','#b8942a','#e0b030','#ffcc1a','#fff07a','#ffffff'][ti.done]:'#3a3f58';g.fill();g.lineWidth=sel?3:2;g.strokeStyle=sel?'#fff':'#000';g.stroke();
    if(ti.nx){g.beginPath();g.arc(q._sx,q._sy,r+4,-Math.PI/2,-Math.PI/2+Math.PI*2*Math.min(1,(v-ti.prev)/(ti.nx.v-ti.prev)));g.lineWidth=3;g.strokeStyle='#6fe08a';g.stroke()}
    if(ti.done){g.font='12px sans-serif';g.fillStyle='#000';g.fillText(this.TIERS[ti.done-1].i,q._sx,q._sy+4)}if(sel||!LB.some(o=>Math.abs(o[0]-q._sx)<58&&Math.abs(o[1]-q._sy)<14)){LB.push([q._sx,q._sy]);g.font='700 11px Oswald,sans-serif';g.lineWidth=3;g.strokeStyle='rgba(0,0,0,.85)';g.fillStyle='#fff';g.strokeText(q.n,q._sx,q._sy-r-6);g.fillText(q.n,q._sx,q._sy-r-6)}}}
  {const ch=this.el.querySelector('#invCh'),pp=typeof G!=='undefined'&&G.world&&(G.world.player||G.world.cam)||{x:0,y:0},o=L.slice().sort((a,b)=>Math.hypot(a.x-pp.x,a.y-pp.y)-Math.hypot(b.x-pp.x,b.y-pp.y));ch.innerHTML=o.map(q=>`<button data-k="${q.k}" class="${this.sel&&this.sel.k===q.k?'on':''}">${q.n}</button>`).join('');ch.querySelectorAll('button').forEach(b=>b.onclick=()=>{this.sel=L.find(q=>q.k===b.dataset.k);this.draw()});const on=ch.querySelector('.on');if(on)ch.scrollLeft=on.offsetLeft-ch.clientWidth/2+on.offsetWidth/2}
  const s=this.sel,c=this.el.querySelector('#invCard');if(!s){c.innerHTML='<p>Vyber čtvrť na mapě.</p>';return}
  const v=this.amount(s.k),ti=this.tierInfo(v),nv=v+this.amt,tn=this.tierInfo(nv),cash=SAVE.cash||0,myk=(S.mine&&S.mine[s.k])||(SAVE.inv&&SAVE.inv[s.k])||0;
  const lo=ti.prev,hi=ti.nx?ti.nx.v:Math.max(v,1),pc=ti.nx?Math.min(100,(v-lo)/(hi-lo)*100):100,pg=ti.nx?Math.min(100-pc,this.amt/(hi-lo)*100):0;
  c.innerHTML=`<h3>${s.n}</h3><small style="color:#9a9cb3">Celkem investováno hráči: <b style="color:#ffcc1a">${this.fmt(v)}</b> • z toho ty: ${this.fmt(myk)}</small>
   <div class="ibar"><i style="width:${pc}%"></i><i class="g" style="left:${pc}%;width:${pg}%"></i><em>${ti.nx?`${this.fmt(v)} / ${this.fmt(hi)} → ${ti.nx.i} ${ti.nx.n}`:'✔ Čtvrť je dokončená'}</em></div>
   ${this.TIERS.map((t,i)=>`<div class="itr ${v>=t.v?'ok':ti.nx===t?'nx':''}"><span>${v>=t.v?'✅':t.i}</span><b style="flex:1;font-weight:500">${t.n}</b><span>${this.fmt(t.v)}</span></div>`).join('')}
   <div class="iam">${this.AMTS.map(a=>`<button data-a="${a}" class="${a===this.amt?'on':''}">${a.toLocaleString('cs-CZ')}</button>`).join('')}</div>
   <div style="font-size:13px;color:#cfe;margin-bottom:8px">Po vkladu: <b>${this.fmt(nv)}</b>${tn.done>ti.done?` → <b style="color:#8f8">odemkne ${this.TIERS[tn.done-1].i} ${this.TIERS[tn.done-1].n}</b>`:ti.nx?` (do další stavby zbývá ${this.fmt(Math.max(0,hi-nv))})`:''}</div>
   <button id="invGo" ${cash<this.amt?'disabled':''}>${cash<this.amt?'NEMÁŠ DOST PENĚZ':'💰 VLOŽIT '+this.amt.toLocaleString('cs-CZ')+' Kč'}</button>
   ${S.err?`<div class="imsg">${S.err}</div>`:''}${SAVE.invPend&&Object.keys(SAVE.invPend).length?'<div class="imsg">Čeká na odeslání do banky…</div>':''}`;
  c.querySelectorAll('[data-a]').forEach(b=>b.onclick=()=>{this.amt=+b.dataset.a;this.draw()});c.querySelector('#invGo').onclick=()=>this.invest(s.k,this.amt)}
};
document.addEventListener('click',e=>{if(e.target.closest&&e.target.closest('#bmInv')){try{Snd.click()}catch(_){}INV.open()}});
