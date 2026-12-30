/* ZOMBIE: cesta krajem. Úrovně jdou za sebou čtvrť po čtvrti, město po městě; po smrti se začíná v posledním dosaženém městě.
   Dlouhý úsek je rozdělený kontrolními body, zelený sloup je tak vždy na silnici před hráčem. */
const ZC={
 // [místo na mapě, jméno na obrazovce, město]
 L:[['Větruše','VĚTRUŠE',0],['Klíše','KLÍŠE',0],['Všebořice','VŠEBOŘICE',0],['Severní Terasa','SEVERNÍ TERASA',0],['Dobětice','DOBĚTICE',0],['Střekov','STŘEKOV',0],['Střekov-nad hradem','HRAD STŘEKOV',0],['Krásné Březno','KRÁSNÉ BŘEZNO',0],['Neštěmice','NEŠTĚMICE',0],
  ['Povrly','POVRLY',1],['Dobkovice','DOBKOVICE',1],
  ['Chrochvice','DĚČÍN — CHROCHVICE',2],['Podmokly','PODMOKLY',2],['Zámek','DĚČÍNSKÝ ZÁMEK',2],['Staré Město','STARÉ MĚSTO',2],['Nové Město','NOVÉ MĚSTO',2],['Přípeř','PŘÍPEŘ',2],['Bynov','BYNOV',2],
  ['Jílové','JÍLOVÉ',3],['Sněžník','SNĚŽNÍK',3],
  ['Tisá','TISÁ — SKÁLY',4],
  ['Libouchec','LIBOUCHEC',5],['Velké Chvojno','VELKÉ CHVOJNO',5],['Strážky','STRÁŽKY',5],
  ['Předlice','PŘEDLICE',6],['Trmice','TRMICE',6],['Ústí nad Labem-centrum','CENTRUM ÚSTÍ',0]],
 T:['ÚSTÍ NAD LABEM','POVRLY','DĚČÍN','JÍLOVÉ','TISÁ','LIBOUCHEC','TRMICE'],
 ok(){return typeof RG!=='undefined'&&!!RG&&DPL.length>0},
 /* uzly spojené s hlavní sítí (některá sídliště mají v mapě ulici bez napojení) */
 net(){if(this.nt)return this.nt;AP.prep();const S=new Set(),h=AP.near(HOME.x,HOME.y),Q=h?[h.E.a]:[];if(h)S.add(h.E.a);while(Q.length){const n=Q.pop();for(const o of RG.und.get(n)||[]){const E=o.E;if(E.w<1&&!E.nr)continue;for(const m of[E.a,E.b])if(!S.has(m)){S.add(m);Q.push(m)}}}return this.nt=S},
 /* nejbližší pořádná silnice */
 at(x,y){const N=this.net();let b=null,bd=1e18;for(const E of RG.edges){if(E.w<1&&!E.nr||N.size>50&&!N.has(E.a))continue;for(let i=1;i<E.pts.length;i++){const A=E.pts[i-1],B=E.pts[i],vx=B.x-A.x,vy=B.y-A.y,l=vx*vx+vy*vy;if(l<900)continue;const t=clamp(((x-A.x)*vx+(y-A.y)*vy)/l,.15,.85),q={x:A.x+vx*t,y:A.y+vy*t},d=(q.x-x)**2+(q.y-y)**2;if(d<bd){bd=d;q.a=Math.atan2(vy,vx);q.E=E;b=q}}}return b||roadNear(x,y)},
 pt(i){const c=this.c||(this.c=[]);if(c[i])return c[i];const n=this.L[i][0],V=n==='Větruše'&&window.LMK&&LMK.L.find(q=>q.id==='vetruse'),d=V||DPL.find(q=>q.n===n);/* až nahoru k věži */if(!d)return c[i]=HOME;
  /* musí tam vést cesta z domova: jinak vzít nejbližší dosažitelnou křižovatku */
  const g=this.at(d.x,d.y),P=navPath(HOME.x,HOME.y,g.x,g.y,1);if(!P||P.length<2||!g.E)return c[i]=g;const e=P[P.length-1],q=g.E.pts,m=q.length-1;if(Math.hypot(e.x-g.x,e.y-g.y)<60||[q[0],q[m]].some(k=>Math.hypot(k.x-e.x,k.y-e.y)<8))return c[i]=g;const b=P[P.length-2];return c[i]={x:e.x,y:e.y,a:Math.atan2(e.y-b.y,e.x-b.x),far:Math.round(Math.hypot(e.x-g.x,e.y-g.y))}},
 /* první úroveň města = místo, kam se vrací po smrti; 0 = úplný začátek */
 last(){return SAVE.zlv>0&&SAVE.zlv<this.L.length?SAVE.zlv:0},
 town(i){return this.T[this.L[i][2]]},
 start(i){if(!this.ok())return HOME;if(!i){/* čumákem k cíli */const P=this.path({x:HOME.x,y:HOME.y},this.pt(0));return P&&P.length>1?{...HOME,a:Math.atan2(P[1].y-P[0].y,P[1].x-P[0].x)}:HOME}const q=this.pt(i),a=q.a||0;return{x:q.x-Math.sin(a)*14,y:q.y+Math.cos(a)*14,a}},
 len(P){let l=0;for(let i=1;i<P.length;i++)l+=Math.hypot(P[i].x-P[i-1].x,P[i].y-P[i-1].y);return l},
 /* cesta začíná na silnici, na které auto stojí, tím koncem, kudy je to blíž; jednosměrky v mrtvém městě neplatí */
 from(p,g){AP.prep();const h=AP.near(p.x,p.y);if(!h)return navPath(p.x,p.y,g.x,g.y,0);const Q=h.E.pts;let k=1,bd=1e18,qx=p.x,qy=p.y;for(let i=1;i<Q.length;i++){const A=Q[i-1],B=Q[i],vx=B.x-A.x,vy=B.y-A.y,t=clamp(((p.x-A.x)*vx+(p.y-A.y)*vy)/(vx*vx+vy*vy||1),0,1),x=A.x+vx*t,y=A.y+vy*t,d=(x-p.x)**2+(y-p.y)**2;if(d<bd){bd=d;k=i;qx=x;qy=y}}
  const s={x:qx,y:qy},G=AP.near(g.x,g.y);if(G&&G.E===h.E){/* cíl na stejné ulici */let m=1;bd=1e18;for(let i=1;i<Q.length;i++){const A=Q[i-1],B=Q[i],vx=B.x-A.x,vy=B.y-A.y,t=clamp(((g.x-A.x)*vx+(g.y-A.y)*vy)/(vx*vx+vy*vy||1),0,1),d=(A.x+vx*t-g.x)**2+(A.y+vy*t-g.y)**2;if(d<bd){bd=d;m=i}}return[s,...(m>k?Q.slice(k,m):m<k?Q.slice(m,k).reverse():[]),{x:g.x,y:g.y}]}
  /* začátek i cíl leží uprostřed ulice: vyzkoušet oba konce obou ulic, ať trasa nevede k cizí křižovatce a oklikou */
  const L=[[s,...Q.slice(0,k).reverse()],[s,...Q.slice(k)]];let M=[[{x:g.x,y:g.y}]];if(G){const q=G.E.pts;let m=1,bd2=1e18,gx=g.x,gy=g.y;for(let i=1;i<q.length;i++){const A=q[i-1],B=q[i],vx=B.x-A.x,vy=B.y-A.y,t=clamp(((g.x-A.x)*vx+(g.y-A.y)*vy)/(vx*vx+vy*vy||1),0,1),x=A.x+vx*t,y=A.y+vy*t,d=(x-g.x)**2+(y-g.y)**2;if(d<bd2){bd2=d;m=i;gx=x;gy=y}}const e={x:gx,y:gy};M=[[...q.slice(0,m),e],[...q.slice(m).reverse(),e]]}
  const NC=this.nc&&this.nc.size<400?this.nc:(this.nc=new Map());let b=null,bl=1e18;for(const H of L)for(const K of M){const e=H[H.length-1],f=K[0],key=(e.x|0)+','+(e.y|0)+'>'+(f.x|0)+','+(f.y|0);let N=NC.get(key);if(N===undefined){N=Math.hypot(e.x-f.x,e.y-f.y)<4?[e]:navPath(e.x,e.y,f.x,f.y,0)||null;NC.set(key,N)}if(!N)continue;const O=[];for(const q of[...H,...N,...K]){const z=O[O.length-1];if(!z||Math.hypot(q.x-z.x,q.y-z.y)>3)O.push(q)}const l=this.len(O)+(p.a!==undefined&&H.length>1&&Math.cos(Math.atan2(H[1].y-s.y,H[1].x-s.x)-p.a)<-.3?260:0);if(l<bl){bl=l;b=O}}return b},
 path(p,g){const P=this.from(p,g);if(P&&P.length>1){const e=P[P.length-1];if(Math.hypot(e.x-g.x,e.y-g.y)>30)P.push({x:g.x,y:g.y})}return P},
 /* kam ukazuje zelená šipka: bod na silnici kus před autem + nejbližší odbočka */
 way(p){const S=G.zombie.safe,n=performance.now();let W=this.wy;if(!W||W.S!==S||n>W.n||W.sx!==S.x){const P=this.path(p,S);W=this.wy={S,sx:S.x,n:n+450,x:S.x,y:S.y,t:''};if(P&&P.length>1){let r=230;W.x=P[P.length-1].x;W.y=P[P.length-1].y;for(let i=1;i<P.length;i++){const A=P[i-1],B=P[i],d=Math.hypot(B.x-A.x,B.y-A.y);if(d>=r){W.x=A.x+(B.x-A.x)*r/d;W.y=A.y+(B.y-A.y)*r/d;break}r-=d}
   /* odbočka: směr 60 před a 90 za křižovatkou, aby oblouky neblikaly */const at=(P,s)=>{for(let i=1;i<P.length;i++){const d=Math.hypot(P[i].x-P[i-1].x,P[i].y-P[i-1].y);if(d>=s)return{x:P[i-1].x+(P[i].x-P[i-1].x)*s/d,y:P[i-1].y+(P[i].y-P[i-1].y)*s/d};s-=d}return P[P.length-1]};const l=this.len(P);let t='⬆',D=l;for(let s=30;s<Math.min(l-60,1500);s+=30){const a=at(P,s),b=at(P,s+50),c=at(P,s+110),q=wrapA(Math.atan2(c.y-b.y,c.x-b.x)-Math.atan2(b.y-a.y,b.x-a.x));if(Math.abs(q)>.75){t=q>0?'↱':'↰';D=s+50;break}}
   const m=D/T*9.6,f=wrapA(Math.atan2(W.y-p.y,W.x-p.x)-p.a);W.t=Math.abs(f)>2.2?'↩ OTOČ SE':(D===l?'🏁 ':t+' ')+(m>950?(m/1000).toFixed(1).replace('.',',')+' km':Math.round(m/10)*10+' m')}}return W},
 next(w,p){const Z=G.zombie,g=this.pt(Z.lv),n=this.L[Z.lv][1],P=this.path(p,g),l=P&&P.length>1?this.len(P):0;let S={x:g.x,y:g.y,n,rem:0};
  if(l>6500){let r=5000;for(let i=1;i<P.length;i++){const A=P[i-1],B=P[i],d=Math.hypot(B.x-A.x,B.y-A.y);if(d>=r){S={x:A.x+(B.x-A.x)*r/d,y:A.y+(B.y-A.y)*r/d,n:'➜ '+n,mid:1,rem:l-5000};break}r-=d}}
  Z.safe=S;Z.chk=3;NAV.to={id:'z:safe',x:S.x,y:S.y,name:S.n};NAV.key=''},
 /* dojel k zelenému sloupu */
 hit(w,p){const Z=G.zombie,S=Z.safe;if(!S.mid)ZX.leave();if(S.mid){Z.score+=300;p.hp=Math.min(p.maxhp,p.hp+p.maxhp*.2);RS.nitro=Math.min(1,(RS.nitro||0)+.4);MUN.give('mg');floatMsg('✚ KONTROLNÍ BOD +300',1.4);return}
  const b=1000+Z.lv*150;Z.score+=b;p.hp=Math.min(p.maxhp,p.hp+p.maxhp*.5);RS.nitro=1;for(const k of wpnList())MUN.give(k);const i=Z.lv,T0=i?this.L[i-1][2]:0,T1=this.L[i][2];
  if(i<this.L.length-1&&i>(SAVE.zlv||0)){/* pokračuje se od posledního dokončeného místa */SAVE.zlv=i;save()}if(T1!==T0&&i<this.L.length-1){this.big(this.T[T1]);toast('🏙 '+this.T[T1]+' — odtud můžeš příště začít');Snd.pb&&Snd.pb('cash',.8)}else this.big(this.L[i][1]);
  floatMsg('🏁 ÚROVEŇ '+(i+1)+' HOTOVÁ +'+b,2);Z.lv++;
  if(Z.lv>=this.L.length){Z.lv=0;Z.lap=(Z.lap||0)+1;Z.wave+=3;Z.score+=50000;this.big('KRAJ JE VOLNÝ!');toast('🏆 Projel jsi celý kraj! +50 000 — a teď znovu, hůř.')}},
 big(t){ZH.add('🏙 '+t,3.5)},
 /* hráč jel jinudy a kontrolní bod minul: posunout dál. Město ožívá kolem auta. */
 tick(w,p,dt){const Z=G.zombie,S=Z.safe;if(!S)return;Z.chk-=dt;if(Z.chk>0)return;Z.chk=2.5;
  if(S.mid){const P=this.path(p,this.pt(Z.lv));if(P&&P.length>1&&this.len(P)<S.rem-600)this.next(w,p)}
  for(const z of w.peds){if(!z.zombie||!z.city||z.dead)continue;const d=Math.hypot(z.x-p.x,z.y-p.y);if(d>(z.boss?4800:3300)){const q=zSpot(p,z.boss?1500:1300,2700);if(q){z.x=q.x;z.y=q.y;z.idle=1}}}
  if(Z.traps)Z.traps=Z.traps.filter(t=>Math.hypot(t.x-p.x,t.y-p.y)<4500);w.pickups=w.pickups.filter(k=>Math.hypot(k.x-p.x,k.y-p.y)<4500)},
 obj(p){const Z=G.zombie,S=Z.safe;if(!S)return'';const m=(Math.hypot(S.x-p.x,S.y-p.y)+(S.rem||0))/T*9.6;if(Z.bf)return ZX.obj()+' • 🏁 '+Math.round(m)+' m';return`🏁 ÚROVEŇ ${Z.lv+1}/${this.L.length} • ${this.L[Z.lv][1]} ${m>950?(m/1000).toFixed(1).replace('.',',')+' km':Math.round(m)+' m'} • vlna ${Z.wave} • zabito ${Z.kills}`},
 /* tlačítka na úvodní a koncové kartě */
 btns(){const i=this.last(),g='style="background:#7bd34a;color:#111"',c=SAVE.zcam||'top',v='<div class="zcm"><i>KAMERA</i>'+[['top','SHORA'],['chase','ZA AUTEM'],['cockpit','KABINA']].map(([k,n])=>`<a data-zc="${k}"${k===c?' class="on"':''}>${n}</a>`).join('')+'</div>';return v+(i?`<button class="btn" id="zGo" ${g}>▶ HRÁT</button> <button class="btn dark" id="zGo0">OD ZAČÁTKU</button><div style="font:600 14px Oswald;color:#9fb0a0;margin:8px 0 6px">Pokračuješ úrovní ${i+1} z ${this.L.length} · ${this.L[i][0]}</div>`:`<button class="btn" id="zGo" ${g}>▶ HRÁT</button>`)},
 wire(el){for(const a of el.querySelectorAll('[data-zc]'))a.onclick=()=>{SAVE.zcam=a.dataset.zc;save();Snd.click&&Snd.click();for(const b of el.querySelectorAll('[data-zc]'))b.classList.toggle('on',b===a)};const go=i=>{el.classList.remove('on');G.zombie=null;startZombie(i)};$('zGo').onclick=()=>go(this.last());const b=$('zGo0');if(b)b.onclick=()=>go(0)},
 /* autopilot i na počítači: tlačítko vedle zvukové vlny, klávesa T */
 apBtn(){if(isTouch)return;let b=$('zApB');if(!b){b=document.createElement('button');b.id='zApB';b.title='Autopilot (T)';b.style.cssText='position:fixed;right:14px;bottom:calc(34% + 58px);z-index:40;padding:12px 14px;border-radius:14px;border:2px solid;font:700 15px Oswald,sans-serif;cursor:pointer';b.addEventListener('pointerdown',e=>{e.preventDefault();e.stopPropagation()});b.addEventListener('click',e=>{e.stopPropagation();b.blur();$('apB').click()});document.body.appendChild(b)}
  const vis=G.mode==='roam'&&G.world&&(!G.zombie||!G.zombie.dead)&&!(typeof FLY!=='undefined'&&FLY.on)&&!document.querySelector('.scr.on'),on=apPC(),k=(vis?1:0)+(on?2:0)+(G.zombie?4:0);if(this.ak===k)return;this.ak=k;/* vedle tachometru */b.style.right='auto';b.style.left='calc(50% + 144px)';b.style.bottom='34px';b.style.display=vis?'':'none';b.innerHTML='🚋 AUTOPILOT '+(on?'ZAP':'VYP')+' (T)<small style="display:block;font:600 11px Oswald,sans-serif;opacity:.85">'+(on?'auto jede samo':'řídíš šipkami')+'</small>';b.style.background=on?'linear-gradient(#4af09a,#1fae63)':'rgba(10,12,20,.78)';b.style.color=on?'#06230f':'#fff';b.style.borderColor=on?'#fff':'rgba(255,255,255,.4)'}};
/* Hlášky v zombie režimu: malé štítky na kraji (obrázek + název), nic přes hrací plochu. */
const ZH={L:[],
 box(){let b=$('zFeed');if(b)return b;const st=document.createElement('style');st.textContent=`body.zomb #center,body.zomb #area,body.zomb #drift{display:none!important}
#zFeed{position:fixed;right:calc(max(10px,env(safe-area-inset-right)));top:calc(max(10px,env(safe-area-inset-top)) + 158px);z-index:12;display:flex;flex-direction:column;align-items:flex-end;gap:5px;pointer-events:none;font:600 13px/1.15 Oswald,sans-serif}
#zFeed div{display:flex;align-items:center;gap:7px;max-width:min(210px,44vw);padding:4px 10px 4px 5px;border-radius:9px;background:rgba(8,12,10,.74);border-right:3px solid #7bd34a;color:#eef6ea;opacity:0;transform:translateX(14px);transition:opacity .2s,transform .2s}#zFeed div.on{opacity:1;transform:none}
#zFeed div.w{border-color:#ff6a2a}#zFeed img{width:32px;height:32px;object-fit:contain}#zFeed i{font:normal 21px/26px sans-serif;width:28px;text-align:center}
#zCombo{display:block;height:15px;font:700 13px/15px Oswald,sans-serif;color:#9dff00;letter-spacing:.5px}`;document.head.appendChild(st);b=document.createElement('div');b.id='zFeed';document.body.appendChild(b);return b},
 IMG:{'❤':['hp','LÉKÁRNIČKA'],'⚡':['nitro','NITRO'],'📦':['ammo','']},
 add(t,dur){const B=this.box(),m=/^((?:\p{Extended_Pictographic}[\uFE0F\u200D]*)+)\s*(.*)$/u.exec(t),ic=m?m[1].replace(/\uFE0F/g,''):'',I=m&&this.IMG[ic];let n=m?m[2]:t;if(I&&I[1])n=I[1];const now=performance.now(),end=now+Math.max(1.8,dur||0)*1000;
  const o=this.L.find(q=>q.n===n);if(o){o.end=end;return}
  const e=document.createElement('div');if(/⚠|☠|💀|👑|🧪|🤮|🧟/.test(ic))e.className='w';if(I){const g=new Image;g.src='models/fx/pk_'+I[0]+'.webp?v=1';e.appendChild(g)}else if(ic){const g=document.createElement('i');g.textContent=[...ic][0];e.appendChild(g)}const x=document.createElement('span');x.textContent=n;e.appendChild(x);B.prepend(e);requestAnimationFrame(()=>e.classList.add('on'));this.L.unshift({n,end,e});while(this.L.length>3)this.L.pop().e.remove()},
 kill(){},
 tick(){const z=G.zombie,on=!!z&&G.mode==='roam';document.body.classList.toggle('zomb',!!z);const now=performance.now();for(let i=this.L.length-1;i>=0;i--){const q=this.L[i];if(!z){q.e.remove();this.L.splice(i,1)}else if(on&&now>q.end){q.e.classList.remove('on');setTimeout(()=>q.e.remove(),250);this.L.splice(i,1)}}
  let c=$('zCombo');if(!c){if(!z)return;c=document.createElement('span');c.id='zCombo';$('hMain').parentNode.appendChild(c)}const t=z&&z.combo>1&&z.comboT>0?'COMBO ×'+z.combo:'';if(c.textContent!==t)c.textContent=t;c.style.display=z?'':'none'}};
setInterval(()=>{if(typeof G==='undefined')return;ZH.tick();if(!isTouch)ZC.apBtn()},120);
