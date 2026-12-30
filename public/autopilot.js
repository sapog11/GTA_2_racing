/* Autopilot: jede po pruhu, zná jednosměrky a kruhové objezdy, k cíli vede vlastní trasu po hranách silniční sítě.
   Stav je v AP (index.html), volá ho playerCtl(): autopilot(p,ctl,{l,r}) a pak autoBrake(p,ctl). Souřadnice = 2D svět (px). */
Object.assign(AP,{live:0,plan:[],seen:new Map(),smp:[],
 // ---------- kam jet, když hráč nic nevybral: pytle od Santy, rozjetá zakázka, nejbližší mise ----------
 tgt:null,skip:new Map(),hold2:0,
 want(w,p){const now=performance.now(),L=[];for(const[k,t]of this.skip)if(now>t)this.skip.delete(k);const add=(k,x,y,name,c,o)=>{if(!this.skip.has(k))L.push(Object.assign({k,x,y,name,s:Math.hypot(x-p.x,y-p.y)*c},o))};
  if(typeof ADV!=='undefined')for(const b of ADV.bags){if(!b.land&&!b.tx)continue;const x=b.land?b.x:b.tx,y=b.land?b.y:b.ty,d=Math.hypot(x-p.x,y-p.y);if(!b.id)b.id='b'+(this.bn=(this.bn||0)+1);/* pytel za autem nechat být, kvůli němu se neotáčí */if((x-p.x)*Math.cos(p.a)+(y-p.y)*Math.sin(p.a)<d*.3)continue;if(d<(this.tgt&&this.tgt.k===b.id?1900:1600)){add(b.id,x,y,'🎅 Pytel od Santy',.12,{bag:b})}}
  if(typeof GIG!=='undefined'&&(GIG.ph==='ride'||GIG.ph==='wait'&&/taxi|kuryr/.test(GIG.k))){const m=GIG.markers()[0];if(m)add('g'+GIG.ph+Math.round(m.x),m.x,m.y,m.L.name,GIG.ph==='ride'?.05:.5,{gig:1})}
  for(const m of MARKERS())if(m.open)add('m:'+m.L.id,m.x,m.y,(m.main?'★ ':'')+m.L.name,m.main?.6:1,{mis:1});
  L.sort((a,b)=>a.s-b.s);const T0=this.tgt,B=L[0]||null;if(!T0)return B;const C=L.find(q=>q.k===T0.k);if(!C||!B)return B;return B.k!==C.k&&B.s<C.s*.55?B:C},
 goalTick(w,p){const on=(isTouch?SAVE.autopilot!==false:apPC())&&G.mode==='roam'&&!G.zombie&&!G.vs&&!G.online&&!p.air;if(!on){this.tgt=null;return}
  this.gT=(this.gT||0)-1;if(this.gT<=0){this.gT=20;this.tgt=this.want(w,p)}
  const U=NAV.to||RS&&RS.arrowTo,g=U||this.tgt;if(!g||this.tgt&&!U&&this.tgt.bag){this.hold2=0;return}const d=Math.hypot(g.x-p.x,g.y-p.y),now=performance.now();
  /* u cíle přibrzdit, chvíli nabídnout misi a pokračovat k další */
  if(d<88){if(!this.hold2)this.hold2=now;const lim=U?9000:4500;if(now-this.hold2>lim){this.hold2=0;const k=U?(NAV.to?NAV.to.id:'m:'+(RS.arrowTo.L&&RS.arrowTo.L.id)):g.k;this.skip.set(k,now+240000);if(U){if(NAV.to&&!/^z:/.test(NAV.to.id||''))NAV.to=null;else if(RS)RS.target=null}this.gT=0;this.path=null}}else if(d>130)this.hold2=0},
 // ---------- silniční síť ----------
 prep(){if(this.cell)return;rgPrep();const C=this.cell=new Map(),K=600;
  for(const E of RG.edges){E.L=0;const s=new Set();for(let i=0;i<E.pts.length;i++){const B=E.pts[i],A=E.pts[Math.max(0,i-1)],l=Math.hypot(B.x-A.x,B.y-A.y);E.L+=l;const n=Math.max(1,Math.ceil(l/200));for(let k=1;k<=n;k++)s.add(Math.floor((A.x+(B.x-A.x)*k/n)/K)+','+Math.floor((A.y+(B.y-A.y)*k/n)/K))}for(const k of s)(C.get(k)||C.set(k,[]).get(k)).push(E)}
  this.rings()},
 /* kruhový objezd = krátká uzavřená smyčka jednosměrek, která je opravdu kulatá */
 rings(){this.ringN=0;const out=new Map();for(const E of RG.edges)if(E.ow)(out.get(E.a)||out.set(E.a,[]).get(E.a)).push(E);
  for(const S of RG.edges){if(!S.ow||S.ring||S.L>700)continue;const best=new Map([[S.b,S.L]]),st=[[S.b,S.L,[S]]];let hit=null;
   while(st.length){st.sort((a,b)=>b[1]-a[1]);const[n,l,P]=st.pop();if(n===S.a){hit=P;break}for(const E of out.get(n)||[]){const q=l+E.L;if(q>1500||q>=(best.get(E.b)??1e9))continue;best.set(E.b,q);st.push([E.b,q,P.concat(E)])}}
   if(!hit&&S.a!==S.b)continue;const R=hit||[S];let A=0,L=0;const pt=R.flatMap(E=>E.pts.slice(1));pt.forEach((q,i)=>{const r=pt[(i+1)%pt.length];A+=q.x*r.y-r.x*q.y;L+=Math.hypot(r.x-q.x,r.y-q.y)});if(R.length<2&&S.a!==S.b||Math.abs(A)/2*4*Math.PI/(L*L||1)<.62)continue;this.ringN++;for(const E of R)E.ring=this.ringN}},
 /* v mrtvém městě jednosměrky neplatí, jen kruháče */ow(E){return !!E.ow&&(!G.zombie||!!E.ring)},
 near(x,y,a){let best=null,bs=1e9;const cx=Math.floor(x/600),cy=Math.floor(y/600),seen=new Set();for(let j=-1;j<=1;j++)for(let i=-1;i<=1;i++)for(const E of this.cell.get((cx+i)+','+(cy+j))||[]){if(E.w<1&&!E.nr||seen.has(E))continue;seen.add(E);
   for(let k=1;k<E.pts.length;k++){const A=E.pts[k-1],B=E.pts[k],vx=B.x-A.x,vy=B.y-A.y,L2=vx*vx+vy*vy;if(L2<.01)continue;const t=clamp(((x-A.x)*vx+(y-A.y)*vy)/L2,0,1),d=Math.hypot(A.x+vx*t-x,A.y+vy*t-y);if(d>190)continue;let s=d,dir=1;if(a!==undefined){let e=wrapA(Math.atan2(vy,vx)-a);if(!AP.ow(E)&&Math.abs(e)>Math.PI/2){dir=-1;e=wrapA(e+Math.PI)}s+=Math.abs(e)*55}if(s<bs){bs=s;best={E,dir}}}}return best},
 cand(n,E){const L=(RG.und.get(n)||[]).filter(o=>this.D||!(AP.ow(o.E)&&o.dir<0)&&(o.E.w>=1||o.E.nr));const q=L.filter(o=>o.E!==E);return q.length?q:L},
 head(E,dir,end){const P=E.pts,n=P.length;let i=(dir>0)===!end?0:n-1;const st=i?-1:1,O=P[i];let Q=O;while(i+st>=0&&i+st<n){i+=st;Q=P[i];if(Math.hypot(Q.x-O.x,Q.y-O.y)>45)break}return end?Math.atan2(O.y-Q.y,O.x-Q.x):Math.atan2(Q.y-O.y,Q.x-O.x)},
 // ---------- cena do cíle pro každou orientovanou hranu (bez otáčení a bez protisměru) ----------
 route(tg){const k=tg?Math.round(tg.x)+','+Math.round(tg.y):'';if(k===this.goal)return;this.goal=k;this.D=null;this.plan=[];this.path=null;if(!tg)return;const g=this.near(tg.x,tg.y);if(!g)return;
  if(!this.inn){this.inn=new Map();for(const E of RG.edges){(this.inn.get(E.b)||this.inn.set(E.b,[]).get(E.b)).push({E,dir:1});(this.inn.get(E.a)||this.inn.set(E.a,[]).get(E.a)).push({E,dir:-1})}}
  const D=new Float64Array(RG.edges.length*2).fill(1e15),id=o=>o.E.i*2+(o.dir>0?0:1),H=[];const push=(d,o)=>{H.push([d,o]);let i=H.length-1;while(i>0){const j=(i-1)>>1;if(H[j][0]<=H[i][0])break;[H[i],H[j]]=[H[j],H[i]];i=j}},pop=()=>{const t=H[0],l=H.pop();if(H.length){H[0]=l;for(let i=0;;){const a=2*i+1,b=a+1;let m=i;if(a<H.length&&H[a][0]<H[m][0])m=a;if(b<H.length&&H[b][0]<H[m][0])m=b;if(m===i)break;[H[i],H[m]]=[H[m],H[i]];i=m}}return t};
  for(const dir of AP.ow(g.E)?[1]:[1,-1]){const o={E:g.E,dir};D[id(o)]=0;push(0,o)}
  while(H.length){const[d,o]=pop();if(d>D[id(o)])continue;const c=d+this.cost(o.E,o.dir),st=o.dir>0?o.E.a:o.E.b;for(const q of this.inn.get(st)||[]){const u=q.E===o.E?2500:0,n=c+u;if(n<D[id(q)]){D[id(q)]=n;push(n,q)}}}
  this.D=D},
 cost(E,dir){/* v zombie režimu stejně jako zelená šipka: nejkratší cesta, bez zajížděk */return E.L*(G.zombie?(E.nr||E.w<1?1.12:1):E.nr?1.35:E.w<1?3:E.w<2.2?1.12:1)*(AP.ow(E)&&dir<0?14:1)+18+(AP.ow(E)&&dir<0?1500:0)},
 // ---------- průjezd kruhem: seznam hran až k výjezdu ----------
 lap(X,a0,want){const plan=[],opt=[];let E=X,n=E.b;for(let g=0;g<14;g++){const L=this.cand(n,E),nx=L.find(o=>o.E.ring===X.ring&&o.dir>0);for(const o of L)if(o.E.ring!==X.ring&&!(AP.ow(o.E)&&o.dir<0))opt.push({plan:plan.concat(o),s:Math.abs(wrapA(this.head(o.E,o.dir)-a0-want))+(o.E.w<X.w?.25:0)});if(!nx||nx.E===X)break;plan.push(nx);E=nx.E;n=E.b}
  opt.sort((a,b)=>a.s-b.s);return opt.length?opt[0].plan:[]},
 next(){const E=this.E,n=this.node,L=this.cand(n,E);if(!L.length)return null;if(this.plan.length){const q=this.plan.shift();if(L.some(o=>o.E===q.E))return q;this.plan=[]}
  const a0=this.head(E,this.dir,true),pf=this.pref&&performance.now()-this.prefT<12000?this.pref:0,ringIn=o=>o.dir>0&&o.E.ring&&o.E.ring!==E.ring;let best=null,bs=1e18;
  if(pf){const r=L.find(ringIn);if(r){this.plan=this.lap(r.E,a0,pf*1.5);this.pref=0;$('apHint').classList.remove('on');return r}
   for(const o of L){const t=wrapA(this.head(o.E,o.dir)-a0);if(!(AP.ow(o.E)&&o.dir<0)&&t*pf>.45&&Math.abs(t)<bs){bs=Math.abs(t);best=o}}if(best){this.pref=0;$('apHint').classList.remove('on');return best}}
  if(this.D)for(const o of L){const c=this.D[o.E.i*2+(o.dir>0?0:1)]+this.cost(o.E,o.dir)+(o.E===E?2500:0);if(c<bs){bs=c;best=o}}if(best&&bs<1e14)return best;best=null;bs=1e18;const LL=L.filter(o=>!(AP.ow(o.E)&&o.dir<0));if(!LL.length)return L[0];
  if(E.ring){const q=this.lap(E,a0,0);if(q.length){this.plan=q.slice(1);return q[0]}}
  for(const o of LL){const s=Math.abs(wrapA(this.head(o.E,o.dir)-a0))+(o.E.w<E.w-.2?.35:0)+(this.seen.get(o.E)||0)*.2;if(s<bs){bs=s;best=o}}
  if(ringIn(best))this.plan=this.lap(best.E,a0,0);if(this.seen.size>400)this.seen.clear();this.seen.set(best.E,(this.seen.get(best.E)||0)+1);return best},
 // ---------- geometrie: pruhy sousedních hran se spojí obloukem ----------
 join(pts){const P=this.path,keep=this.i+2;let A=P[P.length-1];if(P.length>keep){let c=58,tl=0;for(let i=P.length-1;i>keep;i--)tl+=Math.hypot(P[i].x-P[i-1].x,P[i].y-P[i-1].y);let nl=0;for(let i=1;i<pts.length;i++)nl+=Math.hypot(pts[i].x-pts[i-1].x,pts[i].y-pts[i-1].y);c=Math.min(c,tl*.9,nl*.45);
    const cut=(Q,rev)=>{let r=c;const q=rev?Q.reverse():Q;while(q.length>1){const l=Math.hypot(q[1].x-q[0].x,q[1].y-q[0].y);if(l>r){const f=r/l,x=q[0].x+(q[1].x-q[0].x)*f,y=q[0].y+(q[1].y-q[0].y)*f;q[0]={x,y};break}r-=l;q.shift()}return rev?q.reverse():q};
    if(c>4){const O=A,N=pts[0];cut(P,true);pts=cut(pts.slice(),false);A=P[P.length-1];const Z=P[P.length-2]||A,B=pts[0],Y=pts[1]||B,ax=A.x-Z.x,ay=A.y-Z.y,bx=B.x-Y.x,by=B.y-Y.y,cr=ax*by-ay*bx;let mx=(O.x+N.x)/2,my=(O.y+N.y)/2;
     if(Math.abs(cr)>1e-3*Math.hypot(ax,ay)*Math.hypot(bx,by)){const u=((B.x-A.x)*by-(B.y-A.y)*bx)/cr,v=((B.x-A.x)*ay-(B.y-A.y)*ax)/cr;const X=A.x+ax*u,Yy=A.y+ay*u;if(u>0&&v>0&&Math.hypot(X-A.x,Yy-A.y)<c*2.5&&Math.hypot(X-B.x,Yy-B.y)<c*2.5){mx=X;my=Yy}}
     for(let k=1;k<6;k++){const t=k/6,q=1-t;P.push({x:q*q*A.x+2*q*t*mx+t*t*B.x,y:q*q*A.y+2*q*t*my+t*t*B.y})}}}
  for(const q of pts){const l=P[P.length-1];if(Math.hypot(q.x-l.x,q.y-l.y)>1.5)P.push({x:q.x,y:q.y})}},
 extend(){let len=0;const P=this.path;for(let i=this.i+1;i<P.length;i++)len+=Math.hypot(P[i].x-P[i-1].x,P[i].y-P[i-1].y);
  for(let g=0;len<1000&&g<16;g++){const o=this.next();if(!o||this.uq)break;if(o.E===this.E){/* slepá ulice: dál až po otočce */this.uq=P[P.length-1];this.uq.a=this.head(o.E,o.dir);break}this.join(lanePts(o.E,o.dir));len+=o.E.L;this.E=o.E;this.dir=o.dir;this.node=o.dir>0?o.E.b:o.E.a}
  if(this.i>60){this.path=P.slice(this.i-1);this.i=1;this.tP=this.path;this.tI=1}},
 snap(p){const n=this.near(p.x,p.y,p.a);this.plan=[];this.uq=null;if(!n){this.path=null;return}this.E=n.E;this.dir=n.dir;this.node=n.dir>0?n.E.b:n.E.a;this.path=lanePts(n.E,n.dir).map(q=>({x:q.x,y:q.y}));if(this.path.length<2){this.path=null;return}this.i=0;this.track(p,1e9);
  /* cíl je za námi: otočit hned, když je to výrazně kratší */
  if(this.D&&!AP.ow(n.E)&&n.E.w>=1.6&&performance.now()-(this.uT||-1e5)>9000&&!(typeof ADV!=='undefined'&&(ADV.santa||ADV.bags.length))){const f=this.D[n.E.i*2+(n.dir>0?0:1)],b=this.D[n.E.i*2+(n.dir>0?1:0)];if(b<1e14&&b+900<f){this.uq={x:p.x,y:p.y,a:this.head(n.E,-n.dir),now:1};this.uT=performance.now()}}
  this.extend()},
 /* nejbližší místo na trase před námi; vrací odchylku */
 track(p,far){const P=this.path,t0=far<1e8&&this.tP===P&&this.tI===this.i?this.t:0;const i0=this.i,tc=far<1e8&&this.tP===P?this.t||0:0;let bd=1e18,bi=this.i,bt=0,s=0;for(let i=this.i;i<P.length-1&&s<far;i++){const A=P[i],B=P[i+1],vx=B.x-A.x,vy=B.y-A.y,L=Math.hypot(vx,vy)||1,t=clamp(((p.x-A.x)*vx+(p.y-A.y)*vy)/(L*L),/* po trase nikdy zpátky: jinak auto po přejetí zatáčky krouží kolem ní */i===this.i?t0:0,1),d=Math.hypot(A.x+vx*t-p.x,A.y+vy*t-p.y);if(d<bd-.5){bd=d;bi=i;bt=t}/* z rozjeté úsečky se počítá jen zbytek, jinak se za zatáčku na konci dlouhé rovinky nedohlédlo */s+=i===i0?L*(1-tc):L}this.i=bi;this.t=bt;this.tP=P;this.tI=bi;return bd},
 /* vzorky trasy po 16 px od auta dopředu */
 sample(len){const P=this.path,S=this.smp,H=16;S.length=0;let i=this.i,A=P[i],B=P[i+1];if(!B)return S;let L=Math.hypot(B.x-A.x,B.y-A.y)||1,r=this.t*L;for(let s=0;s<len;s+=H){while(r>L){r-=L;i++;A=P[i];B=P[i+1];if(!B)return S;L=Math.hypot(B.x-A.x,B.y-A.y)||1}S.push({x:A.x+(B.x-A.x)*r/L,y:A.y+(B.y-A.y)*r/L,ux:(B.x-A.x)/L,uy:(B.y-A.y)/L,s});r+=H}return this.smooth(S)},
 /* závodní stopa: vyhlazení klikaté osy silnice (dvakrát klouzavý průměr ~±64 px) */
 smooth(S){const n=S.length;for(let q=0;q<2;q++){const X=new Float64Array(n+1),Y=new Float64Array(n+1);for(let i=0;i<n;i++){X[i+1]=X[i]+S[i].x;Y[i+1]=Y[i]+S[i].y}for(let i=0;i<n;i++){const k=Math.min(4,i,n-1-i),m=2*k+1;S[i].x=(X[i+k+1]-X[i-k])/m;S[i].y=(Y[i+k+1]-Y[i-k])/m}}
  for(let i=0;i<n;i++){const A=S[Math.max(0,i-1)],B=S[Math.min(n-1,i+1)],l=Math.hypot(B.x-A.x,B.y-A.y);if(l>.01){S[i].ux=(B.x-A.x)/l;S[i].uy=(B.y-A.y)/l}}return S},
 /* auto o vůči trase: s = jak daleko, lat = bokem (+ vpravo), ov = rychlost ve směru trasy */
 rel(o){const S=this.smp;let b=null,bd=1e18;for(let i=0;i<S.length;i+=2){const d=(S[i].x-o.x)**2+(S[i].y-o.y)**2;if(d<bd){bd=d;b=S[i]}}if(!b||bd>150*150)return null;const dx=o.x-b.x,dy=o.y-b.y;return{s:b.s+dx*b.ux+dy*b.uy,lat:-dx*b.uy+dy*b.ux,ov:(o.vx||0)*b.ux+(o.vy||0)*b.uy,b}}});
/* pevná překážka pro autopilota: skutečné domy, voda; les se dá projet */
function apSol(x,y){return BLK.solid(x,y)}
/* únik ze dvora: cesta kolem domů k nejbližší silnici na mřížce 24 px */
AP.escape=function(p){const H=24,R=34,N=2*R+1,sx=p.x,sy=p.y,st=new Int8Array(N*N),from=new Int32Array(N*N).fill(-1),C=G.world.cars.filter(o=>o!==p&&(o.parked||o.wreck||Math.abs(o.v||0)<12)&&Math.hypot(o.x-sx,o.y-sy)<900),free=i=>{if(!st[i]){const x=sx+(i%N-R)*H,y=sy+((i/N|0)-R)*H;let b=apSol(x,y)||BLK.push(x,y,13);if(!b)for(const[a,c]of[[13,0],[-13,0],[0,13],[0,-13]])if(apSol(x+a,y+c)){b=1;break}if(!b)for(const o of C)if(Math.hypot(o.x-x,o.y-y)<34){b=1;break}st[i]=b?2:1}return st[i]===1},s=R*N+R,Q=[s];from[s]=s;let g=-1;
 for(let h=0;h<Q.length&&g<0;h++){const c=Q[h],cx=c%N,cy=c/N|0;for(const[a,b]of[[1,0],[-1,0],[0,1],[0,-1],[1,1],[1,-1],[-1,1],[-1,-1]]){const x=cx+a,y=cy+b;if(x<0||y<0||x>=N||y>=N)continue;const i=y*N+x;if(from[i]>=0||!free(i))continue;if(a&&b&&(!free(cy*N+x)||!free(y*N+cx)))continue;from[i]=c;Q.push(i);const wx=sx+(x-R)*H,wy=sy+(y-R)*H,t=tileAt(Math.floor(wx/T),Math.floor(wy/T));if((t===ROAD||t===BRIDGE)&&this.near(wx,wy)){g=i;break}}}
 if(g<0)return null;const L=[];for(let i=g;i!==s;i=from[i])L.push({x:sx+(i%N-R)*H,y:sy+((i/N|0)-R)*H});return L.reverse()};
AP.los=(ax,ay,bx,by)=>{const d=Math.hypot(bx-ax,by-ay),n=Math.ceil(d/14),nx=-(by-ay)/(d||1)*11,ny=(bx-ax)/(d||1)*11;for(let i=1;i<=n;i++){const x=ax+(bx-ax)*i/n,y=ay+(by-ay)*i/n;if(apSol(x+nx,y+ny)||apSol(x-nx,y-ny))return false}return true};
/* jízda po únikové cestě ke krajnici; true = řídí ona */
AP.flee=function(p,c,now){if(!(c.thr>0)&&!(this.rev>0))return false;if(this.rev>0){this.rev--;c.thr=-1;c.steer=(this.rs||1)*.9;c.ap=1;this.live=2;return true}
 if(now-(this.escT||0)>900||this.esc&&!this.esc.length){this.escT=now;this.esc=this.escape(p);/* zavřený dvůr bez výjezdu */this.shut=this.esc?0:(this.shut||0)+1;if(this.shut>3){this.shut=0;this.rescue(p);return true}}const E=this.esc;if(!E||!E.length)return false;
 while(E.length>1&&Math.hypot(E[0].x-p.x,E[0].y-p.y)<34)E.shift();let k=0;while(k<E.length-1&&k<7&&this.los(p.x,p.y,E[k+1].x,E[k+1].y))k++;
 const e=wrapA(Math.atan2(E[k].y-p.y,E[k].x-p.x)-p.a),v=Math.abs(p.v),vt=Math.abs(e)>.6?65:125;c.steer=clamp(e*1.8,-1,1);c.thr=v>vt+10?-.5:v>vt?0:1;c.ap=1;this.live=2;
 if(Math.abs(e)>1.9&&v<70){this.rev=38;this.rs=-Math.sign(e);return true}this.jamTick(p,false);return true};
/* měří se skutečný pohyb, ne tachometr: u zdi rychlost skáče */
AP.jamTick=function(p,wait){if(!this.mv||Math.hypot(p.x-this.mv.x,p.y-this.mv.y)>16){this.mv={x:p.x,y:p.y};this.stk=0}else this.stk=(this.stk||0)+1;if(this.stk<=(wait?420:70))return;
 this.stk=0;this.mv=null;this.escT=0;this.esc=null;const now=performance.now();if(!this.st0||Math.hypot(p.x-this.st0.x,p.y-this.st0.y)>190||now-this.st0.t>40000)this.st0={x:p.x,y:p.y,t:now,n:0};const n=++this.st0.n;this.out=n>1;this.rev=n%2?45:75;this.rs=n%4<2?1:-1;
 /* po několika marných pokusech zpátky do nejbližšího pruhu */if(n>5&&!wait)this.rescue(p)};
AP.rescue=function(p){let b=null,bd=1e9;const cx=Math.floor(p.x/600),cy=Math.floor(p.y/600);for(let R=1;R<4&&!b;R++)for(let j=-R;j<=R;j++)for(let i=-R;i<=R;i++)for(const E of this.cell.get((cx+i)+','+(cy+j))||[]){if(E.w<1&&!E.nr)continue;const L=lanePts(E,1);for(let q=0;q<L.length-1;q++)for(let f=0;f<1;f+=.1){const x=L[q].x+(L[q+1].x-L[q].x)*f,y=L[q].y+(L[q+1].y-L[q].y)*f,d=Math.hypot(x-p.x,y-p.y);if(d<bd&&!apSol(x,y)&&!BLK.push(x,y,14)&&!G.world.cars.some(o=>o!==p&&Math.hypot(o.x-x,o.y-y)<60)){bd=d;b={x,y,a:Math.atan2(L[q+1].y-L[q].y,L[q+1].x-L[q].x)}}}}
 if(!b)return;p.x=b.x;p.y=b.y;p.a=b.a;p.v=p.vx=p.vy=0;this.path=this.esc=this.st0=null;this.rev=0;this.out=false;this.resc=(this.resc||0)+1;toast('🚋 Autopilot: zpátky na silnici')};
/* bod na silnici před autem ve vzdálenosti len: po trase autopilota, jinak nejrovnějším směrem dál */
AP.ahead=function(p,len){this.prep();const walk=(P,i,len)=>{for(;i<P.length-1;i++){const l=Math.hypot(P[i+1].x-P[i].x,P[i+1].y-P[i].y);if(l>=len)return{x:P[i].x+(P[i+1].x-P[i].x)*len/l,y:P[i].y+(P[i+1].y-P[i].y)*len/l};len-=l}return len};
 if(this.live===1&&this.path&&this.path.length>this.i+2){const r=walk(this.path,this.i+1,len);if(typeof r==='object')return r;if(r<len*.45)return this.path[this.path.length-1]}
 const n=this.near(p.x,p.y,p.a);if(!n)return null;let E=n.E,dir=n.dir,L=lanePts(E,dir),b=0,bd=1e18;for(let i=0;i<L.length;i++){const d=Math.hypot(L[i].x-p.x,L[i].y-p.y)-((L[i].x-p.x)*Math.cos(p.a)+(L[i].y-p.y)*Math.sin(p.a)>0?60:0);if(d<bd){bd=d;b=i}}
 for(let g=0;g<14;g++){const r=walk(L,b,len);if(typeof r==='object')return r;const end=L[L.length-1];len=r;const a=this.head(E,dir,true),C=this.cand(dir>0?E.b:E.a,E).filter(o=>o.E!==E&&!(AP.ow(o.E)&&o.dir<0));if(!C.length)return end;let o=null,s=9;for(const c of C){const q=Math.abs(wrapA(this.head(c.E,c.dir)-a))+(c.E.w<E.w-.2?.25:0);if(q<s){s=q;o=c}}E=o.E;dir=o.dir;L=lanePts(E,dir);b=0}return L[0]};
/* souboj s bossem: cíl trasy se posouvá jen občas (přepočet celé sítě je drahý) */
AP.bossGoal=function(b,now){const q=this.bg;if(!q||q.b!==b||now-q.t>1500&&Math.hypot(q.x-b.x,q.y-b.y)>160)this.bg={b,x:b.x,y:b.y,t:now,k:'boss'};return this.bg};
/* blízko bosse krouží kolem něj; když mu dům stojí v cestě, jede dál po silnici */
AP.circle=function(p,c,b){const d=Math.hypot(b.x-p.x,b.y-p.y);if(d>470)return false;const R=b.king?330:b.zb===2?250:215,a0=Math.atan2(p.y-b.y,p.x-b.x);let q=null;
 for(const s of[this.cs||1,-(this.cs||1)]){for(const k of[.95,.6,.35]){const x=b.x+Math.cos(a0+k*s)*R,y=b.y+Math.sin(a0+k*s)*R;if(!apSol(x,y)&&tileAt(Math.floor(x/T),Math.floor(y/T))!==WATER&&this.los(p.x,p.y,x,y)){q={x,y};this.cs=s;break}}if(q)break}
 if(!q)return false;const e=wrapA(Math.atan2(q.y-p.y,q.x-p.x)-p.a),v=Math.abs(p.v);this.live=2;this.out=false;c.ap=1;
 if(this.rev>0){this.rev--;c.thr=-1;c.steer=-Math.sign(e||1)*.9;return true}
 const vt=Math.abs(e)>1.2?110:Math.abs(e)>.6?160:235;c.steer=clamp(e*1.9,-1,1);c.thr=v>vt+15?-.4:v>vt?.1:1;if(Math.abs(e)>2.1&&v<60){this.rev=34;return true}this.jamTick(p,false);return true};
function apOn(){return isTouch&&SAVE.autopilot!==false&&U0&&RG&&RG.edges.length}
function autopilot(p,c,A){const now=performance.now(),man=(A.r?1:0)-(A.l?1:0);AP.live=0;if(p.air)return c;AP.prep();
 for(const k of['l','r']){if(A[k]){if(!AP.hold[k])AP.hold[k]=now}else if(AP.hold[k]){const dur=now-AP.hold[k];AP.hold[k]=0;AP.path=null;if(dur<200){AP.pref=k==='r'?1:-1;AP.prefT=now;const h=$('apHint');h.textContent=k==='r'?'➡ Na další křižovatce DOPRAVA':'⬅ Na další křižovatce DOLEVA';h.classList.add('on')}}}
 if(AP.pref&&now-AP.prefT>12000){AP.pref=0;$('apHint').classList.remove('on')}
 AP.goalTick(G.world,p);const BT=ZB.tg(),GT=BT?AP.bossGoal(BT,now):navTarget();AP.route(GT);if(man){AP.path=null;AP.relT=now;AP.stk=0;c.steer=man;return c}
 if(BT&&c.thr>0&&AP.circle(p,c,BT)){AP.path=null;return c}
 if(!AP.path)AP.snap(p);{const tl=tileAt(Math.floor(p.x/T),Math.floor(p.y/T)),no=!AP.path||AP.path.length<2;if(tl===ROAD||tl===BRIDGE)AP.out=false;else if(no)AP.out=true;else if(!AP.out&&now-(AP.chk||0)>300){AP.chk=now;const q=AP.path[Math.min(AP.path.length-1,AP.i+1)],A=AP.path[AP.i],vx=q.x-A.x,vy=q.y-A.y,f=clamp(((p.x-A.x)*vx+(p.y-A.y)*vy)/(vx*vx+vy*vy||1),0,1);if(!AP.los(p.x,p.y,A.x+vx*f,A.y+vy*f))AP.out=true}
  if(AP.out){if(AP.flee(p,c,now)){AP.path=null;return c}if(no){c.steer=man;return c}}}
 if(AP.track(p,260+Math.abs(p.v)*.5)>T*2.2){AP.snap(p);if(!AP.path||AP.path.length<2)return c}AP.extend();
 const st=p.st,F=st.id&&typeof perf==='function'?perf(st.id):{h:1},v=Math.abs(p.v),grip=st.grip*F.h,lat=(520+grip*50)*.95,turn=st.turn*.92*Math.min(1.25,F.h),dec=st.acc*1.5,S=AP.sample(240+v*1.1+v*v/(2*dec));
 // otočka: vlevo přes ruční brzdu, dokud auto nemíří zpátky
 if(AP.uq&&c.thr>0){const ud=AP.uq.now?0:Math.hypot(AP.uq.x-p.x,AP.uq.y-p.y);if(AP.ut||ud<70+v*.12){AP.ut=(AP.ut||0)+1;const e=wrapA(AP.uq.a-p.a);c.ap=1;if(Math.abs(e)<.45||AP.ut>260){AP.ut=0;AP.uq=null;AP.path=null;AP.snap(p);return c}
   c.steer=-1;if(v>150)c.thr=-.8;else if(v>70)c.hb=true;else c.thr=.8;return c}}else AP.ut=0;
 if(S.length<5){if(AP.uq&&c.thr>0){const e=wrapA(Math.atan2(AP.uq.y-p.y,AP.uq.x-p.x)-p.a);c.steer=clamp(e*2,-1,1)}return c}AP.live=1;
 // rychlost podle zatáček před námi (a času na brzdění)
 let vt=1e9,Rn=1e9;if(AP.uq)vt=Math.sqrt(130*130+2*dec*Math.max(0,Math.hypot(AP.uq.x-p.x,AP.uq.y-p.y)-90));for(let i=0;i<S.length-6;i+=2){const da=Math.abs(wrapA(Math.atan2(S[i+6].uy,S[i+6].ux)-Math.atan2(S[i].uy,S[i].ux)));if(da<.06)continue;const Rr=96/da;if(S[i].s<150)Rn=Math.min(Rn,Rr);const vc=Math.max(125,Math.min(Math.sqrt(lat*Rr),Rr*turn*.92)*(Rr<130?1.3:1));vt=Math.min(vt,Math.sqrt(vc*vc+2*dec*Math.max(0,S[i].s-10)))}
 // provoz: neubírat, ale najít mezeru – pro 11 bočních odstupů se spočte, kde by auto za chvíli potkalo ostatní
 {const hw=(p.Wd||20)*.5,L=[];AP.avoid=null;for(const o of G.world.cars){if(o===p||o.kind==='net')continue;const r=AP.rel(o);if(!r||r.s<-40||r.s>420+v*.5)continue;const cl=v-r.ov;if(r.s>70&&cl<15)continue;const tc=Math.max(0,(r.s-(p.L+o.L)*.5)/Math.max(30,cl));if(tc>2.4)continue;L.push({lat:r.lat,need:hw+(o.Wd||20)*.5+9,tc,s:r.s,o})}
  const cur=AP.off||0,ok=k=>{let c=0;for(const i of[3,7,12,18]){const q=S[i];if(!q)break;const qx=q.x-q.uy*k,qy=q.y+q.ux*k,tl=tileAt(Math.floor(qx/T),Math.floor(qy/T));if(apSol(qx,qy)||tl===WATER)c+=9;else if(tl!==ROAD&&tl!==BRIDGE)c+=.9}return c};
  /* v zombie režimu sbírat lékárničky, munici a nitro ležící u trasy */const PK=[];p.ctlAP=1;if(G.zombie&&G.world.pickups){const lo=1-p.hp/p.maxhp;for(const o of G.world.pickups){const g=o.k==='hp'?(lo>.08?.5+3*lo:0):o.k==='ammo'?.55:.25;if(!g)continue;const r=AP.rel(o);if(r&&r.s>10&&r.s<330+v*.3&&Math.abs(r.lat)<125)PK.push([r.lat,g*(r.s<220?1.3:1)])}}
  let best=0,bs=1e9,hit=0;for(let m=-5;m<=5;m++){const k=m*17;let c=Math.abs(k)*.011+Math.abs(k-cur)*.006,h=0;for(const q of PK){const d=Math.abs(q[0]-k);if(d<60)c-=q[1]*(1-d/60)}if(L.length)for(const o of L){const d=Math.abs(o.lat-k);if(d<o.need){c+=6/(.35+o.tc);h=Math.max(h,1/(.1+o.tc))}else if(d<o.need+14)c+=.25}if(k)c+=ok(k);if(c<bs){bs=c;best=k;hit=h}}
  AP.jam=hit>1.7;AP.off=cur+(best-cur)*(best?.11:.05)}
 // bod před autem: v ostrém oblouku blíž, aby auto neřezalo kruh
 let la=clamp(38+v*.27,42,200);for(;;){const q=S[Math.min(S.length-1,Math.round(la/16))],dx=q.x-S[0].x,dy=q.y-S[0].y,l=Math.hypot(dx,dy)||1;let m=0;for(const a of S){if(a.s>la)break;m=Math.max(m,Math.abs((a.x-S[0].x)*dy-(a.y-S[0].y)*dx)/l)}if(m<9||la<=42)break;la*=.82}
 // bod uvnitř nejmenšího poloměru otáčení je nedosažitelný (auto by kolem něj kroužilo) -> mířit dál
 {const Rm=100/turn*1.08;for(let g=0;g<9;g++){const q=S[Math.min(S.length-1,Math.max(2,Math.round(la/16)))],e=wrapA(Math.atan2(q.y-p.y,q.x-p.x)-p.a),k=Math.sign(e)||1;if(Math.hypot(q.x-(p.x-Math.sin(p.a)*k*Rm),q.y-(p.y+Math.cos(p.a)*k*Rm))>=Rm)break;la+=20}}
 const q=S[Math.min(S.length-1,Math.max(2,Math.round(la/16)))];let tx=q.x-q.uy*AP.off,ty=q.y+q.ux*AP.off;
 if(GT&&!BT){const gd=Math.hypot(GT.x-p.x,GT.y-p.y),bag=AP.tgt&&AP.tgt.bag&&GT.k===AP.tgt.k;if(gd<(bag?330:200)){let fr=true;for(let i=1;i<8&&fr;i++)if(apSol(p.x+(GT.x-p.x)*i/8,p.y+(GT.y-p.y)*i/8))fr=false;const ga=Math.abs(wrapA(Math.atan2(GT.y-p.y,GT.x-p.x)-p.a));if(fr&&ga<1.9&&gd>30){tx=GT.x;ty=GT.y;if(ga>.5)vt=Math.min(vt,150)}}
  if(!bag&&!G.zombie&&!(GT.k==null&&G.mode!=='roam')){if(gd<88||AP.hold2)vt=0;else vt=Math.min(vt,Math.sqrt(60*60+2*dec*Math.max(0,gd-80)))}}
 /* povolená rychlost neskáče nahoru uprostřed zatáčky */if(vt>0){vt=Math.min(vt,(AP.vm||0)>60?AP.vm+5:1e9);AP.vm=vt>2000?0:vt}else AP.vm=0;
 const err=wrapA(Math.atan2(ty-p.y,tx-p.x)-p.a),d=Math.max(30,Math.hypot(tx-p.x,ty-p.y));
 const yaw=Math.abs(err)>1.3?Math.sign(err)*9:2*Math.max(v,45)*Math.sin(err)/d;c.steer=clamp(yaw/(turn*clamp(v/100,.4,1)*(1-.35*clamp((v-130)/420,0,1)))*1.12,-1,1)*clamp((now-(AP.relT||-1e4))/350,.25,1);
 // smyk do ostré zatáčky: krátká ruční brzda, zadek vyletí a auto se dotočí bez brzdění
 {AP.dr=Math.abs(err)<.25?Math.max(0,(AP.dr||0)-1):AP.dr||0;if(c.thr>0&&v>165&&Math.abs(err)>.42&&Math.abs(err)<1.9&&Rn<150&&AP.dr<22&&!(p.z>0)){AP.dr++;c.hb=true}}
 if(Math.abs(err)>1.2){vt=Math.min(vt,105);if(c.thr>0&&v>120&&Math.abs(err)>1.7)c.hb=true}
 // krouží kolem ostré odbočky (jede, ale nikam nedojede): couvnout a zkusit to pomalu
 {const O=AP.orb;/* měří se jen skutečné točení; při couvání a pomalém nájezdu ne, jinak by se couvalo pořád dokola */if(!O||c.thr<=0||AP.rev>0||AP.slow>now||Math.hypot(p.x-O.x,p.y-O.y)>190)AP.orb={x:p.x,y:p.y,t:now,q:0,a:p.a};else if((O.q+=Math.abs(wrapA(p.a-O.a)),O.a=p.a,now-O.t>5000&&O.q>4||now-O.t>2200&&O.q>4.9&&!(AP.E&&AP.E.ring))&&v>40&&vt>0){AP.orb=null;AP.rev=50;AP.slow=now+4500;AP.uq=null}if(AP.slow>now)vt=Math.min(vt,58)}
 // kroužení na místě: couvnout a najet znovu
 AP.spin=Math.abs(err)<.2?0:(AP.spin||0)+wrapA(p.a-(AP.la0??p.a));AP.la0=p.a;if(Math.abs(AP.spin)>7.5&&!(AP.rev>0)){AP.spin=0;AP.rev=50}
 if(G.zombie&&vt>0)vt=Math.min(vt,Rn<220?190:260);if(AP.jam&&vt>0)vt=Math.min(vt,Math.max(60,v*.9));if(c.thr>0){if(vt<=0){c.thr=v>12?-1:0;c.ap=1;AP.stk=0;AP._vt=0;return c}if(v>vt+6)c.thr=-clamp((v-vt)/70,.12,1);else if(v>vt-8)c.thr=.15;c.ap=1;
  // zaseknutí: kousek couvnout a najet znovu
  if(AP.rev>0){AP.rev--;c.thr=-1;c.steer=-Math.sign(err||1)*(Math.abs(err)>.25?1:.3)*(AP.rs||1);if(!AP.rev)AP.rs=1;AP.path=null;AP.uq=null;AP.ut=0}else AP.jamTick(p,G.world.cars.some(o=>{if(o===p||o.wreck||o.parked)return false;const r=AP.rel(o);return r&&r.s>0&&r.s<95&&Math.abs(r.lat)<26}))}
 AP._vt=vt;AP._c=c.thr;return c}
/* automatická brzda: když jede autopilot, hlídá jen zdi na skutečné trase (auta objíždí), jinak směr jízdy */
function autoBrake(p,c){if(AP.live===2||SAVE.abrake===false||!G.world||p.v<20||c.thr<0){AB.on=false;return c}const w=G.world,v=p.v,ha=p.a+(c.steer||0)*.22,ca=Math.cos(ha),sa=Math.sin(ha),nx=-sa,ny=ca,hw=(p.Wd||20)*.55,look=Math.min(520,p.L*.5+v*1.05+30),live=AP.live&&AP.smp.length>4;let dmin=1e9;
 const sol=apSol;
 if(live){for(const q of AP.smp){if(q.s<p.L*.5)continue;if(q.s>look)break;let h=0;for(const o of[-hw,0,hw]){const k=o+(AP.off||0);if(sol(q.x-q.uy*k,q.y+q.ux*k))h++}if(h>1){dmin=q.s-p.L*.5;break}}}
 else for(let d=p.L*.5;d<look;d+=12){for(const o of[-hw,0,hw])if(sol(p.x+ca*d+nx*o,p.y+sa*d+ny*o)){dmin=Math.min(dmin,d-p.L*.5);break}if(dmin<1e9)break}
 if(!live)for(const o of w.cars){if(o===p||o.kind==='net')continue;const dx=o.x-p.x,dy=o.y-p.y,fw=dx*ca+dy*sa,lat=Math.abs(-dx*sa+dy*ca),ov=(o.vx||0)*ca+(o.vy||0)*sa;
  if(fw<0||fw>look||lat>hw+(o.Wd||20)*.6)continue;const rel=v-Math.max(0,ov);if(rel<=10)continue;const dd=fw-p.L*.5-(o.L||40)*.5;if(dd<dmin)dmin=dd}
 if(dmin>=1e9){AB.on=false;return c}const dec=(p.st.acc||200)*1.7,vs=Math.sqrt(Math.max(0,2*dec*Math.max(0,dmin-14)))+28;
 if(v>vs){c.thr=v>vs+40?-1:-.5;AB.on=true;AB.t=performance.now()}else if(v>vs*.85&&c.thr>0){c.thr=0;AB.on=true}else AB.on=false;return c}
