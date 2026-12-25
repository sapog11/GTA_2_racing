/* Vánoční advent (1. 12. – 13. 1.): sněžení, studené vzdušné barvy, ozdobené stromky ve městě a
   Santa se soby a plameny jako ze stíhačky letí před hráčem a shazuje červené pytle s korunami (Kč), další dva krouží nad městem.
   Pytle sbíráš autem i z letadla. Santu nelze zasáhnout (není to cíl pro střelbu ani navádění).
   Vypnutí: SAVE.advent=false nebo ?advent=0, vynucení: ?advent=1. Volá se z index.html (ADV.update) a r3.js (ADV.render). */
const ADV={
 snow:null,trees:[],bags:[],santa:null,nextT:6,fleet:[],spT:0,far:false,tm:0,bl:null,mats:null,
 act(){try{if(typeof SAVE!=='undefined'&&SAVE.advent===false)return false}catch(e){}if(/[?&]advent=0/.test(location.search))return false;if(/[?&]advent=1/.test(location.search))return true;const d=new Date(),m=d.getMonth(),n=d.getDate();return m===11||(m===0&&n<=13)},
 on(w){return !!(w&&w.player&&(G.mode==='roam'||G.mode==='ambient')&&!G.zombie&&!G.vs&&!G.online&&this.act()&&typeof R3!=='undefined'&&R3.ok&&typeof THREE!=='undefined')},
 gh(x,y){try{return(typeof TERR!=='undefined'&&TERR.on&&TERR.ready)?TERR.h(x,y):0}catch(e){return 0}},
 // ---------- logika ----------
 update(w,dt){if(!this.on(w)){if(this.santa||this.bags.length||this.trees.length)this.clear();return}if(dt>.1)dt=.1;this.tm+=dt;const P=w.player,air=!!P.air;
  // stromky
  this.spT-=dt;if(this.spT<=0){this.spT=.9;if(!air)SQ.xmas(P);const mx=(typeof isTouch!=='undefined'&&isTouch)?9:14;if(this.trees.length<mx&&!air){let q=null;/* velký stromeček: jen tam, kde kolem není silnice ani dům */for(let i=0;i<14&&!q;i++){const c=randWalkTile(w,380,1100);if(!c||this.trees.some(t=>Math.hypot(t.x-c.x,t.y-c.y)<240))continue;let ok=1;for(let a=0;a<8&&ok;a++){const X=Math.floor((c.x+Math.cos(a*.785)*46)/T),Y=Math.floor((c.y+Math.sin(a*.785)*46)/T),k=tileAt(X,Y);if(k===ROAD||k===BRIDGE||isSolid(k))ok=0}if(ok)q=c}if(q)this.trees.push({x:q.x,y:q.y,g:null,s:.9+Math.random()*.35,ph:Math.random()*6})}}
  for(let i=this.trees.length-1;i>=0;i--){const t=this.trees[i];if(Math.hypot(t.x-P.x,t.y-P.y)>1700){this.dropO(t);this.trees.splice(i,1)}}
  // Santa: přiletí a krouží před autem, shazuje pytle na silnici před námi; další dva létají nad městem v dálce
  this.nextT-=dt;const spd=Math.hypot(P.vx||0,P.vy||0),pa=typeof P.a==='number'?P.a:0;
  if(!this.santa&&this.nextT<=0){const s=Math.random()<.5?-1:1,ca=Math.cos(pa),sa=Math.sin(pa);this.santa={x:P.x+ca*900-sa*s*1100,y:P.y+sa*900+ca*s*1100,vx:0,vy:0,dx:sa*s,dy:-ca*s,s,h:260,bk:0,dropT:2.5,g:null,life:0,n:this.sn||0};this.nextT=22+Math.random()*14;if(typeof toast==='function')toast('🎅 Santa letí před tebou! Sbírej pytle s korunami')}
  const S=this.santa;if(S){S.life+=dt;const go=S.life>34;let f=pa,tx,ty;if(go){tx=S.x+S.dx*900;ty=S.y+S.dy*900}else{const L=(air?620:430)+90*Math.sin(S.life*.7),q=(air?300:170)*Math.sin(S.life*.42+S.s);tx=P.x+Math.cos(f)*L-Math.sin(f)*q;ty=P.y+Math.sin(f)*L+Math.cos(f)*q}
   const ex=tx-S.x,ey=ty-S.y,mx=spd+420,k=Math.min(1,mx/(Math.hypot(ex,ey)*1.6+1))*1.6;S.vx+=(ex*k+(go?0:(P.vx||0)*.85)-S.vx)*Math.min(1,dt*2.2);S.vy+=(ey*k+(go?0:(P.vy||0)*.85)-S.vy)*Math.min(1,dt*2.2);S.x+=S.vx*dt;S.y+=S.vy*dt;
   const v=Math.hypot(S.vx,S.vy);if(v>25){const a0=Math.atan2(S.dy,S.dx);let d=Math.atan2(S.vy,S.vx)-a0;d=Math.atan2(Math.sin(d),Math.cos(d));const a=a0+d*Math.min(1,dt*3);S.dx=Math.cos(a);S.dy=Math.sin(a);S.bk+=(Math.max(-.5,Math.min(.5,d*.9))-S.bk)*Math.min(1,dt*3)}
   let hi=go?300:air?Math.max(120,(P.z||0)-this.gh(S.x,S.y)+20):88;if(!air&&!go)try{for(const o of[0,140])if(tileAt(Math.floor((S.x+S.dx*o)/T),Math.floor((S.y+S.dy*o)/T))===BUILD)hi=165}catch(e){}S.h+=(hi-S.h)*Math.min(1,dt*(hi>S.h?2.4:.9));
   const d=Math.hypot(S.x-P.x,S.y-P.y);if(!go&&d<900){S.dropT-=dt;if(S.dropT<=0){S.dropT=(air?1.8:4.2)+Math.random()*1.6;this.drop(w,P,air);this.sn=S.n}}
   if(go&&d>1900){this.dropO(S);this.santa=null}}
  while(this.fleet.length<2)this.fleet.push({x:P.x,y:P.y,a:this.fleet.length*3.1+.6,R:this.fleet.length?1050:760,h:this.fleet.length?330:250,w:this.fleet.length?-.1:.13,g:null});
  for(const F of this.fleet){F.a+=F.w*dt;const k=Math.min(1,dt*.7);F.x+=(P.x-F.x)*k;F.y+=(P.y-F.y)*k}
  // pytle
  for(let i=this.bags.length-1;i>=0;i--){const b=this.bags[i];b.t+=dt;const gy=this.gh(b.x,b.y)+9;if(!b.land){b.x+=b.fx*dt;b.y+=b.fy*dt;b.vz+=-26*dt;b.z+=b.vz*dt;if(b.z<=gy){b.z=gy;b.land=1;b.vz=0}}
   const dist=Math.hypot(b.x-P.x,b.y-P.y);let hit=false;
   if(air){const pz=P.z||0;hit=dist<85&&Math.abs(pz-(b.z+6))<75}else hit=dist<58&&b.land;
   if(hit){const n=b.gold?5000:Math.round((300+Math.random()*1200)/50)*50;SAVE.cash+=n;try{save()}catch(e){}if(typeof floatMsg==='function')floatMsg('🎅 +'+n.toLocaleString('cs-CZ')+' Kč',1.6);try{Snd.pb&&Snd.pb('cash',.5)}catch(e){}this.dropO(b);this.bags.splice(i,1);continue}
   if(b.t>(b.land?42:20)||dist>2600){this.dropO(b);this.bags.splice(i,1)}}},
 /* bod na nejbližší silnici (aby pytel spadl tam, kde se jede) */
 road(x,y){try{AP.prep();const n=AP.near(x,y);if(!n)return null;let b=null,bd=1e18;const Q=n.E.pts;for(let i=1;i<Q.length;i++){const A=Q[i-1],B=Q[i],vx=B.x-A.x,vy=B.y-A.y,u=Math.max(0,Math.min(1,((x-A.x)*vx+(y-A.y)*vy)/(vx*vx+vy*vy||1))),px=A.x+vx*u,py=A.y+vy*u,d=(px-x)**2+(py-y)**2;if(d<bd){bd=d;b={x:px,y:py,a:Math.atan2(vy,vx),E:n.E}}}return b}catch(e){return null}},
 drop(w,P,air){const S=this.santa,fall=2.6;let tx,ty;
  /* vždy na silnici PŘED autem: tak daleko, aby pytel dopadl dřív, než tam auto dojede */
  if(!air){const v=Math.hypot(P.vx||0,P.vy||0),r=AP.ahead(P,Math.min(1500,240+v*(fall+.9)));if(!r)return;tx=r.x;ty=r.y}else{const lead=fall+1.2;tx=P.x+(P.vx||0)*lead+Math.cos(P.a||0)*220+(Math.random()-.5)*160;ty=P.y+(P.vy||0)*lead+Math.sin(P.a||0)*220+(Math.random()-.5)*160}
  S.n++;const gold=S.n%7===0;this.bags.push({x:S.x,y:S.y,tx,ty,z:this.gh(S.x,S.y)+S.h,vz:0,land:0,t:0,gold,g:null,fx:(tx-S.x)/fall,fy:(ty-S.y)/fall})},
 clear(){for(const F of this.fleet)this.dropO(F);this.fleet.length=0;if(this.trIM)for(const m of this.trIM)m.count=0;if(this.dk)for(const m of this.dk)m.count=0;this.dropO(this.santa);this.santa=null;for(const b of this.bags)this.dropO(b);this.bags.length=0;for(const t of this.trees)this.dropO(t);this.trees.length=0;if(this.snow){this.snow.visible=false}},
 dropO(o){if(o&&o.g){if(o.g.parent)o.g.parent.remove(o.g);o.g=null}},
 // ---------- modely ----------
 M(){if(this.mats)return this.mats;const T3=THREE,L=(c,e)=>{const m=new T3.MeshBasicMaterial({color:new T3.Color(c).lerp(new T3.Color(e||0),.35),transparent:true,opacity:1});m.userData.noTerr=true;return m},B=(c,o,add)=>{const m=new T3.MeshBasicMaterial({color:c,transparent:true,opacity:o==null?1:o,blending:add?T3.AdditiveBlending:T3.NormalBlending,depthWrite:false});m.userData.noTerr=true;return m};
  this.mats={red:L(0xd0201a,0x6a0c08),gold:L(0xf2c230,0x7a5a08),brown:L(0x5a3a20),green:L(0x2a9a48,0x1f7a38),snow:L(0xf2f6ff,0xffffff),skin:L(0xf0b999),white:L(0xffffff,0x707070),bag:L(0xc8102e,0x3a0410),
   fl1:B(0xff7a1a,.95,1),fl2:B(0x9fd0ff,.9,1),fl3:B(0xffdd88,.6,1),beam:B(0xffd24a,.18,1),lr:B(0xff3030),ly:B(0xffd23a),lb:B(0x4aa8ff),lg:B(0x4aff8a),star:B(0xfff07a)};return this.mats},
 /* modely z Blenderu (tools/blender/xmas.py): 'M' = svítí se scénou, 'L' = blikající žárovky */
 load(){if(this.ld)return;this.ld=1;this.mdl={};const T3=THREE,GL=new TADD.GLTFLoader();for(const n of['tree','bag','gold','santa'])GL.load('models/xmas/'+n+'.glb?v=2',g=>{const o={};g.scene.updateMatrixWorld(true);g.scene.traverse(q=>{if(q.isMesh){const e=q.geometry.clone().applyMatrix4(q.matrixWorld);e.computeBoundingSphere();o[/L/.test(q.material.name)?'L':'M']=e}});this.mdl[n]=o},undefined,()=>{});
  this.uT={value:0};
  this.mM=new T3.MeshLambertMaterial({vertexColors:true,side:T3.DoubleSide});this.mM.userData.noTerr=true;this.mM.onBeforeCompile=sh=>{sh.fragmentShader=sh.fragmentShader.replace('sS*aS','0.').replace('#include <emissivemap_fragment>','#include <emissivemap_fragment>\ntotalEmissiveRadiance+=vColor.rgb*.3;')};this.mM.customProgramCacheKey=()=>'xmM';
  this.mL=new T3.MeshBasicMaterial({vertexColors:true,toneMapped:false});this.mL.userData.noTerr=true;this.mL.onBeforeCompile=sh=>{sh.uniforms.uT=this.uT;sh.vertexShader='uniform float uT;\n'+sh.vertexShader.replace('#include <color_vertex>','#include <color_vertex>\nvColor.rgb*=.5+.75*smoothstep(-.35,.5,sin(uT*3.2+color.r*7.+color.g*13.+color.b*4.));')};this.mL.customProgramCacheKey=()=>'xmL'},
 mk(n){const m=this.mdl&&this.mdl[n];if(!m)return null;const g=new THREE.Group();for(const k of['M','L'])if(m[k]){const o=new THREE.Mesh(m[k],k==='M'?this.mM:this.mL);o.frustumCulled=false;g.add(o)}return g},
 mkSanta(){const T3=THREE,g=this.mk('santa');if(!g)return null;const m=this.M(),fl=[];for(const z of[-6,0,6])for(const[r,l,mt]of[[3.2,34,m.fl1],[1.9,22,m.fl2],[5,24,m.fl3]]){const a=new T3.Mesh(new T3.ConeGeometry(r,l,9,1,true),mt);a.position.set(-33-l/2,8.5,z);a.rotation.z=Math.PI/2;a.frustumCulled=false;g.add(a);fl.push(a)}g.userData.fl=fl;return g},
 mkBag(gold){const g=this.mk(gold?'gold':'bag');if(!g)return null;const bm=new THREE.Mesh(new THREE.CylinderGeometry(9,9,150,12,1,true),this.M().beam);bm.position.y=75;bm.frustumCulled=false;g.add(bm);g.userData.beam=bm;return g},
 // ---------- vánoční osvětlení ulic: motivy na lampách a světelné řetězy přes hlavní silnice ----------
 decTex(){const c=document.createElement('canvas');c.width=1024;c.height=512;const x=c.getContext('2d'),bulb=(px,py,r,col)=>{const g=x.createRadialGradient(px,py,0,px,py,r*3.2);g.addColorStop(0,'#fff');g.addColorStop(.22,col);g.addColorStop(.4,col+'88');g.addColorStop(1,col+'00');x.fillStyle=g;x.fillRect(px-r*4,py-r*4,r*8,r*8)},line=(P,n,r,col)=>{let L=0;const d=[0];for(let i=1;i<P.length;i++){L+=Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]);d.push(L)}for(let k=0;k<=n;k++){const s=L*k/n;let i=1;while(i<P.length-1&&d[i]<s)i++;const u=(s-d[i-1])/(d[i]-d[i-1]||1);bulb(P[i-1][0]+(P[i][0]-P[i-1][0])*u,P[i-1][1]+(P[i][1]-P[i-1][1])*u,r,Array.isArray(col)?col[k%col.length]:col)}},
   star=(cx,cy,R,n,r,col)=>{const P=[];for(let i=0;i<=10;i++){const a=i*Math.PI/5-Math.PI/2,q=i%2?R*.42:R;P.push([cx+Math.cos(a)*q,cy+Math.sin(a)*q])}line(P,n,r,col)};
  /* horní řada 4×256: hvězda, vločka, kometa, stromeček */
  star(128,128,104,60,4.6,'#ffd27a');star(128,128,58,34,3.6,'#ffffff');
  for(let k=0;k<6;k++){const a=k*Math.PI/3,cx=384,cy=128,e=(r,da)=>[cx+Math.cos(a+da)*r,cy+Math.sin(a+da)*r];line([[cx,cy],e(108,0)],13,4.4,'#a8dcff');for(const[r0,r1]of[[52,78],[78,102]])for(const s of[-1,1])line([e(r0,0),e(r1,s*.27)],4,3.6,'#ffffff')}
  star(716,84,52,34,4.2,'#ffe08a');for(const o of[-26,0,26])line([[668,104+o*.4],[600,150+o*.8],[536,216+o]],20,3.8,['#ffd27a','#fff4d8']);
  line([[896,26],[960,110],[926,110],[984,206],[808,206],[866,110],[832,110],[896,26]],62,4.2,'#58ff9a');star(896,30,22,16,3.4,'#ffd23a');for(const[u,v]of[[896,86],[872,150],[918,140],[850,184],[902,182],[944,184]])bulb(u,v,6.5,['#ff4a4a','#4aa8ff','#ffd23a'][(u+v)%3]);
  /* dolní řady 1024×128: řetěz s hvězdou, nápis */
  const cat=(y0,sag,n,col)=>{const P=[];for(let i=0;i<=40;i++){const u=i/40;P.push([8+u*1008,y0+sag*4*u*(1-u)])}x.strokeStyle='rgba(20,22,28,.9)';x.lineWidth=2;x.beginPath();P.forEach((q,i)=>i?x.lineTo(...q):x.moveTo(...q));x.stroke();line(P,n,3.4,col)};
  cat(266,54,62,['#ffd27a','#fff4d8']);cat(262,24,48,['#ff5a4a','#4aa8ff','#58ff9a','#ffd23a']);star(512,338,40,30,3.6,'#ffe08a');for(const o of[230,794])star(o,326,24,18,3.2,'#a8dcff');
  cat(394,16,60,['#ffd27a','#fff4d8']);x.font='700 74px Oswald,Impact,sans-serif';x.textAlign='center';x.textBaseline='middle';x.shadowColor='#ffb02a';x.shadowBlur=16;x.fillStyle='#ffe9a8';x.fillText('✶ ŠŤASTNÝ NOVÝ ROK ✶',512,462);x.shadowBlur=0;
  const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=4;return t},
 decInit(sc){if(this.dk)return;const T3=THREE,tx=this.decTex();const mk=(N)=>{const g=new T3.PlaneGeometry(1,1),a=new T3.InstancedBufferAttribute(new Float32Array(N*4),4);g.setAttribute('aU',a);const m=new T3.MeshBasicMaterial({map:tx,transparent:true,depthWrite:false,side:T3.DoubleSide,toneMapped:false,forceSinglePass:true});m.onBeforeCompile=sh=>{sh.uniforms.uT=this.uT;sh.vertexShader='attribute vec4 aU;varying vec2 vLt;\n'+sh.vertexShader.replace('#include <uv_vertex>','#include <uv_vertex>\nvMapUv=aU.xy+uv*aU.zw;vLt=vec2(uv.x*aU.z*40.,instanceMatrix[3].x*.01);');sh.vertexShader=sh.vertexShader.replace('varying vec2 vLt;','varying vec2 vLt;varying vec4 vAU;').replace('vMapUv=aU','vAU=aU;vMapUv=aU');sh.fragmentShader='uniform float uT;varying vec2 vLt;varying vec4 vAU;\n'+sh.fragmentShader.replace('#include <map_fragment>','vec2 mU=vMapUv;if(!gl_FrontFacing)mU.x=2.*vAU.x+vAU.z-mU.x;diffuseColor*=texture2D(map,mU);\ndiffuseColor.rgb*=.95+.3*sin(uT*3.+floor(vLt.x*3.)*2.1+vLt.y);')};m.customProgramCacheKey=()=>'xmD';const M=new T3.InstancedMesh(g,m,N);M.count=0;M.frustumCulled=false;M.renderOrder=3;M.userData.noCast=1;sc.add(M);return M};
  this.dk=[mk(70),mk(34)];
  /* místa pro řetězy: hlavní ulice mezi domy, každých ~300 px */
  const G2=this.gar=[];try{AP.prep();for(const E of RG.edges){if(E.w<1.55||E.w>3.3||E.ring)continue;let acc=0,nx=150;for(let i=1;i<E.pts.length;i++){const A=E.pts[i-1],B=E.pts[i],L=Math.hypot(B.x-A.x,B.y-A.y);if(L<1)continue;while(nx<acc+L){const u=(nx-acc)/L,x=A.x+(B.x-A.x)*u,y=A.y+(B.y-A.y)*u,dx=(B.x-A.x)/L,dy=(B.y-A.y)/L;let h=0;for(const s of[-1,1])for(const o of[1,2,3])if(tileAt(Math.floor((x-dy*s*(E.w*30+o*50))/T),Math.floor((y+dx*s*(E.w*30+o*50))/T))===BUILD){h++;break}if(h===2||h&&E.w>2.4)G2.push({x,y,a:Math.atan2(dy,dx),w:E.w*60+44,k:G2.length});nx+=300}acc+=L}}}catch(e){console.warn('dec',e)}},
 deco(sc,f){if(!TERR||(this.dkT=(this.dkT||0)+1)%14!==1&&this.dkOk)return;this.decInit(sc);this.dkOk=1;const D=this.dO||(this.dO=new THREE.Object3D()),[A,B]=this.dk,R1=1150*1150,near=(L,R2,n)=>{const q=[];for(const l of L){const d=(l.x-f.x)**2+(l.y-f.y)**2;if(d<R2)q.push([d,l])}q.sort((a,b)=>a[0]-b[0]);return q.slice(0,n)};
  let i=0;for(const[,l]of near(lamps,R1,70)){if(l.xa===undefined){const r=this.road(l.x,l.y);l.xa=r?r.a:null;l.xs=r?Math.sign((r.x-l.x)*-Math.sin(r.a)+(r.y-l.y)*Math.cos(r.a))||1:1}if(l.xa===null)continue;const s=l.xs*13,k=(Math.round(l.x*.13+l.y*.07)&3);D.position.set(l.x-Math.sin(l.xa)*s,36,l.y+Math.cos(l.xa)*s);D.rotation.set(0,Math.PI/2-l.xa,0);D.scale.set(27,27,1);D.updateMatrix();A.setMatrixAt(i,D.matrix);A.geometry.attributes.aU.setXYZW(i++,k*.25,.5,.25,.5)}
  A.count=i;i=0;for(const[,q]of near(this.gar,1300*1300,34)){const tx=q.k%4===1;D.position.set(q.x,82,q.y);D.rotation.set(0,Math.PI/2-q.a,0);D.scale.set(q.w,q.w*.125*1.25,1);D.updateMatrix();B.setMatrixAt(i,D.matrix);B.geometry.attributes.aU.setXYZW(i++,0,tx?0:.25,1,.25)}
  B.count=i;for(const m of this.dk){m.instanceMatrix.needsUpdate=true;m.geometry.attributes.aU.needsUpdate=true}},
 /* svítící řetězy na trolejbusech */
 busLights(R){if(!this.blG){const T3=THREE,P=[],C=[[1,.75,.35],[1,.95,.8],[1,.25,.2],[.3,.65,1],[.35,1,.6]],o=new T3.OctahedronGeometry(1),src=o.attributes.position,N=[],add=(x,y,z,i)=>{for(let k=0;k<src.count;k++){P.push(src.getX(k)*.95+x,src.getY(k)*.95+y,src.getZ(k)*.95+z);N.push(...C[i%5])}};
   for(const s of[-1,1])for(let i=0;i<=26;i++){const x=-54+i*4.15;add(x,36.4-1.9*Math.abs(Math.sin(i*Math.PI/4)),s*13.4,i);if(i%2===0)add(x,14.6,s*14.3,i+2)}for(const x of[-57,58.2])for(let i=0;i<=8;i++)add(x,35.2,-11+i*2.75,i);
   const g=new T3.BufferGeometry();g.setAttribute('position',new T3.Float32BufferAttribute(P,3));g.setAttribute('color',new T3.Float32BufferAttribute(N,3));this.blG=g;this.blM=this.mL.clone();this.blM.userData={};this.blM.onBeforeCompile=this.mL._obc;this.blM.customProgramCacheKey=()=>'xmB'}
  for(const[c,g]of R.cars)if(c.bus&&!g.userData.xl){g.userData.xl=1;if(c.bus.trol?(+c.bus.ref)%3!==0:(+c.bus.ref)%4===0){const m=new THREE.Mesh(this.blG,this.blM);m.scale.x=(c.L||112)/112;(g.userData.ch||g).add(m)}}},
 mkSnow(){const T3=THREE,N=(typeof isTouch!=='undefined'&&isTouch)?520:900,pos=new Float32Array(N*3);for(let i=0;i<N;i++){pos[i*3]=(Math.random()-.5)*440;pos[i*3+1]=Math.random()*280-100;pos[i*3+2]=(Math.random()-.5)*440}
  const geo=new T3.BufferGeometry();geo.setAttribute('position',new T3.BufferAttribute(pos,3));
  /* data místo plátna: Safari přidává do čtení plátna barevný šum */const fd=new Uint8Array(32*32*4);for(let i=0;i<1024;i++){const r=Math.hypot(i%32-15.5,(i>>5)-15.5)/16,a=r>=1?0:r<.5?1-.6*r:.7*(1-r)/.5;fd[i*4]=fd[i*4+1]=fd[i*4+2]=255;fd[i*4+3]=a*255}const ft=new T3.DataTexture(fd,32,32,T3.RGBAFormat);ft.magFilter=ft.minFilter=T3.LinearFilter;ft.needsUpdate=true;const mat=new T3.PointsMaterial({size:5.5,map:ft,transparent:true,depthWrite:false,opacity:.92,color:0xffffff});mat.userData.noTerr=true;/* vločka těsně u kamery nesmí být obří koule */mat.onBeforeCompile=sh=>{sh.vertexShader=sh.vertexShader.replace('#include <logdepthbuf_vertex>','gl_PointSize=min(gl_PointSize,scale*.03);\n#include <logdepthbuf_vertex>')};const p=new T3.Points(geo,mat);p.frustumCulled=false;p.renderOrder=5;p.userData.N=N;return p},
 // ---------- stopy kol ve sněhu ----------
 trN:(typeof isTouch!=='undefined'&&isTouch)?1300:2600,trI:0,
 tracks(R,w,dt){try{const T3=THREE,sc=R.scene;if(!this.trM){const g=new T3.PlaneGeometry(1,1);g.rotateX(-Math.PI/2);const m=new T3.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.62,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2});m.userData.noTerr=true;const im=new T3.InstancedMesh(g,m,this.trN);im.frustumCulled=false;im.renderOrder=1;im.instanceColor=new T3.InstancedBufferAttribute(new Float32Array(this.trN*3).fill(.5),3);this.trC=new T3.Color;const z=new T3.Matrix4().makeScale(0,0,0);for(let i=0;i<this.trN;i++)im.setMatrixAt(i,z);im.instanceMatrix.needsUpdate=true;sc.add(im);this.trM=im;this.trD=new T3.Object3D();this.trL=new Map}
  const cam=R.cam||R.camera,cx=cam?cam.position.x:0,cz=cam?cam.position.z:0;let ch=false;
  for(const[c,g]of R.cars){if(!g||!g.visible)continue;const px=g.position.x,pz=g.position.z;if(Math.abs(px-cx)>520||Math.abs(pz-cz)>520)continue;let l=this.trL.get(c);if(!l){this.trL.set(c,{x:px,z:pz});continue}
   const dx=px-l.x,dz=pz-l.z,d=Math.hypot(dx,dz);if(d>60){l.x=px;l.z=pz;continue}if(d<9)continue;if(c.air||(c.z&&c.z>8))continue;
   const ux=dx/d,uz=dz/d,hd=typeof c.a==='number'?c.a:null,slip=hd!==null&&Math.abs(Math.sin(hd-Math.atan2(uz,ux)))>.28&&d>12,W=(c.Wd||20)*.3,L=(c.L||44)*.3,ang=-Math.atan2(uz,ux),y=this.gh(px,pz)+.45,D=this.trD;
   for(const sd of[-1,1]){const ox=px-ux*L+(-uz)*sd*W,oz=pz-uz*L+ux*sd*W;D.position.set(ox,y,oz);D.rotation.set(0,ang,0);D.scale.set(d*1.15,1,2.4);D.updateMatrix();this.trM.setMatrixAt(this.trI,D.matrix);this.trC.setHex(slip?0x3a332c:0x59616e);this.trM.setColorAt(this.trI,this.trC);this.trM.instanceMatrix.addUpdateRange(this.trI*16,16);this.trM.instanceColor.addUpdateRange(this.trI*3,3);this.trI=(this.trI+1)%this.trN;ch=true}
   l.x=px;l.z=pz}
  if(ch){this.trM.instanceMatrix.needsUpdate=true;this.trM.instanceColor.needsUpdate=true}}catch(e){if(!this.trW){this.trW=1;console.warn('ADVtr',e)}}},
 whitenFar(){const F=typeof TERR!=='undefined'&&TERR.farG;if(!F||this.far)return;this.far=true;F.traverse(o=>{const c=o.geometry&&o.geometry.attributes&&o.geometry.attributes.color;if(!c)return;for(let i=0;i<c.count;i++){const k=.72;c.setXYZ(i,c.getX(i)*(1-k)+.9*k,c.getY(i)*(1-k)+.94*k,c.getZ(i)*(1-k)+1*k)}c.needsUpdate=true})},
 // ---------- sníh na střechách a ulicích (shader) + sosulky (r3.js) + oblečení lidí ----------
 snowOn:false,
 patch(T3){if(!this.act()||this.patched)return;this.patched=true;this.snowOn=true;for(const K of[T3.MeshStandardMaterial,T3.MeshPhysicalMaterial]){const c0=K.prototype.copy;K.prototype.copy=function(s){c0.call(this,s);if(s.defines&&s.defines.NOSNOW!==undefined)this.defines.NOSNOW='';return this}}/* clone() drops custom defines */const code=`
#if !defined(FLAT_SHADED)&&!defined(NOSNOW)
{vec3 nS=normalize(vNormal);float upS=dot(nS,normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz));float sS=smoothstep(.5,.86,upS);float aS=mix(.92,.62,smoothstep(.95,.995,upS));float lS=dot(diffuseColor.rgb,vec3(.3,.59,.11));float cS=max(diffuseColor.r,max(diffuseColor.g,diffuseColor.b))-min(diffuseColor.r,min(diffuseColor.g,diffuseColor.b));float asS=(1.-smoothstep(.16,.4,lS))*(1.-smoothstep(.1,.26,cS));vec3 snC=mix(vec3(.94,.97,1.),vec3(.56,.59,.64),asS*.9);diffuseColor.rgb=mix(diffuseColor.rgb,snC,sS*aS);}
#endif
`;for(const k of['lambert','standard','physical']){const L=T3.ShaderLib[k];if(L&&L.fragmentShader.indexOf('#include <color_fragment>')>=0)L.fragmentShader=L.fragmentShader.replace('#include <color_fragment>','#include <color_fragment>'+code)}},
 dressT:0,dn:0,
 dress(R,w,dt){this.dressT-=dt;if(this.dressT>0)return;this.dressT=.6;const T3=THREE,m=this.M2||(this.M2=(()=>{const L=(c)=>{const x=new T3.MeshBasicMaterial({color:c,transparent:true,opacity:1});x.userData.noTerr=true;return x};return{red:L(0xd0201a),white:L(0xf4f8ff),cols:[0x2f6bd0,0x2fa05a,0x8a8f9a,0xe05a9a,0xe0a020,0x7a3fc0,0x303640].map(L)}})());
  for(const[p,g]of R.peds){if(!g||g.userData.advD||!g.visible||g.userData.hid)continue;g.userData.advD=1;if(p.zombie)continue;
   const bb=new T3.Box3().setFromObject(g),H=bb.max.y-bb.min.y;if(!(H>6&&H<60))continue;const k=H/19.4,top=bb.max.y-g.position.y-(g.userData.skin?0:1.3*k),id=(this.dn++)*7+(p.mi||0);
   const santa=id%3===0,scf=id%10<7,h=new T3.Mesh(this.hatGeo(santa,santa?-1:id%m.cols.length,scf?(id+2)%m.cols.length:-1,m),this.hatM||(this.hatM=(()=>{const x=new T3.MeshBasicMaterial({vertexColors:true,transparent:true,opacity:1});x.userData.noTerr=true;return x})()));
   h.scale.setScalar(k);h.position.set(0,top-.6*k,0);h.frustumCulled=false;g.add(h)}},
 /* čepice + šála = jeden mesh s barvami ve vrcholech, geometrie se sdílí mezi chodci */
 hatGeo(santa,ci,si,m){const C=this.hatC||(this.hatC={}),key=santa+'|'+ci+'|'+si;if(C[key])return C[key];const T3=THREE,P=[],add=(geo,mat,x,y,rx)=>{if(rx)geo.rotateX(rx);geo.translate(x,y,0);const n=geo.attributes.position.count,a=new Float32Array(n*3),c=mat.color;for(let i=0;i<n;i++){a[i*3]=c.r;a[i*3+1]=c.g;a[i*3+2]=c.b}geo.setAttribute('color',new T3.BufferAttribute(a,3));P.push(geo)};
  add(new T3.ConeGeometry(2.5,santa?6.2:3.4,10),santa?m.red:m.cols[ci],0,santa?3.1:1.7);add(new T3.CylinderGeometry(2.7,2.7,1.1,12),m.white,0,.3);add(new T3.SphereGeometry(.95,8,6),m.white,santa?1.6:0,santa?6.3:3.7);
  if(si>=0)add(new T3.TorusGeometry(2.3,.75,6,12),m.cols[si],0,-3,Math.PI/2);return C[key]=TADD.mergeGeometries(P)},
 // ---------- novoroční úvodní obrazovka ----------
 nyStart(){try{const pv=document.getElementById('pv');if(!pv)return false;const v=innerWidth<innerHeight?'vertical':'landscape';pv.poster='promo/ny_'+v+'.jpg?v=1';
  const c=document.createElement('style');c.textContent='#nyT{position:absolute;left:0;right:0;top:calc(max(14px,env(safe-area-inset-top)) + 4%);text-align:center;pointer-events:none;z-index:1;font-family:Bangers,Impact,sans-serif;font-size:clamp(34px,7.5vw,92px);line-height:1.12;padding-top:.22em;letter-spacing:.03em;background:linear-gradient(#fff3a0,#ffcc00 50%,#ff7a00);-webkit-background-clip:text;background-clip:text;color:transparent;-webkit-text-stroke:2px #000;filter:drop-shadow(4px 4px 0 #ff2e88) drop-shadow(0 0 18px #ff2e8888);transform:rotate(-3deg) skewX(-6deg)}#nyT small{display:block;line-height:1.5;padding:.3em .1em .1em;font-size:.42em;-webkit-text-stroke:1px #000;background:linear-gradient(#fff,#b8e8ff);-webkit-background-clip:text;background-clip:text;margin-top:4px}';document.head.appendChild(c);
  pv.insertAdjacentHTML('afterend','<div id="nyT">ŠŤASTNÝ NOVÝ ROK <span style="font-family:Oswald,Impact,sans-serif;font-weight:700">2027</span>!<small>Veselé Vánoce a hodně štěstí v Ústí</small></div>');return true}catch(e){return false}},
 // ---------- vykreslení ----------
 render(R,w,dt){if(!this.on(w))return;const sc=R.scene,cam=R.cam.position,t=this.tm;
  if(!this.snow){this.snow=this.mkSnow();sc.add(this.snow)}this.snow.visible=true;
  {const p=this.snow.geometry.attributes.position,a=p.array,N=this.snow.userData.N,fall=42;for(let i=0;i<N;i++){const k=i*3;a[k]+=Math.sin(t*.8+i)*6*dt+9*dt;a[k+1]-=(fall+(i%7)*5)*dt;a[k+2]+=Math.cos(t*.6+i*1.3)*5*dt;
    if(a[k]-cam.x>220)a[k]-=440;else if(a[k]-cam.x<-220)a[k]+=440;if(a[k+2]-cam.z>220)a[k+2]-=440;else if(a[k+2]-cam.z<-220)a[k+2]+=440;if(a[k+1]-cam.y<-110)a[k+1]+=290;else if(a[k+1]-cam.y>180)a[k+1]-=290}p.needsUpdate=true}
  this.whitenFar();this.dress(R,w,dt);this.tracks(R,w,dt);
  this.load();this.uT.value=t;const L=this.mdl;
  if(L.tree){if(!this.trIM){this.trIM=['M','L'].map(k=>{const m=new THREE.InstancedMesh(L.tree[k],k==='M'?this.mM:this.mL,16);m.frustumCulled=false;m.count=0;sc.add(m);return m})}const D=this.trO||(this.trO=new THREE.Object3D());let i=0;for(const tr of this.trees){if(i>15)break;D.position.set(tr.x,this.gh(tr.x,tr.y),tr.y);D.rotation.y=tr.ph;D.scale.setScalar(tr.s*1.9);D.updateMatrix();for(const m of this.trIM)m.setMatrixAt(i,D.matrix);i++}for(const m of this.trIM){m.count=i;m.instanceMatrix.needsUpdate=true}}
  const S=this.santa;if(S&&(S.g||(S.g=this.mkSanta())&&sc.add(S.g))){S.g.position.set(S.x,this.gh(S.x,S.y)+S.h+Math.sin(t*2)*3,S.y);S.g.rotation.set(S.bk,-Math.atan2(S.dy,S.dx),Math.sin(t*1.7)*.05,'YXZ')}
  for(const F of this.fleet)if(F.g||(F.g=this.mkSanta())&&sc.add(F.g)){const x=F.x+Math.cos(F.a)*F.R,y=F.y+Math.sin(F.a)*F.R;F.g.position.set(x,this.gh(F.x,F.y)+F.h+Math.sin(t+F.R)*12,y);F.g.rotation.set(F.w>0?.25:-.25,-(F.a+(F.w>0?1:-1)*Math.PI/2),0,'YXZ');F.g.scale.setScalar(1.7)}
  for(const F of[S,...this.fleet])if(F&&F.g)for(const f of F.g.userData.fl){const k=.75+Math.random()*.5;f.scale.set(1,k,1)}
  try{this.deco(sc,R.focus);this.busLights(R)}catch(e){if(!this.dW){this.dW=1;console.warn('ADVd',e)}}
  for(const b of this.bags){if(!b.g){b.g=this.mkBag(b.gold);if(!b.g)continue;sc.add(b.g)}
   b.g.position.set(b.x,b.z-9,b.y);b.g.rotation.y=t*1.4;b.g.userData.beam.visible=!!b.land;b.g.scale.setScalar((b.land?1+Math.sin(t*5)*.05:1)*1.15)}}
};
/* Zimní pozdrav při vstupu do hry (1× denně během adventu) + vánoční dárek */
window.ADV=ADV;
/* 3D motor čeká, až hráč pozdrav zavře (jinak start 3D zablokuje stránku a tlačítko nereaguje) */
ADV.gate=null;
(()=>{if(!ADV.act()||/[?&]nogreet/.test(location.search))return;const d=new Date().toISOString().slice(0,10),im=new Image();let n=0,open=null;im.src='art/greet_2026.webp?v=1';
 const tm=setInterval(()=>{let S=null;try{S=SAVE}catch(e){}if(!S){if(++n>300)clearInterval(tm);return}clearInterval(tm);const big=!S.ny27;if(S.advG100===d&&!big)return;const gift=100000;
  ADV.gate=new Promise(r=>{open=r});let shown=false;
  const show=()=>{if(shown)return;shown=true;try{const o=document.createElement('div');o.id='advG';
   o.style.cssText='position:fixed;left:0;right:0;top:0;height:100vh;height:100dvh;z-index:200;background:rgba(5,6,14,.93);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;box-sizing:border-box;padding:calc(10px + env(safe-area-inset-top)) 12px calc(18px + env(safe-area-inset-bottom));font-family:Bangers,Impact,sans-serif;touch-action:manipulation;cursor:pointer';
   im.alt='Veselé Vánoce';im.style.cssText='display:block;flex:0 1 auto;min-height:0;max-width:min(100%,560px);max-height:100%;aspect-ratio:2/3;object-fit:contain;border-radius:14px;border:3px solid #ffcc1a;box-sizing:border-box;box-shadow:0 0 40px #ff2e88aa';
   o.appendChild(im);o.insertAdjacentHTML('beforeend','<div style="flex:none;color:#ffcc1a;font-size:20px;letter-spacing:.05em;text-align:center">🎁 '+(big?'Novoroční':'Vánoční')+' dárek od ZORYX: +'+gift.toLocaleString('cs-CZ')+' Kč<div style="font:500 15px Oswald,sans-serif;letter-spacing:.02em;color:#fff;margin-top:3px">Utrať je v GARÁŽI: nové auto, tuning, lak</div></div><button style="flex:none;font:inherit;font-size:26px;letter-spacing:.06em;padding:12px 44px;border:2px solid #000;background:#ffcc1a;color:#111;border-radius:10px;box-shadow:3px 3px 0 #000">HRÁT ▶</button>');
   let done=false;o.onclick=e=>{if(done)return;done=true;o.remove();S.advG100=d;S.ny27=1;S.cash=(S.cash||0)+gift;try{save()}catch(e){}
    const go=()=>setTimeout(open,120),cn=document.getElementById('consent'),bs=document.getElementById('bStart');
    if(cn&&cn.classList.contains('on')){/* nejdřív souhlas: 3D až po odpovědi, HRÁT nebo za 6 s */for(const id of['cYes','cNo','bStart']){const b=document.getElementById(id);b&&b.addEventListener('click',go)}setTimeout(open,6000)}
    else{if(e.target.tagName==='BUTTON'&&bs){try{Snd.unlock()}catch(e){}setTimeout(()=>{try{bs.click()}catch(e){}go()},60)}else go()}};
   document.body.appendChild(o)}catch(e){open()}};
  if(im.complete)show();else{im.onload=show;im.onerror=()=>{shown=true;open()};setTimeout(show,2500)}},60)})();
