/* SOUBOJ S BOSSEM: Z.ft = boss, na kterého se hráč soustředí (autopilot krouží, kulomet míří na něj). Tlačítko přepíná boj / jet dál. */
const ZB={
 live(b){const w=G.world;return!!b&&!b.dead&&!b.wreck&&b.hp>0&&(b.zombie?w.peds:w.cars).includes(b)},
 tg(){const Z=G.zombie;if(!Z||!Z.ft)return null;if(!this.live(Z.ft))Z.ft=null;return Z.ft},
 all(){const Z=G.zombie,L=G.world.peds.filter(q=>q.boss&&!q.dead);if(Z.bf)L.push(Z.bf.c);for(const F of Z.ob||[])L.push(F.c);return L.filter(b=>this.live(b))},
 near(p){let b=null,bd=1500;for(const q of this.all()){const d=Math.hypot(q.x-p.x,q.y-p.y);if(d<bd){bd=d;b=q}}return b},
 set(b){const Z=G.zombie;if(!Z)return;Z.ft=b||null;AP.path=null;AP.bg=null;this.ui()},
 ui(){let e=$('zFt');const p=G.world&&G.world.player,b=G.zombie&&!G.zombie.dead&&G.mode==='roam'&&p?this.tg()||this.near(p):null,k=b?(this.tg()?2:1):0;if(!e){if(!k)return;e=document.createElement('button');e.id='zFt';e.style.cssText='position:fixed;left:max(12px,env(safe-area-inset-left));bottom:'+(isTouch?'38%':'34%')+';z-index:40;padding:9px 12px;min-height:44px;border-radius:12px;border:2px solid;font:700 15px Oswald,sans-serif;white-space:nowrap;cursor:pointer;touch-action:manipulation';for(const v of['pointerdown','touchstart'])e.addEventListener(v,x=>x.stopPropagation());e.addEventListener('click',x=>{x.stopPropagation();e.blur();Snd.click();if(this.tg())this.set(null);else this.set(this.near(G.world.player))});document.body.appendChild(e)}
  if(this.k===k)return;this.k=k;e.style.display=k?'':'none';e.textContent=k===2?'🏁 PROJET DÁL':'💀 DO BOJE!';e.style.background=k===2?'rgba(10,30,16,.82)':'rgba(120,16,10,.88)';e.style.color=k===2?'#9dffb0':'#fff';e.style.borderColor=k===2?'#5affa0':'#ff7a1a'}};
/* ZOMBIE: boje aut. Start až po načtení, zbraně na autech zombíků, boss na bojovém náklaďáku v cíli každé úrovně. */
const ZX={
 /* dokud není město i zombíci načtení, nic se nehýbe a nikdo neútočí */
 ready(w,p){const Z=G.zombie,now=performance.now();if(Z.go&&!(typeof LDR!=='undefined'&&LDR.on))return true;if(!Z.t0){Z.t0=now;Z.hx=p.x;Z.hy=p.y;Z.ha=p.a}
  if(!Z.go){const el=now-Z.t0;if((el>700&&!(typeof LDR!=='undefined'&&LDR.on)&&(typeof ldrProg!=='function'||ldrProg()>=.999))||el>90000){Z.go=1;return true}p.x=Z.hx;p.y=Z.hy;p.a=Z.ha}
  p.v=p.vx=p.vy=0;for(const c of w.cars)if(c.zcar)c.v=c.vx=c.vy=0;return false},
 max(Z){return(isTouch?3:4)+Math.min(isTouch?2:4,Z.wave>>1)},
 /* sedan, džíp, náklaďák, dodávka, teréňák: větší vydrží víc a jsou pomalejší */
 KD:[{},{hp:150,L:48,Wd:23},{hp:300,max:195,acc:160,turn:2.1,L:64,Wd:27},{hp:230,max:210,acc:180,turn:2.3,L:54,Wd:26},{hp:170,max:240,acc:225,L:46,Wd:24}],WK:[0,1,2,2,0],
 kind(Z){const r=R(),v=Math.min(8,Z.wave+Z.lv/3);return r<.24?0:r<.44?4:r<.62?1:r<.8+v*.004?3:2},
 /* síla protivníků roste s úrovní */
 k(){const Z=G.zombie;return Math.min(1.15,.5+Z.lv*.03+(Z.lap||0)*.2)*Math.pow(ARM.dmK(),.5)},
 /* zátaras: auta napříč přes silnici před hráčem, vždy zůstane mezera */
 block(w,p){const Z=G.zombie;if(!Z.safe)return false;const P=ZC.path(p,Z.safe);if(!P||P.length<2)return false;let r=isTouch?820:1000;for(let i=1;i<P.length;i++){const A=P[i-1],B=P[i],d=Math.hypot(B.x-A.x,B.y-A.y);if(d<r){r-=d;continue}if(d<90)return false;const ux=(B.x-A.x)/d,uy=(B.y-A.y)/d,x=A.x+ux*r,y=A.y+uy*r,q=roadNear(x,y),E=RG&&ZC.at(x,y).E,hw=Math.max(40,(E?E.w:2)*T/2),nx=-uy,ny=ux,gap=R()<.5?-1:1,n=hw>85?3:2;if(Math.hypot(x-p.x,y-p.y)<500)return false;
   for(let j=0;j<n;j++){const o=gap*(-hw+22+j*42),cx=x+nx*o+ux*(j%2?16:0),cy=y+ny*o+uy*(j%2?16:0);if(BLK.solid(cx,cy))continue;const c=this.car(w,p,cx,cy,[2,3,1][(j+Z.kills)%3]);c.a=Math.atan2(ny,nx)+rr(-.15,.15);c.v=0;c.parked=true;c.bk0=[ux,uy];c.ft=rr(.4,1.4)}
   toast('⛔ ZÁTARAS!');return true}return false},
 car(w,p,x,y,zi){const k=zi===undefined?this.kind(G.zombie):zi,S=chaseSpec(Object.assign({},ZCAR,this.KD[k],{hp:Math.round((this.KD[k].hp||ZCAR.hp)*(1+(ARM.hpK()-1)*.7))}),null),pm=p&&p.st?p.st.max*(p.st.drv||1):0;/* musí hráče dohnat: lehká auta jsou o kousek rychlejší, náklaďák o kousek pomalejší */S.max=Math.max(S.max,pm*[1.08,1.02,.93,.97,1.05][k]);S.acc=Math.max(S.acc,(p&&p.st?p.st.acc:0)*[.95,.85,.65,.75,.9][k]);const c=makeCar(S,x,y,Math.atan2(p.y-y,p.x-x),'police');c.zcar=1;c.zi=k;c.name='🧟';c.v=60;c.ft=rr(1.2,2.6);w.cars.push(c);return c},
 near(p,a,b){const q=zSpot(p,a,b);return q&&roadNear(q.x,q.y)},
 sees(c,p){const dx=p.x-c.x,dy=p.y-c.y;for(let i=1;i<9;i++)if(BLK.solid(c.x+dx*i/9,c.y+dy*i/9))return false;return true},
 /* většinou krouží kolem hráče a střílejí, jen občas jedno auto na chvíli najede přímo; na silnici jedou vedle něj */
 go(c,p,d,dt){if(c.md===undefined){c.md=0;c.mdT=rr(7,13);c.sg=R()<.5?-1:1}c.mdT-=dt;if(c.mdT<=0){const o=G.world.cars.some(q=>q!==c&&q.zcar&&!q.wreck&&q.md);c.md=!c.md&&!o?1:0;c.mdT=c.md?rr(3,5):rr(8,15)}
  if(c.md||d>560){const k=d<300?.35:.15;return{x:p.x+p.vx*k,y:p.y+p.vy*k,k:d>560?1.18:d<200?1.1:1}}
  const sp=Math.hypot(p.vx,p.vy),rx=c.x-p.x,ry=c.y-p.y,r=c.zb?230:c.zi===2||c.zi===3?205:165;c.sgT=(c.sgT||0)-dt;
  if(sp>130){const ux=p.vx/sp,uy=p.vy/sp,s=(-uy*rx+ux*ry)>=0?1:-1,f=ux*rx+uy*ry,o=62+c.L*.4;let x=p.x+p.vx*.55-uy*s*o,y=p.y+p.vy*.55+ux*s*o;if(BLK.solid(x,y)){x=p.x-ux*150;y=p.y-uy*150}return{x,y,k:f>90?.6:1.12}}
  const pt=g=>{const a=Math.atan2(ry,rx)+.8*g;return{x:p.x+Math.cos(a)*r,y:p.y+Math.sin(a)*r}};let q=pt(c.sg);if(c.sgT<=0&&BLK.solid(q.x,q.y)){c.sg=-c.sg;c.sgT=1.6;q=pt(c.sg)}return{x:q.x,y:q.y,k:.72}},
 /* 0 = kulomet, 1 = rakety, 2 = kyselina; boss střídá všechno */
 fire(w,p,dt){const Z=G.zombie,K=this.k();for(const c of w.cars){if(!c.zcar||c.wreck)continue;const dx=p.x-c.x,dy=p.y-c.y,d=Math.hypot(dx,dy)||1,B=!!c.zb;c.mf=Math.max(0,(c.mf||0)-dt);
   const t=d/900,ang=Math.atan2(dy+p.vy*t*.7,dx+p.vx*t*.7);c.ga=ang;
   if(c.bn>0){c.bc-=dt;if(c.bc<=0){c.bc=.085;c.bn--;const a=ang+rr(-.075,.075),r=c.L*.55;w.bullets.push({x:c.x+Math.cos(a)*r,y:c.y+Math.sin(a)*r,px:c.x,py:c.y,vx:Math.cos(a)*760,vy:Math.sin(a)*760,life:.75,dmg:(B?4.6:2.6)*K,own:c});c.mf=.07;if(d<700)Snd.nz&&Snd.nz(.06,'highpass',1500,.1)}continue}
   c.ft=(c.ft===undefined?2:c.ft)-dt;if(c.ft>0||d>(B?640:540)||d<45||!this.sees(c,p))continue;
   const k=B?(c.wk=((c.wk||0)+1)%4,[0,1,0,2][c.wk]):this.WK[c.zi];
   if(k===0){c.bn=B?14:7;c.bc=0;c.ft=B?rr(1.4,2.2):rr(2.4,3.8)}
   else if(k===1){const n=B?3:1;for(let i=0;i<n;i++){const a=ang+(i-(n-1)/2)*.2+rr(-.04,.04);w.bullets.push({x:c.x+Math.cos(a)*c.L*.7,y:c.y+Math.sin(a)*c.L*.7,vx:Math.cos(a)*430,vy:Math.sin(a)*430,life:1.7,dmg:0,ex:1,rk:1,rad:70,edmg:(B?34:22)*K,own:c,vmax:430})}c.mf=.12;c.ft=B?rr(1.8,2.6):rr(3.6,5.4);Snd.nz&&Snd.nz(.45,'lowpass',900,.35)}
   else{const n=B?3:1;for(let i=0;i<n;i++)Z.acid.push({x:p.x+p.vx*1.1+(i?rr(-120,120):0),y:p.y+p.vy*1.1+(i?rr(-120,120):0),sx:c.x,sy:c.y,r:62,t:0,warn:1.5,fly:.8,max:6});c.ft=B?rr(2,2.8):rr(4,6)}}},
 N:['Řezník z Krásného Března','Kat ze Střekova','Obr z Klíše','Netvor z Bukova','Masař z Vaňova','Hrobař z Povrl','Popelář z Trmic','Převozník z Děčína','Skalní dědek z Tisé'],
 start(w,p){const Z=G.zombie,S=Z.safe,q=roadNear(S.x,S.y),F=Z.lv%3===1,hp=Math.round((520+Z.lv*35+(Z.lap||0)*500)*(F?1.4:1)*ARM.bossK()),c=makeCar(F?{id:'zfura',col:'#3e4a2c',max:205,acc:150,turn:1.8,grip:6,hp,L:128,Wd:34,zcar:1}:{id:'zboss',col:'#3e4a2c',max:235,acc:190,turn:2.4,grip:6,hp,L:78,Wd:36,zcar:1},q.x,q.y,Math.atan2(p.y-q.y,p.x-q.x),'police');
  c.zcar=1;c.zb=F?2:1;c.zi=3;c.name='💀 '+this.N[Z.lv%this.N.length];c.ft=1.5;w.cars.push(c);Z.bf={c,n:this.N[Z.lv%this.N.length],t:0,mt:0,mx:c.x,my:c.y};
  const n=isTouch?2+(Z.lv>8?1:0):2+Math.min(2,Z.lv>>3);for(let i=0;i<n;i++){const r=this.near(p,380,650);if(r)this.car(w,p,r.x,r.y,[4,3,1][i%3])}
  toast((F?'🚛 BOSS FURA: ':'💀 BOSS: ')+Z.bf.n);Snd.alarm&&Snd.alarm();Snd.tone&&Snd.tone(65,38,1.4,'sawtooth',.35);shake(8);NAV.key='';BC.z(Z.bf.n,0)},
 /* boss je u cíle, ale zelený kruh zůstává na místě a platí pořád; zabitý boss = odměna navíc */
 tick(w,p,dt){const Z=G.zombie,S=Z.safe,F=Z.bf;if((ZB.t=(ZB.t||0)-dt)<=0){ZB.t=.3;ZB.ui()}this.fire(w,p,dt);this.old(w,p);if(!F){Z.blk=(Z.blk===undefined?26:Z.blk)-dt;if(Z.blk<=0){const n=w.cars.filter(c=>c.zcar&&!c.wreck).length;Z.blk=n<this.max(Z)+1&&Math.hypot(S.x-p.x,S.y-p.y)>1500&&this.block(w,p)?rr(34,52):6}if(ZC.ok()&&!S.mid&&!S.boss&&Math.hypot(S.x-p.x,S.y-p.y)<560){S.boss=1;this.start(w,p)}return false}
  const c=F.c;F.t+=dt;if(c.wreck||!w.cars.includes(c)){this.won(w,p,c);return false}
  const d=Math.hypot(c.x-p.x,c.y-p.y);
  F.mt+=dt;if(F.mt>1.6){const mv=Math.hypot(c.x-F.mx,c.y-F.my);F.bad=mv<30&&d>150?(F.bad||0)+1:0;F.mt=0;F.mx=c.x;F.my=c.y;
   if(d>1500||F.bad>2){const q=this.near(p,460,760);if(q){c.x=q.x;c.y=q.y;c.vx=c.vy=c.v=0;c.a=Math.atan2(p.y-q.y,p.x-q.x);F.bad=0}}}
  if((F.h|0)<(ARM.pow()>.4?2:1)&&c.hp<c.maxhp*(F.h?.25:.55)){F.h=(F.h|0)+1;MUN.drop(w,c.x,c.y,2);toast('⚠ BOSS VOLÁ POSILY!');zSpawn(w,p,Math.round((isTouch?5:10)*(1+ARM.pow())),'horde');for(let i=0;i<2;i++){const r=this.near(p,420,700);if(r)this.car(w,p,r.x,r.y)}}
  return false},
 /* hráč dojel do kruhu a boss žije: úroveň platí, boss jede dál za ním, zabít ho jde i potom */
 leave(){const Z=G.zombie,F=Z.bf;if(!F)return;Z.bf=null;(Z.ob||(Z.ob=[])).push(F)},
 old(w,p){const Z=G.zombie;if(!Z.ob||!Z.ob.length)return;Z.ob=Z.ob.filter(F=>{const c=F.c;if(c.wreck){this.won(w,p,c,1);return false}if(!w.cars.includes(c))return false;if(Math.hypot(c.x-p.x,c.y-p.y)>1800){w.cars=w.cars.filter(q=>q!==c);return false}return true})},
 won(w,p,c,o){const Z=G.zombie,pts=5000+Z.lv*200;if(!o)Z.bf=null;Z.score+=pts;SK.add(300);BC.z(c.name.replace('💀 ',''),1);const kc=BC.pay();SAVE.cash+=kc;Z.cash=(Z.cash||0)+kc;save();for(let k=0;k<4;k++)setTimeout(()=>{if(G.world===w)explode(w,c.x+rr(-22,22),c.y+rr(-22,22))},k*220);for(const[i,k]of['hp','ammo','nitro'].entries())w.pickups.push({x:c.x+(i-1)*34,y:c.y+26,k,t:0});
  toast('💀 BOSS PORAŽEN! +'+BC.kc(kc));Z.bn=(Z.bn||0)+1;if(Z.bn%4===0)Z.kingT=4},
 obj(){const F=G.zombie.bf;if(!F)return'';const k=Math.max(0,Math.ceil(F.c.hp/F.c.maxhp*10));return`💀 ${F.n} ${'▰'.repeat(k)}${'▱'.repeat(10-k)}`},
 /* zbraň na kapotě, otáčí se za hráčem */
 guns(R,w,dt){const S=ZM.gunSc;if(!S||!S.mg||!S.rk||!S.gl)return;for(const c of w.cars){if(!c.zcar)continue;const g=R.cars.get(c),U=g&&g.userData;if(!U||U.pending)continue;if(!U.zg){U.zg=1;if(!c.zb){const par=U.ch||g,H=this.top||(this.top={});let y=H[c.zi];if(y===undefined){par.updateWorldMatrix(true,true);const o=new THREE.Vector3(c.L*.26,60,0).applyMatrix4(par.matrixWorld),h=new THREE.Raycaster(o,new THREE.Vector3(0,-1,0)).intersectObject(par,true).filter(h=>h.object.isMesh&&h.object.visible&&!h.object.material.isMeshBasicMaterial)[0];y=H[c.zi]=h?par.worldToLocal(h.point.clone()).y:9}
     const m=S[['mg','rk','gl'][this.WK[c.zi]]].clone(true),q=new THREE.Group();let piv=null,base=null;m.traverse(o=>{if(/^Pivot/.test(o.name))piv=o;else if(/^Base/.test(o.name))base=o});m.scale.setScalar(8);m.rotation.y=Math.PI/2;q.add(m);q.updateMatrixWorld(true);const b=new THREE.Box3().setFromObject(base||m);q.position.set(c.L*.26,y-b.min.y-.2,0);par.add(q);U.zp=piv}
     const f=new THREE.Mesh(ZX.fg||(ZX.fg=new THREE.SphereGeometry(1,8,6)),ZX.fm||(ZX.fm=new THREE.MeshBasicMaterial({color:0xffc860,transparent:true,opacity:.9,blending:THREE.AdditiveBlending,depthWrite:false})));f.visible=false;g.add(f);U.zf=f}
    const a=(c.ga===undefined?c.a:c.ga)-c.a;if(U.zp){let d=wrapA(-a-U.zp.rotation.y);U.zp.rotation.y+=d*Math.min(1,dt*10)}if(U.zf){U.zf.visible=c.mf>0&&!c.wreck;if(U.zf.visible){const r=c.L*(c.zb?.5:.42),s=rr(1.4,2.6)*(c.zb?1.6:1);U.zf.position.set(Math.cos(a)*r,c.zb?21:13,Math.sin(a)*r);U.zf.scale.set(s,s,s)}}}}
};
