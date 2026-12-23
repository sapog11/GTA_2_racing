/* Vánoční advent (1. 12. – 13. 1.): sněžení, studené vzdušné barvy, ozdobené stromky ve městě a
   létající Santa na saních s plameny jako ze stíhačky, který shazuje červené pytle s korunami (Kč).
   Pytle sbíráš autem i z letadla. Santu nelze zasáhnout (není to cíl pro střelbu ani navádění).
   Vypnutí: SAVE.advent=false nebo ?advent=0, vynucení: ?advent=1. Volá se z index.html (ADV.update) a r3.js (ADV.render). */
const ADV={
 snow:null,trees:[],bags:[],santa:null,nextT:10,spT:0,far:false,tm:0,bl:null,mats:null,
 act(){try{if(typeof SAVE!=='undefined'&&SAVE.advent===false)return false}catch(e){}if(/[?&]advent=0/.test(location.search))return false;if(/[?&]advent=1/.test(location.search))return true;const d=new Date(),m=d.getMonth(),n=d.getDate();return m===11||(m===0&&n<=13)},
 on(w){return !!(w&&w.player&&(G.mode==='roam'||G.mode==='ambient')&&!G.zombie&&!G.vs&&!G.online&&this.act()&&typeof R3!=='undefined'&&R3.ok&&typeof THREE!=='undefined')},
 gh(x,y){try{return(typeof TERR!=='undefined'&&TERR.on&&TERR.ready)?TERR.h(x,y):0}catch(e){return 0}},
 // ---------- logika ----------
 update(w,dt){if(!this.on(w)){if(this.santa||this.bags.length||this.trees.length)this.clear();return}if(dt>.1)dt=.1;this.tm+=dt;const P=w.player,air=!!P.air;
  // stromky
  this.spT-=dt;if(this.spT<=0){this.spT=.9;const mx=(typeof isTouch!=='undefined'&&isTouch)?9:14;if(this.trees.length<mx&&!air){const q=randWalkTile(w,380,1100);if(q&&!this.trees.some(t=>Math.hypot(t.x-q.x,t.y-q.y)<90))this.trees.push({x:q.x,y:q.y,g:null,s:.9+Math.random()*.5,ph:Math.random()*6})}}
  for(let i=this.trees.length-1;i>=0;i--){const t=this.trees[i];if(Math.hypot(t.x-P.x,t.y-P.y)>1700){this.dropO(t);this.trees.splice(i,1)}}
  // Santa
  this.nextT-=dt;if(!this.santa&&this.nextT<=0){const a=Math.random()*6.28,R=1900,off=(Math.random()-.5)*500,ca=Math.cos(a),sa=Math.sin(a);this.santa={x:P.x+ca*R-sa*off,y:P.y+sa*R+ca*off,dx:-ca,dy:-sa,sp:air?260:210,dropT:0,g:null,life:0,n:0};this.nextT=75+Math.random()*50;if(typeof toast==='function')toast('🎅 Santa je nad městem! Sbírej červené pytle s korunami')}
  const S=this.santa;if(S){S.x+=S.dx*S.sp*dt;S.y+=S.dy*S.sp*dt;S.life+=dt;const d=Math.hypot(S.x-P.x,S.y-P.y);
   if(d<800){S.dropT-=dt;if(S.dropT<=0){S.dropT=1.7+Math.random()*1.3;this.drop(w,P,air)}}
   if(S.life>6&&d>2300){this.dropO(S);this.santa=null}}
  // pytle
  for(let i=this.bags.length-1;i>=0;i--){const b=this.bags[i];b.t+=dt;const gy=this.gh(b.x,b.y)+9;if(!b.land){b.x+=b.fx*dt;b.y+=b.fy*dt;b.vz+=-70*dt;b.z+=b.vz*dt;if(b.z<=gy){b.z=gy;b.land=1;b.vz=0}}
   const dist=Math.hypot(b.x-P.x,b.y-P.y);let hit=false;
   if(air){const pz=P.z||0;hit=dist<85&&Math.abs(pz-(b.z+6))<75}else hit=dist<58&&b.land;
   if(hit){const n=b.gold?5000:Math.round((300+Math.random()*1200)/50)*50;SAVE.cash+=n;try{save()}catch(e){}if(typeof floatMsg==='function')floatMsg('🎅 +'+n.toLocaleString('cs-CZ')+' Kč',1.6);try{Snd.pb&&Snd.pb('cash',.5)}catch(e){}this.dropO(b);this.bags.splice(i,1);continue}
   if(b.t>(b.land?42:20)||dist>2600){this.dropO(b);this.bags.splice(i,1)}}},
 drop(w,P,air){const S=this.santa,fall=3.2,lead=fall+1;const jx=(Math.random()-.5)*260,jy=(Math.random()-.5)*260;let tx=P.x+(P.vx||0)*lead+jx,ty=P.y+(P.vy||0)*lead+jy;
  if(!air){/* na zem jen tam, kde se dá dojet – v nejhorším těsně u hráče */const ok=(x,y)=>{try{return !isSolid(tileAt(Math.floor(x/T),Math.floor(y/T)))}catch(e){return true}};if(!ok(tx,ty)){tx=P.x+jx*.4;ty=P.y+jy*.4}}
  S.n++;const gold=S.n%7===0;this.bags.push({x:S.x,y:S.y,tx,ty,z:this.gh(S.x,S.y)+145,vz:0,land:0,t:0,gold,g:null,fx:(tx-S.x)/fall,fy:(ty-S.y)/fall})},
 clear(){this.dropO(this.santa);this.santa=null;for(const b of this.bags)this.dropO(b);this.bags.length=0;for(const t of this.trees)this.dropO(t);this.trees.length=0;if(this.snow){this.snow.visible=false}},
 dropO(o){if(o&&o.g){if(o.g.parent)o.g.parent.remove(o.g);o.g=null}},
 // ---------- modely ----------
 M(){if(this.mats)return this.mats;const T3=THREE,L=(c,e)=>{const m=new T3.MeshBasicMaterial({color:new T3.Color(c).lerp(new T3.Color(e||0),.35),transparent:true,opacity:1});m.userData.noTerr=true;return m},B=(c,o,add)=>{const m=new T3.MeshBasicMaterial({color:c,transparent:true,opacity:o==null?1:o,blending:add?T3.AdditiveBlending:T3.NormalBlending,depthWrite:false});m.userData.noTerr=true;return m};
  this.mats={red:L(0xd0201a,0x6a0c08),gold:L(0xf2c230,0x7a5a08),brown:L(0x5a3a20),green:L(0x2a9a48,0x1f7a38),snow:L(0xf2f6ff,0xffffff),skin:L(0xf0b999),white:L(0xffffff,0x707070),bag:L(0xc8102e,0x3a0410),
   fl1:B(0xff7a1a,.95,1),fl2:B(0x9fd0ff,.9,1),fl3:B(0xffdd88,.6,1),beam:B(0xffd24a,.18,1),lr:B(0xff3030),ly:B(0xffd23a),lb:B(0x4aa8ff),lg:B(0x4aff8a),star:B(0xfff07a)};return this.mats},
 /* sloučí nehybné díly se stejným materiálem do jednoho meshe (míň vykreslovacích volání) */
 pack(g,keep){const MG=window.TADD&&TADD.mergeGeometries;if(!MG)return g;const by=new Map();for(const o of g.children.slice()){if(!o.isMesh||(keep&&keep.includes(o)))continue;let a=by.get(o.material);if(!a)by.set(o.material,a=[]);a.push(o)}
  for(const[mt,a]of by){if(a.length<2)continue;const L=a.map(o=>{o.updateMatrix();return o.geometry.clone().applyMatrix4(o.matrix)});const G=MG(L);if(!G)continue;for(const o of a)g.remove(o);const m=new THREE.Mesh(G,mt);m.frustumCulled=false;g.add(m)}return g},
 mkSanta(){const T3=THREE,m=this.M(),g=new T3.Group(),add=(geo,mat,x,y,z,rx,ry,rz)=>{const o=new T3.Mesh(geo,mat);o.position.set(x,y,z);if(rx||ry||rz)o.rotation.set(rx||0,ry||0,rz||0);g.add(o);return o};
  const box=new T3.BoxGeometry(1,1,1);const s=(sx,sy,sz,mat,x,y,z,r)=>{const o=add(box,mat,x,y,z,0,0,r||0);o.scale.set(sx,sy,sz);return o};
  s(46,9,20,m.red,0,0,0);s(14,18,20,m.red,-26,9,0);s(8,12,22,m.gold,24,5,0,.5);s(52,2.2,2.4,m.gold,0,-6.5,-8);s(52,2.2,2.4,m.gold,0,-6.5,8);s(2,7,2,m.gold,-12,-3,-8);s(2,7,2,m.gold,12,-3,-8);s(2,7,2,m.gold,-12,-3,8);s(2,7,2,m.gold,12,-3,8);
  s(14,12,16,m.bag,-17,11,0);/* pytel v saních */ add(new T3.SphereGeometry(7,10,8),m.bag,-17,15,0);
  add(new T3.CylinderGeometry(4.2,6,13,10),m.red,4,12,0);add(new T3.SphereGeometry(3.6,10,8),m.skin,4,20,0);add(new T3.SphereGeometry(3.2,8,6),m.white,6.2,18,0);add(new T3.ConeGeometry(3.6,7,10),m.red,4,25,0);add(new T3.SphereGeometry(1.3,6,5),m.white,4,29,0);
  /* trysky jako u stíhačky: plamen + modré jádro */ this.fl=[];for(const z of[-6,0,6]){const a=add(new T3.ConeGeometry(4,38,10,1,true),m.fl1,-37-19,3,z,0,0,Math.PI/2);const b=add(new T3.ConeGeometry(2.2,24,8,1,true),m.fl2,-37-12,3,z,0,0,Math.PI/2);const c=add(new T3.ConeGeometry(6.5,26,10,1,true),m.fl3,-37-13,3,z,0,0,Math.PI/2);this.fl.push(a,b,c)}
  g.userData.fl=this.fl.slice();g.traverse(o=>{o.frustumCulled=false});return this.pack(g,this.fl)},
 mkBag(gold){const T3=THREE,m=this.M(),g=new T3.Group();const b=new T3.Mesh(new T3.SphereGeometry(9,12,9),gold?m.gold:m.bag);b.scale.set(1,1.15,1);b.position.y=9;g.add(b);const n=new T3.Mesh(new T3.CylinderGeometry(2.6,3.4,4,8),m.gold);n.position.y=20;g.add(n);
  const cv=document.createElement('canvas');cv.width=cv.height=128;const x=cv.getContext('2d');x.fillStyle='#ffd23a';x.font='900 64px Oswald,Impact,sans-serif';x.textAlign='center';x.textBaseline='middle';x.strokeStyle='#5a0410';x.lineWidth=8;x.strokeText('Kč',64,66);x.fillText('Kč',64,66);const tx=new T3.CanvasTexture(cv);tx.colorSpace=T3.SRGBColorSpace;const sp=new T3.Mesh(new T3.PlaneGeometry(13,13),new T3.MeshBasicMaterial({map:tx,transparent:true,depthWrite:false}));sp.material.userData.noTerr=true;sp.position.set(0,10,9.2);g.add(sp);const sp2=sp.clone();sp2.position.z=-9.2;sp2.rotation.y=Math.PI;g.add(sp2);
  const bm=new T3.Mesh(new T3.CylinderGeometry(7,7,90,10,1,true),m.beam);bm.position.y=45;g.add(bm);g.userData.beam=bm;g.traverse(o=>{o.frustumCulled=false});return g},
 mkTree(s){const T3=THREE,m=this.M(),g=new T3.Group();const add=(geo,mat,y)=>{const o=new T3.Mesh(geo,mat);o.position.y=y;g.add(o);return o};
  add(new T3.CylinderGeometry(2.6,3.2,9,8),m.brown,4.5);[[17,22,18],[13.5,20,33],[9.5,17,47]].forEach(([r,h,y])=>{add(new T3.ConeGeometry(r,h,12),m.green,y);const c=add(new T3.ConeGeometry(r*.78,h*.55,12),m.snow,y+h*.22);c.rotation.y=.4});
  add(new T3.SphereGeometry(2.4,8,6),m.star,60);const cols=[m.lr,m.ly,m.lb,m.lg];for(let i=0;i<16;i++){const tier=i%3,r=[15,11.5,8][tier],y=[24,38,51][tier]-(i%2)*4,a=i*2.4;const o=add(new T3.SphereGeometry(1.3,6,5),cols[i%4],y);o.position.x=Math.cos(a)*r*(1-(y-24)/90);o.position.z=Math.sin(a)*r*(1-(y-24)/90)}
  g.scale.setScalar(s);g.traverse(o=>{o.frustumCulled=false});return this.pack(g)},
 mkSnow(){const T3=THREE,N=(typeof isTouch!=='undefined'&&isTouch)?520:900,pos=new Float32Array(N*3);for(let i=0;i<N;i++){pos[i*3]=(Math.random()-.5)*440;pos[i*3+1]=Math.random()*280-100;pos[i*3+2]=(Math.random()-.5)*440}
  const geo=new T3.BufferGeometry();geo.setAttribute('position',new T3.BufferAttribute(pos,3));const cv=document.createElement('canvas');cv.width=cv.height=32;const x=cv.getContext('2d'),g=x.createRadialGradient(16,16,0,16,16,16);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.5,'rgba(255,255,255,.7)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,32,32);
  const mat=new T3.PointsMaterial({size:9,map:new T3.CanvasTexture(cv),transparent:true,depthWrite:false,opacity:.92,color:0xffffff});mat.userData.noTerr=true;const p=new T3.Points(geo,mat);p.frustumCulled=false;p.renderOrder=5;p.userData.N=N;return p},
 // ---------- stopy kol ve sněhu ----------
 trN:(typeof isTouch!=='undefined'&&isTouch)?1300:2600,trI:0,
 tracks(R,w,dt){try{const T3=THREE,sc=R.scene;if(!this.trM){const g=new T3.PlaneGeometry(1,1);g.rotateX(-Math.PI/2);const m=new T3.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.62,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2});m.userData.noTerr=true;const im=new T3.InstancedMesh(g,m,this.trN);im.frustumCulled=false;im.renderOrder=1;im.instanceColor=new T3.InstancedBufferAttribute(new Float32Array(this.trN*3).fill(.5),3);this.trC=new T3.Color;const z=new T3.Matrix4().makeScale(0,0,0);for(let i=0;i<this.trN;i++)im.setMatrixAt(i,z);im.instanceMatrix.needsUpdate=true;sc.add(im);this.trM=im;this.trD=new T3.Object3D();this.trL=new Map}
  const cam=R.cam||R.camera,cx=cam?cam.position.x:0,cz=cam?cam.position.z:0;let ch=false;
  for(const[c,g]of R.cars){if(!g||!g.visible)continue;const px=g.position.x,pz=g.position.z;if(Math.abs(px-cx)>520||Math.abs(pz-cz)>520)continue;let l=this.trL.get(c);if(!l){this.trL.set(c,{x:px,z:pz});continue}
   const dx=px-l.x,dz=pz-l.z,d=Math.hypot(dx,dz);if(d>60){l.x=px;l.z=pz;continue}if(d<9)continue;if(c.air||(c.z&&c.z>8))continue;
   const ux=dx/d,uz=dz/d,hd=typeof c.a==='number'?c.a:null,slip=hd!==null&&Math.abs(Math.sin(hd-Math.atan2(uz,ux)))>.28&&d>12,W=(c.Wd||20)*.3,L=(c.L||44)*.3,ang=-Math.atan2(uz,ux),y=this.gh(px,pz)+.45,D=this.trD;
   for(const sd of[-1,1]){const ox=px-ux*L+(-uz)*sd*W,oz=pz-uz*L+ux*sd*W;D.position.set(ox,y,oz);D.rotation.set(0,ang,0);D.scale.set(d*1.15,1,2.4);D.updateMatrix();this.trM.setMatrixAt(this.trI,D.matrix);this.trC.setHex(slip?0x4d4238:0x7d8696);this.trM.setColorAt(this.trI,this.trC);this.trM.instanceMatrix.addUpdateRange(this.trI*16,16);this.trM.instanceColor.addUpdateRange(this.trI*3,3);this.trI=(this.trI+1)%this.trN;ch=true}
   l.x=px;l.z=pz}
  if(ch){this.trM.instanceMatrix.needsUpdate=true;this.trM.instanceColor.needsUpdate=true}}catch(e){if(!this.trW){this.trW=1;console.warn('ADVtr',e)}}},
 whitenFar(){const F=typeof TERR!=='undefined'&&TERR.farG;if(!F||this.far)return;this.far=true;F.traverse(o=>{const c=o.geometry&&o.geometry.attributes&&o.geometry.attributes.color;if(!c)return;for(let i=0;i<c.count;i++){const k=.72;c.setXYZ(i,c.getX(i)*(1-k)+.9*k,c.getY(i)*(1-k)+.94*k,c.getZ(i)*(1-k)+1*k)}c.needsUpdate=true})},
 // ---------- sníh na střechách a ulicích (shader) + sosulky (r3.js) + oblečení lidí ----------
 snowOn:false,
 patch(T3){if(!this.act()||this.patched)return;this.patched=true;this.snowOn=true;const code=`
#ifndef FLAT_SHADED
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
  const M=this.mats;if(M){const ph=Math.floor(t*1.6)%4;M.lr.color.setHex(ph===0?0xff3030:0x701010);M.ly.color.setHex(ph===1?0xffd23a:0x6a5410);M.lb.color.setHex(ph===2?0x4aa8ff:0x153a66);M.lg.color.setHex(ph===3?0x4aff8a:0x155a30)}
  for(const tr of this.trees){if(!tr.g){tr.g=this.mkTree(tr.s);sc.add(tr.g)}tr.g.position.set(tr.x,this.gh(tr.x,tr.y),tr.y)}
  const S=this.santa;if(S){if(!S.g){S.g=this.mkSanta();sc.add(S.g)}const y=this.gh(S.x,S.y)+Math.max(140,(w.player&&w.player.air?(w.player.z||0)-this.gh(S.x,S.y)+40:0))+Math.sin(t*2)*4;S.g.position.set(S.x,y,S.y);S.g.rotation.set(0,-Math.atan2(S.dy,S.dx),Math.sin(t*1.7)*.05);
   for(const f of S.g.userData.fl){const k=.75+Math.random()*.5;f.scale.set(1,k,1)}}
  for(const b of this.bags){if(!b.g){b.g=this.mkBag(b.gold);sc.add(b.g)}
   b.g.position.set(b.x,b.z-9,b.y);b.g.rotation.y=t*1.4;b.g.userData.beam.visible=!!b.land;b.g.scale.setScalar(b.land?1+Math.sin(t*5)*.05:1)}}
};
/* Zimní pozdrav při vstupu do hry (1× denně během adventu) + vánoční dárek */
window.ADV=ADV;
/* 3D motor čeká, až hráč pozdrav zavře (jinak start 3D zablokuje stránku a tlačítko nereaguje) */
ADV.gate=null;
(()=>{if(!ADV.act()||/[?&]nogreet/.test(location.search))return;const d=new Date().toISOString().slice(0,10),im=new Image();let n=0,open=null;im.src='art/greet_2026.webp?v=1';
 const tm=setInterval(()=>{let S=null;try{S=SAVE}catch(e){}if(!S){if(++n>300)clearInterval(tm);return}clearInterval(tm);const big=!S.ny27;if(S.advGreet===d&&!big)return;const gift=big?100000:2000;
  ADV.gate=new Promise(r=>{open=r});let shown=false;
  const show=()=>{if(shown)return;shown=true;try{const o=document.createElement('div');o.id='advG';
   o.style.cssText='position:fixed;left:0;right:0;top:0;height:100vh;height:100dvh;z-index:200;background:rgba(5,6,14,.93);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;box-sizing:border-box;padding:calc(10px + env(safe-area-inset-top)) 12px calc(18px + env(safe-area-inset-bottom));font-family:Bangers,Impact,sans-serif;touch-action:manipulation;cursor:pointer';
   im.alt='Veselé Vánoce';im.style.cssText='display:block;flex:0 1 auto;min-height:0;max-width:min(100%,560px);max-height:100%;aspect-ratio:2/3;object-fit:contain;border-radius:14px;border:3px solid #ffcc1a;box-sizing:border-box;box-shadow:0 0 40px #ff2e88aa';
   o.appendChild(im);o.insertAdjacentHTML('beforeend','<div style="flex:none;color:#ffcc1a;font-size:20px;letter-spacing:.05em;text-align:center">🎁 '+(big?'Novoroční':'Vánoční')+' dárek od ZORYX: +'+gift.toLocaleString('cs-CZ')+' Kč</div><button style="flex:none;font:inherit;font-size:26px;letter-spacing:.06em;padding:12px 44px;border:2px solid #000;background:#ffcc1a;color:#111;border-radius:10px;box-shadow:3px 3px 0 #000">HRÁT ▶</button>');
   let done=false;o.onclick=e=>{if(done)return;done=true;o.remove();S.advGreet=d;S.ny27=1;S.cash=(S.cash||0)+gift;try{save()}catch(e){}
    const go=()=>setTimeout(open,120),cn=document.getElementById('consent'),bs=document.getElementById('bStart');
    if(cn&&cn.classList.contains('on')){/* nejdřív souhlas: 3D až po odpovědi, HRÁT nebo za 6 s */for(const id of['cYes','cNo','bStart']){const b=document.getElementById(id);b&&b.addEventListener('click',go)}setTimeout(open,6000)}
    else{if(e.target.tagName==='BUTTON'&&bs){try{Snd.unlock()}catch(e){}setTimeout(()=>{try{bs.click()}catch(e){}go()},60)}else go()}};
   document.body.appendChild(o)}catch(e){open()}};
  if(im.complete)show();else{im.onload=show;im.onerror=()=>{shown=true;open()};setTimeout(show,2500)}},60)})();
