/* ZBRANĚ A TRIKY: řetězový blesk, oheň zpod auta, pily, miny, ohnivé nitro. Kulky i blesky kreslí jedna síť (1 vykreslovací volání).
   Úrovně: zbraně SAVE.wup (jako kulomet), triky SAVE.sk (vln, mine, nfi). */
/* MUNICE v zombie režimu: každá zbraň má omezené náboje, došly = přepne se další, došlo všechno = narážet a sbírat bedny */
const MUN={ST:{mg:250,rpg:6,gren:8,tesla:30,flame:110},MX:{mg:500,rpg:15,gren:20,tesla:80,flame:300},PK:{mg:75,rpg:3,gren:4,tesla:12,flame:45},
 on(){return!!G.zombie&&!G.vs},
 a(){const Z=G.zombie;if(!Z.am){Z.am={};for(const k of wpnList())Z.am[k]=this.ST[k]}return Z.am},
 n(k){return this.on()?this.a()[k]|0:1e9},
 /* další zbraň s náboji po té současné */
 next(){const L=wpnList(),i=L.indexOf(SAVE.wpn);for(let j=1;j<L.length;j++){const k=L[(i+j)%L.length];if(this.n(k)>0)return k}return null},
 set(k){SAVE.wpn=k;save();wpnUI()},
 /* před výstřelem: false = není čím střílet */
 ok(){if(!this.on())return true;wpnInit();if(this.n(SAVE.wpn)>0)return true;const k=this.next();if(k){floatMsg('🔁 '+WPN[SAVE.wpn].n+' prázdný → '+WPN[k].n,1.6);this.set(k);return true}
  const t=performance.now();if(t>(this.mt||0)){this.mt=t+4000;floatMsg('⚠ BEZ MUNICE! Narážej a sbírej bedny',2);Snd.tone&&Snd.tone(180,90,.2,'square',.12)}return false},
 use(){if(!this.on())return;const A=this.a();A[SAVE.wpn]=Math.max(0,(A[SAVE.wpn]|0)-1)},
 give(k,m){const A=this.a(),old=A[k]|0;A[k]=Math.min(this.MX[k],old+Math.round(this.PK[k]*(m||1)));if((A[SAVE.wpn]|0)<=0)this.set(k)},
 /* bedna: hlavně do kulometu, jinak náhodná zbraň (i nová, do konce hry) */
 box(){wpnInit();const Z=G.zombie,k=R()<(this.n('mg')<150?.75:.45)?'mg':pick(['rpg','gren','tesla','flame']);if(!wpnList().includes(k))(Z.tw=Z.tw||[]).push(k);const o=this.n(k);this.give(k);floatMsg('📦 '+WPN[k].n+' +'+(this.n(k)-o),1.4)},
 drop(w,x,y,n){for(let i=0;i<n;i++)w.pickups.push({x:x+rr(-70,70),y:y+rr(-70,70),k:'ammo',t:0})},
 /* když dochází, bedny se objevují poblíž */
 tick(w,p,dt){if(!this.on()||(this.ct=(this.ct||0)-dt)>0)return;this.ct=2.5;let s=0;for(const k of wpnList())s+=this.n(k)/this.ST[k];if(s>.5)return;if(w.pickups.filter(k=>k.k==='ammo'&&Math.hypot(k.x-p.x,k.y-p.y)<900).length>=3)return;const q=zSpot(p,260,520);if(q){const r=roadNear(q.x,q.y);w.pickups.push({x:r.x,y:r.y,k:'ammo',t:0})}}};
const ARM={F:[],M:[],Z:[],own:{tesla:1,flame:1},
 lv(w,k){return((SAVE.wup||{})[w]||{})[k]|0},
 /* obtížnost 0–1 podle úrovně hráče: od 3. úrovně houstnou a sílí zombie, naplno na 30. */
 pow(){return clamp(((SAVE.lvl||1)-3)/27,0,1)},
 /* výdrž zombie roste dál i po 30. úrovni: 10 → ×1,9, 20 → ×3,8, 30 → ×6,7, 38 → ×9,7, 50 → ×15 (plný kulomet má ×8) */
 hpK(){const x=clamp((SAVE.lvl||1)-3,0,60);return 1+.09*x+.0045*x*x},
 bossK(k){return 1+(this.hpK()-1)*(k?.55:1)},
 /* kolik ubírají hráči; naražení a vlna zůstávají užitečné */
 dmK(){return 1+clamp((SAVE.lvl||1)-3,0,60)*.11},rmK(){return Math.sqrt(this.hpK())},
 foes(w,p,x,y,r){const L=[];if(G.zombie)for(const z of w.peds)if(z.zombie&&!z.dead){const d=Math.hypot(z.x-x,z.y-y)-(z.scl>2.5?z.scl*3:0);if(d<r)L.push([d,z])}for(const c of w.cars){if(c===p||!(c.zcar&&!c.wreck||aimHostile(c,p)))continue;const d=Math.hypot(c.x-x,c.y-y)-(c.L||40)*.4;if(d<r)L.push([d,c])}return L},
 hurt(w,t,d,how){if(t.zombie){t.hp-=d;t.hitT=.1;if(t.hp<=0)zKill(w,t,how||'gun')}else if(t.kind==='net'){if(G.vs)vsHit(t,d)}else{hurt(t,d);t.lastBy='P';t.hitT=.12}},
 // ---------- řetězový blesk ----------
 tesla(w,p,a){const rng=wu('tesla','rad'),n=wu('tesla','cnt'),D=wu('tesla','dmg'),hit=new Set(),ca=Math.cos(p.a),sa=Math.sin(p.a);let x=p.x+ca*p.L*.2,y=p.y+sa*p.L*.2,h=20,d=D,k=0;
  for(;k<n;k++){let b=null,bs=1e9;for(const[q,t]of this.foes(w,p,x,y,k?rng*.55:rng)){if(hit.has(t))continue;let s=q;if(!k)s*=1+Math.abs(wrapA(Math.atan2(t.y-y,t.x-x)-a))*.5;if(t.boss)s*=.6;if(s<bs){let ok=1;for(let i=1;i<6;i++)if(BLK.solid(x+(t.x-x)*i/6,y+(t.y-y)*i/6)){ok=0;break}if(ok){bs=s;b=t}}}
   if(!b)break;hit.add(b);const th=b.zombie?9*(b.scl||1):13;this.Z.push({x,y,h,X:b.x,Y:b.y,H:th,t:0,l:.2+k*.012,s:Math.random()*99,w:k?1:1.35});x=b.x;y=b.y;h=th;sparks(w,x,y,5,'#8fd8ff');if(b.zombie&&!b.heavy&&!b.latch){b.down=Math.max(b.down||0,.35);b.kvx=b.kvy=0}this.hurt(w,b,b.zombie?d:d*.45,'gun');d*=.9}
  if(!k){/* nikdo v dosahu: krátký výboj do země */const X=x+Math.cos(a)*110,Y=y+Math.sin(a)*110;this.Z.push({x,y,h,X,Y,H:2,t:0,l:.14,s:Math.random()*99,w:.8})}
  if(this.Z.length>40)this.Z.splice(0,this.Z.length-40);Snd.nz&&Snd.nz(.16,'highpass',2600,k?.32:.14);Snd.tone&&Snd.tone(k?1300:700,90,.16,'sawtooth',k?.09:.04);return .42},
 // ---------- oheň zpod auta ----------
 flame(w,p){const r=wu('flame','rad'),D=wu('flame','dmg');this.fo=.2;this.fr=r;for(const[,t]of this.foes(w,p,p.x,p.y,r)){t.brn=1.6;this.hurt(w,t,t.zombie?D:D*.4,'gun')}this.drop(p,wu('flame','len'),D*.6);if((this.fs=(this.fs||0)-1)<=0){this.fs=3;Snd.nz&&Snd.nz(.34,'lowpass',700,.2)}return .1},
 drop(p,l,d){const L=this.F[this.F.length-1],x=p.x-Math.cos(p.a)*p.L*.45,y=p.y-Math.sin(p.a)*p.L*.45;if(L&&Math.hypot(L.x-x,L.y-y)<34)return;this.F.push({x,y,l,t:0,d,q:0,e:0});if(this.F.length>(isTouch?14:26))this.F.shift()},
 hit(x,y){const n=performance.now();if(n<(this.ht||0)||!FX3.add)return;this.ht=n+35;FX3.add({k:3,x,y:this.gh(x,y)+13,z:y,s:9,e:19,t:0,l:.07,r:Math.random()*6,f:14,a:.9})},
 gh(x,y){try{return TERR.on&&TERR.ready?TERR.h(x,y):0}catch(e){return 0}},
 tick(w,p,dt){MUN.tick(w,p,dt);if(w!==this.w){this.w=w;this.F.length=this.M.length=this.Z.length=0;this.fo=0}
  this.fo=Math.max(0,(this.fo||0)-dt);const v=Math.hypot(p.vx,p.vy);
  /* ohnivé nitro */const nf=SK.lv('nfi');if(nf&&p.boost&&!p.air&&v>80)this.drop(p,[0,2,3.5,5][nf],[0,10,16,24][nf]);
  for(let i=this.F.length-1;i>=0;i--){const f=this.F[i];f.t+=dt;if(f.t>f.l){this.F.splice(i,1);continue}if((f.q-=dt)<=0){f.q=.2;for(const[,t]of this.foes(w,p,f.x,f.y,40)){t.brn=1.2;this.hurt(w,t,(t.zombie?f.d:f.d*.4)*2,'gun')}}}
  /* miny: padají za auto, jen když je kdo za námi */const ml=SK.lv('mine');if(ml&&!p.air&&v>40&&(G.zombie||w.cars.some(c=>aimHostile(c,p)&&Math.hypot(c.x-p.x,c.y-p.y)<600))&&(this.mt=(this.mt||0)-dt)<=0){this.mt=[0,5,3.6,2.4][ml];this.M.push({x:p.x-Math.cos(p.a)*p.L*.8,y:p.y-Math.sin(p.a)*p.L*.8,t:0});if(this.M.length>8)this.M.shift()}
  for(let i=this.M.length-1;i>=0;i--){const m=this.M[i];m.t+=dt;if(m.t>25){this.M.splice(i,1);continue}if(m.t<.6||((m.c=(m.c||0)+1)&3))continue;if(this.foes(w,p,m.x,m.y,46).length){this.M.splice(i,1);blast(w,m.x,m.y,[0,105,125,150][ml||1],[0,80,115,160][ml||1])}}},
 /* proužky větru a ztmavené okraje: rychlost je vidět, i když auto jede klidněji */
 wind(c,W,H,R,w){const p=w.player,on=p&&!p.air&&(G.mode==='roam'||G.mode==='race'),sd=on?Math.hypot(p.vx,p.vy)/zsp():0,k=clamp((sd-250)/420,0,1)+(on&&p.boost?.35:0);let v=this.vg;if(!v){v=this.vg=document.createElement('div');v.style.cssText='position:fixed;inset:0;z-index:7;pointer-events:none;opacity:0;transition:opacity .35s;background:radial-gradient(ellipse 75% 70% at 50% 48%,transparent 55%,rgba(4,6,12,.62) 100%)';document.body.appendChild(v)}const o=Math.round(Math.min(1,k)*8)/8;if(o!==this.vo)v.style.opacity=this.vo=o;if(k<=.02)return;
  const top=R.camMode==='top',n=Math.round((isTouch?10:18)*Math.min(1.3,k)+3),t=performance.now()/1000,L=this.wl||(this.wl=Array.from({length:26},()=>({a:Math.random(),s:.8+Math.random()*.7,f:Math.random(),w:Math.random()})));c.save();c.lineCap='round';
  for(let i=0;i<n;i++){const q=L[i],f=(q.f+t*q.s*(1.5+k))%1,a=Math.min(.62,.26+k*.34)*Math.sin(f*Math.PI);c.strokeStyle='rgba(235,244,255,'+a.toFixed(3)+')';c.lineWidth=1+q.w*1.6;c.beginPath();
   if(top){const e=q.a<.5?q.a*.34:1-(1-q.a)*.34,x=e*W,y=(f*1.3-.15)*H,l=H*(.05+.09*k);c.moveTo(x,y);c.lineTo(x,y+l)}
   else{/* od úběžníku ke krajům */const A=q.a*6.2832,r0=.4+f*.5,r1=r0+.08+.13*k,X=W/2,Y=H*.42,D=Math.hypot(W,H)*.5,ca=Math.cos(A)*D*(W>H?1:.72),sa=Math.sin(A)*D;c.moveTo(X+ca*r0,Y+sa*r0);c.lineTo(X+ca*r1,Y+sa*r1)}c.stroke()}
  c.restore()},
 // ---------- kreslení ----------
 init(R){const T3=THREE,N=this.N=isTouch?420:900,g=this.g=new T3.BufferGeometry(),A=(n,k)=>{const a=new T3.BufferAttribute(new Float32Array(N*4*k),k);a.setUsage(T3.DynamicDrawUsage);g.setAttribute(n,a);return a.array};this.aP=A('position',3);this.aU=A('aU',2);this.aC=A('aC',4);const I=new Uint16Array(N*6);for(let i=0;i<N;i++)I.set([0,1,2,2,1,3].map(q=>q+i*4),i*6);g.setIndex(new T3.BufferAttribute(I,1));
  /* u = 0 ocas … 1 hlava, v = −1…1 napříč; aC.a = síla, blesk má u záporné (bez ocasu) */
  const m=this.m=new T3.ShaderMaterial({transparent:true,depthWrite:false,blending:T3.CustomBlending,blendSrc:T3.OneFactor,blendDst:T3.OneMinusSrcAlphaFactor,side:T3.DoubleSide,vertexShader:'attribute vec2 aU;attribute vec4 aC;varying vec2 vU;varying vec4 vC;void main(){vU=aU;vC=aC;gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);}',
   fragmentShader:'varying vec2 vU;varying vec4 vC;void main(){float d=abs(vU.y),l=1.;if(vU.x>=0.){float h=smoothstep(1.,.86,vU.x);l=vU.x*vU.x*h;d/=mix(.45,1.,smoothstep(0.,.8,vU.x));}float g=max(0.,1.-d);float c=smoothstep(.52,.92,g);float a=(g*g*.55+c)*l*vC.a;if(a<.004)discard;a=min(1.,a);gl_FragColor=vec4(mix(vC.rgb*vC.rgb,vec3(1.),c*c*.32)*1.15,1.);\n#include <colorspace_fragment>\ngl_FragColor=vec4(gl_FragColor.rgb*a,a*.75);}'});m.userData.noTerr=true;
  this.b=new T3.Mesh(g,m);this.b.frustumCulled=false;this.b.renderOrder=7;R.scene.add(this.b);
  /* mina: vlastní malý model */
  const c1=new T3.CylinderGeometry(6,7.5,3.4,12),c2=new T3.SphereGeometry(2.4,8,6),m1=new T3.MeshStandardMaterial({color:0x33383d,metalness:.5,roughness:.5}),m2=this.ml=new T3.MeshBasicMaterial({color:0xff2a1a});this.mm=Array.from({length:8},()=>{const q=new T3.Group(),t=new T3.Mesh(c2,m2);t.position.y=2.4;q.add(new T3.Mesh(c1,m1),t);q.visible=false;R.scene.add(q);return q});
  this.E=new T3.Vector3()},
 /* pásek natočený ke kameře */
 quad(x,y,z,X,Y,Z,w,W,u,U,r,g,b,a){if(this.n>=this.N)return;const c=this.cp,dx=X-x,dy=Y-y,dz=Z-z,ex=c.x-X,ey=c.y-Y,ez=c.z-Z;let nx=dy*ez-dz*ey,ny=dz*ex-dx*ez,nz=dx*ey-dy*ex;const l=Math.hypot(nx,ny,nz)||1;nx/=l;ny/=l;nz/=l;const i=this.n++,P=this.aP,V=this.aU,C=this.aC;let o=i*12;
  P[o++]=x-nx*w;P[o++]=y-ny*w;P[o++]=z-nz*w;P[o++]=x+nx*w;P[o++]=y+ny*w;P[o++]=z+nz*w;P[o++]=X-nx*W;P[o++]=Y-ny*W;P[o++]=Z-nz*W;P[o++]=X+nx*W;P[o++]=Y+ny*W;P[o]=Z+nz*W;o=i*8;V[o++]=u;V[o++]=-1;V[o++]=u;V[o++]=1;V[o++]=U;V[o++]=-1;V[o++]=U;V[o]=1;o=i*16;for(let k=0;k<4;k++){C[o++]=r;C[o++]=g;C[o++]=b;C[o++]=a}},
 bolt(q){const k=q.t/q.l,a=(1-k)*(.75+Math.random()*.25),N=Math.max(4,Math.min(11,Math.hypot(q.X-q.x,q.Y-q.y)/24|0)),g0=this.gh(q.x,q.y)+q.h,g1=this.gh(q.X,q.Y)+q.H,L=Math.hypot(q.X-q.x,q.Y-q.y)||1,px=-(q.Y-q.y)/L,py=(q.X-q.x)/L,sd=Math.floor(q.t/.04)*7.3+q.s,rn=i=>{const s=Math.sin(i*12.9898+sd*78.233)*43758.5453;return(s-Math.floor(s))*2-1};let x=q.x,y=q.y,z=g0;
  for(let i=1;i<=N;i++){const f=i/N,e=i<N?Math.min(17,L*.11):0,j=rn(i)*e,X=q.x+(q.X-q.x)*f+px*j,Y=q.y+(q.Y-q.y)*f+py*j,Z=g0+(g1-g0)*f+Math.sin(f*3.14)*8+rn(i+40)*e*.4;this.quad(x,z,y,X,Z,Y,5.2*q.w,5.2*q.w,-1,-1,.08,.36,1,a);if(i<N&&rn(i+80)>.45){const b=rn(i+9)*26;this.quad(X,Z,Y,X+px*b+(q.X-q.x)/L*16,Z-6,Y+py*b+(q.Y-q.y)/L*16,3.2,.6,-1,-1,.08,.32,1,a*.7)}x=X;y=Y;z=Z}},
 render(R,w,cock,H,dt){if(!this.g)this.init(R);this.cp=R.cam.position;this.n=0;const PL=w.player,lv=this.lv('mg','dmg'),MC=[[1,.5,.07],[1,.32,.04],[1,.13,.05],[.1,.6,1]][lv],top=R.camMode==='top',W=top?3.4:2.6;
  for(const b of w.bullets){if(b.ex)continue;if(cock&&PL&&Math.hypot(b.x-PL.x,b.y-PL.y)<110)continue;const l=Math.hypot(b.vx,b.vy)||1,ux=b.vx/l,uy=b.vy/l,ln=b.own?30:40+lv*5,X=b.x+ux*7,Y=b.y+uy*7,x=b.x-ux*ln,y=b.y-uy*ln,C=b.own?[1,.12,.08]:MC,h=cock?H:0;this.quad(x,h||this.gh(x,y)+12,y,X,h||this.gh(X,Y)+12,Y,W,W,0,1,C[0],C[1],C[2],1.15)}
  for(let i=this.Z.length-1;i>=0;i--){const q=this.Z[i];q.t+=dt;if(q.t>q.l){this.Z.splice(i,1);continue}this.bolt(q)}
  this.b.visible=this.n>0;if(this.n){this.g.setDrawRange(0,this.n*6);for(const[k,s]of[['position',12],['aU',8],['aC',16]]){const a=this.g.attributes[k];a.clearUpdateRanges();a.addUpdateRange(0,this.n*s);a.needsUpdate=true}}
  if(this.m.depthTest===!!cock)this.m.depthTest=!cock;
  const rr=(a,b)=>a+Math.random()*(b-a),A=FX3.add,fk=top?1:.5/* zezadu menší plameny, ať je vidět auto a silnice */;
  if(A&&PL&&this.fo>0&&!cock){/* věnec plamenů kolem auta */const ca=Math.cos(PL.a),sa=Math.sin(PL.a),g=this.gh(PL.x,PL.y);this.fe=(this.fe||0)+dt*(isTouch?95:170);while(this.fe>=1){this.fe--;const a=top?Math.random()*6.28:rr(-2.1,2.1),cx=Math.cos(a)*PL.L*.5,cy=Math.sin(a)*(PL.Wd||20)*.6,x=PL.x+cx*ca-cy*sa,z=PL.y+cx*sa+cy*ca,o=a+PL.a,s=this.fr*rr(1.5,2.6);A({k:1,g,x,y:g+7,z,vx:Math.cos(o)*s+PL.vx*.8,vy:rr(8,26),vz:Math.sin(o)*s+PL.vy*.8,s:rr(11,16)*fk,e:rr(30,44)*fk,t:0,l:rr(.3,.42),r:rr(0,6),w:rr(-3,3),a:.92})}}
  if(A)for(const f of this.F){if((f.e-=dt)>0)continue;f.e=isTouch?.2:.12;const g=this.gh(f.x,f.y),k=Math.min(1,(f.l-f.t)*1.5)*(top?1:.6);if(!top&&PL&&Math.hypot(f.x-PL.x,f.y-PL.y)<170&&(f.x-PL.x)*Math.cos(PL.a)+(f.y-PL.y)*Math.sin(PL.a)<0)continue;A({k:1,g,x:f.x+rr(-12,12),y:g+7,z:f.y+rr(-12,12),vx:0,vy:rr(22,42),vz:0,s:rr(16,22)*k,e:rr(30,40)*k,t:0,l:rr(.4,.55),r:rr(-.4,.4),a:.85})}
  const bl=(performance.now()/260|0)&1;this.ml.color.setRGB(bl?3:.6,.12,.08);this.mm.forEach((q,i)=>{const m=this.M[i];q.visible=!!m;if(m)q.position.set(m.x,1.6,m.y)})}
};
