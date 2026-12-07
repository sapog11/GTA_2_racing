/* ✈ LETADLA — free flight over Ústí & Děčín: sport plane, fighter jet, airliner.
   The player's car object becomes the aircraft (p.air = type). Indestructible: buildings/ground just bounce it. */
const PLANES={
 sport:{name:'SPORTOVNÍ LETADLO',ic:'🛩️',min:200,cruise:430,max:720,turn:1.9,roll:3.4,pitch:1.7,len:60,wpn:['mg']},
 jet:{name:'STÍHAČKA',ic:'🛦',min:360,cruise:820,max:1600,turn:1.45,roll:4,pitch:1.35,len:120,wpn:['cannon','rocket']},
 liner:{name:'DOPRAVNÍ LETADLO',ic:'✈️',min:330,cruise:620,max:950,turn:.75,roll:1.5,pitch:.75,len:320,wpn:[]}
};
const FWPN={mg:{n:'KULOMET',cd:.065},cannon:{n:'KANÓN',cd:.085},rocket:{n:'NAVÁDĚNÉ RAKETY',cd:.75}};
const FLY={on:false,wi:0,cd:0,side:1,shots:[],trail:[],k:{},joy:{id:null,x:0,y:0,ox:0,oy:0},tfire:false,tboost:false,tbrake:false,lock:null,lockT:0,gT:0,gH:0,open:false};
const flyM=1/5; // units -> metres (T=48 units = 9.6 m)

/* ---------- models (built in metres, nose +X, up +Y, wings along Z) ---------- */
function flyMat(c,o){const m=new THREE.MeshStandardMaterial(Object.assign({color:c,metalness:.35,roughness:.45},o||{}));if(!(o&&o.emissive)){const C=new THREE.Color(c),l=C.r*.3+C.g*.55+C.b*.15;m.emissive=C.multiplyScalar(.2*(1-l*.75))}return m}
function flyWing(pts,th,mat){const s=new THREE.Shape();s.moveTo(pts[0][0],pts[0][1]);for(let i=1;i<pts.length;i++)s.lineTo(pts[i][0],pts[i][1]);
 const g=new THREE.ExtrudeGeometry(s,{depth:th,bevelEnabled:true,bevelThickness:th*.35,bevelSize:th*.35,bevelSegments:1});g.rotateX(-Math.PI/2);g.translate(0,-th/2,0);g.computeVertexNormals();return new THREE.Mesh(g,mat)}
function flyBody(len,r,mat,noseL,tailL,tailR){const T3=THREE,grp=new T3.Group(),mid=len-noseL-tailL;
 const c=new T3.Mesh(new T3.CylinderGeometry(r,r,mid,24,1,true),mat);c.rotation.z=Math.PI/2;c.position.x=(tailL-noseL)/2;grp.add(c);
 const n=new T3.Mesh(new T3.SphereGeometry(r,24,12,0,Math.PI*2,0,Math.PI/2),mat);n.scale.set(1,noseL/r,1);n.rotation.z=-Math.PI/2;n.position.x=mid/2+(tailL-noseL)/2;grp.add(n);
 const t=new T3.Mesh(new T3.CylinderGeometry(r,tailR,tailL,24,1,true),mat);t.rotation.z=Math.PI/2;t.position.x=-mid/2+(tailL-noseL)/2-tailL/2;grp.add(t);
 const cap=new T3.Mesh(new T3.CircleGeometry(tailR,16),mat);cap.rotation.y=-Math.PI/2;cap.position.x=t.position.x-tailL/2;grp.add(cap);return grp}
function flyNav(grp,z,x,y){const r=new THREE.Mesh(new THREE.SphereGeometry(.25,8,6),new THREE.MeshBasicMaterial({color:0xff2020})),g=new THREE.Mesh(new THREE.SphereGeometry(.25,8,6),new THREE.MeshBasicMaterial({color:0x20ff40}));r.position.set(x,y,-z);g.position.set(x,y,z);grp.add(r,g)}
function flyModel(type){const T3=THREE,g=new T3.Group(),inner=new T3.Group();g.add(inner);const U={};
 const glass=flyMat(0x1a2533,{metalness:.9,roughness:.08,emissive:0x0a1420});
 if(type==='sport'){const red=flyMat(0xd6262b),wh=flyMat(0xdedfdc,{emissive:0x141414}),dk=flyMat(0x222428);
  inner.add(flyBody(7.2,.62,wh,1.1,2.8,.18));
  const cowl=new T3.Mesh(new T3.CylinderGeometry(.66,.5,1.1,24),red);cowl.rotation.z=Math.PI/2;cowl.position.x=3.1;inner.add(cowl);
  const w=flyWing([[1.3,-4.4],[1.3,4.4],[-.1,4.1],[-.25,-4.1]],.16,red);w.position.y=-.35;inner.add(w);
  for(const s of[-1,1]){const st=new T3.Mesh(new T3.BoxGeometry(1.2,.05,1.8),wh);st.position.set(.6,-.24,s*2.9);inner.add(st)}
  const hs=flyWing([[-2.6,-1.6],[-2.6,1.6],[-3.4,1.4],[-3.5,-1.4]],.08,red);hs.position.y=.05;inner.add(hs);
  const vs=flyWing([[-2.4,0],[-3.5,0],[-3.6,1.5],[-3.1,1.5]],.08,red);vs.rotation.x=Math.PI/2;vs.position.set(0,.2,-.04);inner.add(vs);
  const can=new T3.Mesh(new T3.SphereGeometry(.55,20,12,0,Math.PI*2,0,Math.PI/2),glass);can.scale.set(1.8,.75,.9);can.position.set(.4,.5,0);inner.add(can);
  for(const s of[-1,1]){const leg=new T3.Mesh(new T3.BoxGeometry(.12,1,.12),dk);leg.position.set(1.4,-.9,s*.9);leg.rotation.x=s*.35;inner.add(leg);const wl=new T3.Mesh(new T3.CylinderGeometry(.3,.3,.18,14),dk);wl.rotation.x=Math.PI/2;wl.position.set(1.4,-1.35,s*1.08);inner.add(wl)}
  const prop=new T3.Mesh(new T3.CircleGeometry(1.15,24),new T3.MeshBasicMaterial({color:0x333333,transparent:true,opacity:.25,side:T3.DoubleSide,depthWrite:false}));prop.rotation.y=Math.PI/2;prop.position.x=3.72;inner.add(prop);
  const blade=new T3.Mesh(new T3.BoxGeometry(.06,2.3,.16),dk);blade.position.x=3.7;inner.add(blade);U.prop=blade;
  const spin=new T3.Mesh(new T3.ConeGeometry(.22,.45,14),red);spin.rotation.z=-Math.PI/2;spin.position.x=3.85;inner.add(spin);
  flyNav(inner,4.4,.5,-.35);U.len=7.4}
 else if(type==='jet'){const gr=flyMat(0x75808a,{metalness:.55,roughness:.38}),dk=flyMat(0x3a4047,{metalness:.6,roughness:.4});
  inner.add(flyBody(15,.85,gr,4.2,2.6,.62));
  const can=new T3.Mesh(new T3.SphereGeometry(.62,20,12,0,Math.PI*2,0,Math.PI/2),glass);can.scale.set(3,1,.95);can.position.set(3.4,.55,0);inner.add(can);
  for(const s of[-1,1]){const intk=new T3.Mesh(new T3.CylinderGeometry(.5,.42,4.4,14,1,true),dk);intk.rotation.z=Math.PI/2;intk.scale.set(1,1,.75);intk.position.set(.4,-.3,s*1.0);inner.add(intk)}
  const w=flyWing([[2.6,-.8],[2.6,.8],[-1.6,5.2],[-3.2,5.2],[-3.4,-5.2],[-1.6,-5.2]],.2,gr);w.position.y=-.2;inner.add(w);
  const hs=flyWing([[-4.4,-.6],[-4.4,.6],[-6.6,2.9],[-7.4,2.9],[-7.5,-2.9],[-6.6,-2.9]],.12,gr);hs.position.y=-.1;inner.add(hs);
  for(const s of[-1,1]){const vs=flyWing([[-3.6,0],[-6.9,0],[-7.6,3.2],[-6.2,3.2]],.12,gr);vs.rotation.x=Math.PI/2;vs.rotation.y=s*.28;vs.position.set(0,.4,s*.95);inner.add(vs)}
  const noz=new T3.Mesh(new T3.CylinderGeometry(.62,.72,1,20,1,true),dk);noz.rotation.z=Math.PI/2;noz.position.x=-7.6;inner.add(noz);
  const ab=new T3.Mesh(new T3.ConeGeometry(.6,4.5,16,1,true),new T3.MeshBasicMaterial({color:new T3.Color(1,.55,.2).multiplyScalar(2.5),transparent:true,opacity:.85,blending:T3.AdditiveBlending,depthWrite:false}));ab.rotation.z=Math.PI/2;ab.position.x=-10.2;inner.add(ab);U.ab=ab;
  U.mis=[];for(const s of[-1,1])for(const z of[2.3,3.7]){const m=new T3.Group(),b=new T3.Mesh(new T3.CylinderGeometry(.14,.14,2.6,10),flyMat(0xe8e8e8)),tip=new T3.Mesh(new T3.ConeGeometry(.14,.5,10),flyMat(0x9a2020));b.rotation.z=Math.PI/2;tip.rotation.z=-Math.PI/2;tip.position.x=1.55;m.add(b,tip);m.position.set(-1.2,-.55,s*z);inner.add(m);U.mis.push(m)}
  flyNav(inner,5.2,-2.6,-.2);U.len=15}
 else{const wh=flyMat(0xd9dde3,{metalness:.3,roughness:.5,emissive:0x15171a}),bl=flyMat(0x1d4fa8),gy=flyMat(0xb7bcc4,{metalness:.6,roughness:.35});
  inner.add(flyBody(40,2,wh,4.6,9,.4));
  for(const s2 of[-1,1]){const st=new T3.Mesh(new T3.BoxGeometry(31,.32,.06),bl);st.position.set(-1,.05,s2*1.97);inner.add(st);const st2=new T3.Mesh(new T3.BoxGeometry(31,.12,.06),flyMat(0xc8a030));st2.position.set(-1,-.25,s2*1.95);inner.add(st2)}
  const winM=new T3.MeshBasicMaterial({color:0x223344}),wg=new T3.BoxGeometry(.32,.38,.05),win=new T3.InstancedMesh(wg,winM,2*40);let n=0;const m4=new T3.Matrix4();for(const s of[-1,1])for(let i=0;i<40;i++){m4.makeTranslation(13.5-i*.68,.55,s*1.98);win.setMatrixAt(n++,m4)}inner.add(win);
  const cw=new T3.Mesh(new T3.BoxGeometry(1.2,.5,3.2),winM);cw.position.set(17.2,.75,0);cw.rotation.z=-.35;inner.add(cw);
  const w=flyWing([[3.5,-1.8],[3.5,1.8],[-6.5,17.5],[-8.3,17.5],[-3.2,1.8],[-3.2,-1.8],[-8.3,-17.5],[-6.5,-17.5]],.45,wh);w.position.y=-1.1;inner.add(w);
  for(const s of[-1,1]){const lt=flyWing([[-6.3,0],[-8.2,0],[-8.6,1.6],[-7.9,1.6]],.1,bl);lt.rotation.x=Math.PI/2;lt.position.set(0,-.9,s*17.5);inner.add(lt)}
  for(const s of[-1,1]){const e=new T3.Mesh(new T3.CylinderGeometry(1.05,.85,4.2,20),gy);e.rotation.z=Math.PI/2;e.position.set(.6,-2.1,s*6.3);inner.add(e);const fan=new T3.Mesh(new T3.CircleGeometry(.95,20),flyMat(0x222428));fan.rotation.y=Math.PI/2;fan.position.set(2.72,-2.1,s*6.3);inner.add(fan);const py=new T3.Mesh(new T3.BoxGeometry(2.5,.9,.3),wh);py.position.set(.3,-1.5,s*6.3);inner.add(py)}
  const hs=flyWing([[-14.5,-1],[-14.5,1],[-18.5,7],[-19.8,7],[-19.6,-7],[-18.5,-7]],.25,wh);hs.position.y=.6;inner.add(hs);
  const vs=flyWing([[-12.5,0],[-19.8,0],[-21.2,8.2],[-18.6,8.2]],.25,bl);vs.rotation.x=Math.PI/2;vs.position.set(0,1.4,-.12);inner.add(vs);
  flyNav(inner,17.6,-7.3,-1.1);U.len=40}
 inner.traverse(o=>{if(o.isMesh){o.frustumCulled=false}});
 const sh=new T3.Mesh(new T3.CircleGeometry(1,24),new T3.MeshBasicMaterial({color:0,transparent:true,opacity:.35,depthWrite:false}));sh.rotation.x=-Math.PI/2;sh.renderOrder=2;U.sh=sh;
 const k=8;inner.scale.setScalar(k);const L1=new T3.PointLight(0xdde6ff,.55,U.len*k*3.2,1.2);L1.position.set(-U.len*k*.3,U.len*k*.45,0);g.add(L1);
 const bc=new T3.Mesh(new T3.SphereGeometry(.3,8,6),new T3.MeshBasicMaterial({color:new T3.Color(1,.15,.1).multiplyScalar(3)}));bc.position.set(0,type==='liner'?2.1:type==='jet'?1:.8,0);inner.add(bc);U.bc=bc;g.userData=U;return g}

/* ---------- helpers ---------- */
function flyGround(x,y){const R=R3;if(!R||!R.chunks)return 0;const S=R.CH*T,k=R.chunkKey(Math.floor(x/S),Math.floor(y/S)),c=R.chunks.get(k);if(!c||!c.grp)return 0;
 const rc=FLY.rc||(FLY.rc=new THREE.Raycaster());FLY.v0=FLY.v0||new THREE.Vector3();FLY.v1=FLY.v1||new THREE.Vector3(0,-1,0);rc.set(FLY.v0.set(x,3000,y),FLY.v1);rc.far=3200;
 const h=rc.intersectObject(c.grp,true);for(const q of h){if(q.object.material&&q.object.material.transparent)continue;return Math.max(0,q.point.y)}return 0}
function flyFwd(p){const cp=Math.cos(p.pitch||0);return{x:Math.cos(p.a)*cp,y:Math.sin(p.a)*cp,z:Math.sin(p.pitch||0)}}
function flyRoad(x,y){let best=null,bd=1e18;if(typeof RG==='undefined'||!RG.edges)return null;for(const E of RG.edges){if(E.w<1.2)continue;for(let i=1;i<E.pts.length;i++){const A=E.pts[i-1],B=E.pts[i],dx=B.x-A.x,dy=B.y-A.y,l2=dx*dx+dy*dy||1;let t=((x-A.x)*dx+(y-A.y)*dy)/l2;t=t<0?0:t>1?1:t;const qx=A.x+dx*t,qy=A.y+dy*t,d=(qx-x)**2+(qy-y)**2;if(d<bd){bd=d;best={x:qx,y:qy,a:Math.atan2(dy,dx)}}}}return best}
function flyCanHit(c){return !(c.st&&c.st.police&&!c.st.gang)&&c.kind!=='police'&&c.kind!=='net'&&!c.wreck&&!c.air}

/* ---------- enter / leave ---------- */
function flyStart(type){const w=G.world,p=w&&w.player;if(!p||G.mode!=='roam'||G.zombie||G.vs)return;const P=PLANES[type];
 Object.assign(p,{air:type,z:Math.max(260,(p.z||0)+260),pitch:.08,roll:0,spd:P.cruise,vz:0});p.v=P.cruise*.3;FLY.on=true;FLY.wi=0;FLY.shots.length=0;FLY.lock=null;FLY.mesh&&R3.scene.remove(FLY.mesh)&&R3.scene.remove(FLY.mesh.userData.sh);
 FLY.mesh=flyModel(type);R3.scene.add(FLY.mesh);R3.scene.add(FLY.mesh.userData.sh);R3.cp=null;FLY.cam=null;document.body.classList.add('flying');FLY.open=false;flyDraw();$('flyTouch').classList.toggle('on',!!isTouch);
 const a=$('area');a.textContent=P.ic+' '+P.name;a.classList.add('on');areaT=2.5;FLY.tip=8}
function flyEnd(){const w=G.world,p=w&&w.player;FLY.on=false;document.body.classList.remove('flying');if(FLY.mesh){R3.scene.remove(FLY.mesh);R3.scene.remove(FLY.mesh.userData.sh);FLY.mesh=null}
 if(FLY.tr)FLY.tr.count=0;if(FLY.sm)FLY.sm.count=0;FLY.shots.length=0;FLY.trail.length=0;if(R3.cam.far!==5200){R3.cam.far=5200;R3.cam.updateProjectionMatrix()}R3.fogMul=1;
 if(p&&p.air){const r=flyRoad(p.x,p.y);if(r){p.x=r.x;p.y=r.y;p.a=r.a}p.air=null;p.z=0;p.pitch=p.roll=0;p.v=0;p.vx=p.vy=0;R3.cp=null}flyDraw()}

/* ---------- physics + weapons (called from updateWorld for the player) ---------- */
function flyPhys(w,p,ctl,dt){const P=PLANES[p.air],K=FLY.k,J=FLY.joy;
 let roll=(K.ArrowRight||K.KeyD?1:0)-(K.ArrowLeft||K.KeyA?1:0),pit=(K.ArrowUp?1:0)-(K.ArrowDown?1:0),thr=(K.KeyW?1:0)-(K.KeyS?1:0);
 if(J.id!==null){roll=J.x;pit=-J.y}if(typeof GP!=='undefined'&&GP.on){if(Math.abs(GP.steer)>.05)roll=GP.steer;if(Math.abs(GP.thr)>.05)pit=GP.thr}
 const boost=K.ShiftLeft||K.ShiftRight||FLY.tboost,brake=FLY.tbrake;if(boost)thr=1;if(brake)thr=-1;
 p.roll+=((roll*1.15)-p.roll)*Math.min(1,dt*P.roll*.8);
 if(pit)p.pitch+=pit*P.pitch*dt;else p.pitch*=1-dt*.6;p.pitch=clamp(p.pitch,-1.25,1.25);
 p.a+=P.turn*Math.sin(p.roll)*dt*(.55+.45*Math.cos(p.pitch));
 const tgt=thr>0?(boost&&p.air==='jet'?P.max:P.cruise+(P.max-P.cruise)*.55):thr<0?P.min:P.cruise;p.spd+=(tgt-p.spd)*Math.min(1,dt*.7);p.spd-=Math.sin(p.pitch)*180*dt;p.spd=clamp(p.spd,P.min*.85,P.max*1.05);
 const h=p.spd*Math.cos(p.pitch);p.vx=Math.cos(p.a)*h;p.vy=Math.sin(p.a)*h;p.vz=p.spd*Math.sin(p.pitch);
 p.x=clamp(p.x+p.vx*dt,200,MAPPX-200);p.y=clamp(p.y+p.vy*dt,200,MAPPY-200);if(p.x<=200||p.x>=MAPPX-200||p.y<=200||p.y>=MAPPY-200){p.a+=Math.PI*dt*1.5}
 p.z+=p.vz*dt;p.z=Math.min(p.z,3400);p.v=Math.min(260,p.spd*.32);p.boost=!!(boost&&p.air==='jet');p.hp=p.maxhp;p.steer=roll;
 // indestructible: ground & roofs push the plane up (sampled ahead of the nose)
 FLY.gT-=dt;if(FLY.gT<=0||p.z<FLY.gH+60){FLY.gT=.12;const la=Math.min(.35,120/Math.max(1,p.spd));FLY.gH=Math.max(flyGround(p.x,p.y),flyGround(p.x+p.vx*la,p.y+p.vy*la))}
 const fl=FLY.gH+P.len*.12+4;if(p.z<fl){const hard=p.vz<-120||FLY.gH>12;p.z=fl;if(p.pitch<.05)p.pitch=hard?.32:.05;if(hard){shake(6);if(!FLY.bumpT||w.t-FLY.bumpT>.6){FLY.bumpT=w.t;Snd.crash&&Snd.crash(.4);sparks(w,p.x,p.y,10,'#ffd27a')}}}
 // weapons
 FLY.cd-=dt;const L=P.wpn;if(L.length){const wk=L[FLY.wi%L.length];if(wk==='rocket')flyLockScan(w,p,dt);else FLY.lock=null;
  const fire=K.Space||K.KeyF||K.KeyK||K.ControlLeft||FLY.tfire||(typeof ZG!=='undefined'&&ZG.mfire)||(typeof GP!=='undefined'&&GP.on&&G.keys.f);if(fire&&FLY.cd<=0)flyShoot(w,p,wk)}
 flyShots(w,dt)}
function flyLockScan(w,p,dt){const f=flyFwd(p);let best=null,bs=.93;const cand=[];for(const c of w.cars)if(c!==p&&flyCanHit(c))cand.push(c);for(const q of w.peds)if(!(q.down>0))cand.push(q);
 for(const c of cand){const dx=c.x-p.x,dy=c.y-p.y,dz=(c.zz||4)-p.z,d=Math.hypot(dx,dy,dz);if(d>3200||d<80)continue;const s=(dx*f.x+dy*f.y+dz*f.z)/d;if(s>bs){bs=s;best=c}}
 if(best!==FLY.lock){FLY.lock=best;FLY.lockT=0}else if(best)FLY.lockT+=dt}
function flyShoot(w,p,wk){const f=flyFwd(p),P=PLANES[p.air],sa=Math.sin(p.a),ca=Math.cos(p.a);
 if(wk==='rocket'){FLY.cd=FWPN.rocket.cd;FLY.side=-FLY.side;const off=FLY.side*(p.air==='jet'?14:6);const v=Math.max(1700,p.spd+1100);
  FLY.shots.push({k:'r',x:p.x-sa*off,y:p.y+ca*off,z:p.z-4,vx:f.x*v,vy:f.y*v,vz:f.z*v,life:4.5,tg:FLY.lockT>.35?FLY.lock:null,sm:0});Snd.pb&&Snd.pb('blowoff',.6,.7)||Snd.shot();return}
 const can=wk==='cannon';FLY.cd=FWPN[wk].cd;FLY.side=-FLY.side;const v=p.spd+(can?2600:2900),off=can?FLY.side*3:FLY.side*5;
 const sp=.012,ax=f.x+(Math.random()-.5)*sp,ay=f.y+(Math.random()-.5)*sp,az=f.z+(Math.random()-.5)*sp;
 FLY.shots.push({k:can?'c':'m',x:p.x+ca*P.len*.45-sa*off,y:p.y+sa*P.len*.45+ca*off,z:p.z+f.z*P.len*.45-2,vx:ax*v,vy:ay*v,vz:az*v,life:1.6});w.muzzle=.04;Snd.shot()}
function flyImpact(w,s,x,y,z,car){if(s.k==='r'){blast(w,x,y,120,160);for(let i=0;i<6;i++)FLY.trail.push({x:x+rr(-20,20),y:y+rr(-20,20),z:z+rr(0,25),t:0,max:rr(1.2,2.2),s:rr(18,34),fire:i<3});return}
 if(s.k==='c'){blast(w,x,y,42,38);return}
 sparks(w,x,y,5,'#ffd27a');if(car)hurt(car,16);for(const q of w.peds)if(Math.abs(q.x-x)<16&&Math.abs(q.y-y)<16&&!(q.down>0)){q.down=2.2;q.kvx=rr(-60,60);q.kvy=rr(-60,60)}}
function flyShots(w,dt){for(let i=FLY.shots.length-1;i>=0;i--){const s=FLY.shots[i];s.life-=dt;
  if(s.k==='r'){const t=s.tg;if(t&&(w.cars.includes(t)||w.peds.includes(t))&&!t.wreck){const dx=t.x-s.x,dy=t.y-s.y,dz=4-s.z,d=Math.hypot(dx,dy,dz)||1,v=Math.hypot(s.vx,s.vy,s.vz),k=Math.min(1,dt*3.2);s.vx+=(dx/d*v-s.vx)*k;s.vy+=(dy/d*v-s.vy)*k;s.vz+=(dz/d*v-s.vz)*k}
   s.sm-=dt;if(s.sm<=0){s.sm=.025;FLY.trail.push({x:s.x,y:s.y,z:s.z,t:0,max:1.4,s:rr(5,9)})}}
  const st=Math.max(1,Math.ceil(Math.hypot(s.vx,s.vy,s.vz)*dt/30));let hit=false;
  for(let j=0;j<st&&!hit;j++){s.x+=s.vx*dt/st;s.y+=s.vy*dt/st;s.z+=s.vz*dt/st;
   if(s.z<40){for(const c of w.cars){if(c===w.player||!flyCanHit(c))continue;if(Math.abs(c.x-s.x)<(c.L||42)*.55&&Math.abs(c.y-s.y)<(c.L||42)*.55&&s.z<22){flyImpact(w,s,s.x,s.y,s.z,c);hit=true;break}}}
   if(!hit&&s.z<300){const gh=s.z<130?flyGround(s.x,s.y):0;if(s.z<=gh+1){flyImpact(w,s,s.x,s.y,gh,null);hit=true}}}
  if(hit||s.life<=0||s.z<-5){if(!hit&&s.k==='r'&&s.life<=0)flyImpact(w,s,s.x,s.y,Math.max(0,s.z),null);FLY.shots.splice(i,1)}}
 for(let i=FLY.trail.length-1;i>=0;i--){const q=FLY.trail[i];q.t+=dt;q.z+=dt*8;if(q.t>q.max)FLY.trail.splice(i,1)}if(FLY.trail.length>400)FLY.trail.splice(0,FLY.trail.length-400)}

/* ---------- camera (called from R3.camFor) ---------- */
function flyCam(R,w,dt){const C=R.cam,p=w.player,P=PLANES[p.air],f=flyFwd(p),L=P.len;
 if(C.far!==14000){C.far=14000;C.near=4;C.updateProjectionMatrix()}R.fogMul=.32;
 const D=L*1.05+40,H=L*.28+14;const tx=p.x-f.x*D,ty=p.z-f.z*D+H,tz=p.y-f.y*D;
 const c=FLY.cam||(FLY.cam={x:tx,y:ty,z:tz});const k=Math.min(1,dt*9);c.x+=(tx-c.x)*k;c.y+=(ty-c.y)*k;c.z+=(tz-c.z)*k;
 const sk=shakeA*.5;C.position.set(c.x+rr(-sk,sk),Math.max(c.y,(FLY.gH||0)+12),c.z+rr(-sk,sk));
 const q=FLY.q||(FLY.q=new THREE.Quaternion()),ax=FLY.ax||(FLY.ax=new THREE.Vector3());ax.set(f.x,f.z,f.y).normalize();q.setFromAxisAngle(ax,p.roll*.45);C.up.set(0,1,0).applyQuaternion(q);
 C.lookAt(p.x+f.x*L*1.2,p.z+f.z*L*1.2+L*.12,p.y+f.y*L*1.2);C.up.set(0,1,0);
 C.fov+=((64+Math.min(16,p.spd/90)+(p.boost?8:0))-C.fov)*Math.min(1,dt*3);C.updateProjectionMatrix();
 R.focus={x:p.x+f.x*700,y:p.y+f.y*700,r:Math.min(isTouch?2300:3200,1500+p.z*1.1)}}

/* ---------- render plane, shots, trails (called before R3.render) ---------- */
function flyRender(w,dt){if(!FLY.on||!FLY.mesh||!w.player||!w.player.air)return;const p=w.player,g=FLY.mesh,U=g.userData,T3=THREE;
 g.position.set(p.x,p.z,p.y);g.rotation.set(0,0,0);g.rotation.order='YZX';g.rotation.y=-p.a;g.rotation.z=p.pitch;g.rotation.x=p.roll;
 if(U.prop)U.prop.rotation.x+=dt*40;U.bc.visible=(w.t*1.6%1)<.12;if(U.ab){U.ab.visible=!!p.boost;U.ab.scale.set(1,.8+Math.random()*.4,1)}
 if(U.mis){const n=PLANES[p.air].wpn[FLY.wi%2]==='rocket'?4:4;for(let i=0;i<U.mis.length;i++)U.mis[i].visible=FLY.cd<.2||i%2!==(FLY.side>0?0:1)}
 const gh=FLY.gH||0,alt=p.z-gh;U.sh.position.set(p.x,gh+1.2,p.y);U.sh.scale.setScalar(PLANES[p.air].len*.45*(1+alt/900));U.sh.material.opacity=Math.max(0,.4-alt/1400);
 if(!FLY.tr){FLY.tr=new T3.InstancedMesh(new T3.BoxGeometry(1,1,1),new T3.MeshBasicMaterial({color:new T3.Color(1,.78,.35).multiplyScalar(3),transparent:true,blending:T3.AdditiveBlending,depthWrite:false}),400);FLY.tr.frustumCulled=false;R3.scene.add(FLY.tr);
  FLY.sm=new T3.InstancedMesh(new T3.SphereGeometry(1,8,6),new T3.MeshBasicMaterial({color:0xcfcfcf,transparent:true,opacity:.45,depthWrite:false}),400);FLY.sm.frustumCulled=false;FLY.sm.instanceColor=null;R3.scene.add(FLY.sm);
  FLY.m4=new T3.Matrix4();FLY.qq=new T3.Quaternion();FLY.vx=new T3.Vector3(1,0,0);FLY.vd=new T3.Vector3();FLY.vp=new T3.Vector3();FLY.vs=new T3.Vector3()}
 let n=0;for(const s of FLY.shots){if(n>=400)break;FLY.vd.set(s.vx,s.vz,s.vy).normalize();FLY.qq.setFromUnitVectors(FLY.vx,FLY.vd);const r=s.k==='r';FLY.m4.compose(FLY.vp.set(s.x,s.z,s.y),FLY.qq,FLY.vs.set(r?14:46,r?3.2:2.2,r?3.2:2.2));FLY.tr.setMatrixAt(n++,FLY.m4)}
 FLY.tr.count=n;FLY.tr.instanceMatrix.needsUpdate=true;n=0;FLY.qq.identity();
 for(const q of FLY.trail){if(n>=400)break;const a=q.t/q.max,sc=q.s*(1+a*1.8);FLY.m4.compose(FLY.vp.set(q.x,q.z,q.y),FLY.qq,FLY.vs.set(sc,sc,sc));FLY.sm.setMatrixAt(n++,FLY.m4)}
 FLY.sm.count=n;FLY.sm.instanceMatrix.needsUpdate=true;
 // HUD
 if(FLY.tip>0){FLY.tip-=dt;const h=$('hint');if(h)h.textContent=isTouch?'':'←→ náklon • ↑↓ nahoru/dolů • W/S rychlost • SHIFT přídavné spalování • MEZERNÍK/MYŠ střelba • Q zbraň • V přistát'}const hud=$('flyHud');if(hud){const P=PLANES[p.air],wk=P.wpn.length?P.wpn[FLY.wi%P.wpn.length]:null;hud.innerHTML=`<b>${P.ic} ${P.name}</b><span>${Math.round(p.spd*.42*1.6)} km/h</span><span>▲ ${Math.round(alt*flyM)} m</span>${wk?`<span class="w">${FWPN[wk].n}</span>`:'<span class="w">BEZ ZBRANÍ</span>'}`}
 const lk=$('flyLock');if(lk){const t=FLY.lock;if(t&&PLANES[p.air].wpn[FLY.wi%2]==='rocket'){const v=FLY.vp.set(t.x,6,t.y).project(R3.cam);if(v.z<1){lk.style.display='block';lk.style.left=((v.x+1)/2*VW)+'px';lk.style.top=((1-v.y)/2*VH)+'px';lk.classList.toggle('ok',FLY.lockT>.35)}else lk.style.display='none'}else lk.style.display='none'}}

/* ---------- UI ---------- */
function flyWpn(){const w=G.world,p=w&&w.player;if(!p||!p.air)return;const L=PLANES[p.air].wpn;if(L.length<2)return;FLY.wi=(FLY.wi+1)%L.length;const a=$('area');a.textContent='🎯 '+FWPN[L[FLY.wi]].n;a.classList.add('on');areaT=1.6}
function flyDraw(){let b=$('flyB');const p=G.world&&G.world.player,can=G.mode==='roam'&&!G.zombie&&!G.vs&&p&&!(typeof VS!=='undefined'&&VS.on);
 if(!b){b=document.createElement('button');b.id='flyB';b.onclick=e=>{e.stopPropagation();Snd.click&&Snd.click();if(FLY.on)flyEnd();else{FLY.open=!FLY.open;flyDraw()}};document.body.appendChild(b);
  const h=document.createElement('div');h.id='flyHud';document.body.appendChild(h);const l=document.createElement('div');l.id='flyLock';document.body.appendChild(l);
  const pn=document.createElement('div');pn.id='flyPan';document.body.appendChild(pn);
  const tc=document.createElement('div');tc.id='flyTouch';tc.innerHTML='<div id="flyJoy"><i></i></div><button id="flyFire">PAL</button><button id="flyW">🎯</button><button id="flyBo">⚡</button><button id="flyBr">🐢</button>';document.body.appendChild(tc);flyTouchInit()}
 b.style.display=can?'flex':'none';const bh=FLY.on?'🛬 PŘISTÁT<small>zpět do auta (V)</small>':'✈ LETADLA<small>let nad Ústím (V)</small>';if(b.innerHTML!==bh)b.innerHTML=bh;
 const pn=$('flyPan');pn.classList.toggle('on',!!(FLY.open&&can&&!FLY.on));if(pn.dataset.ok)return;pn.dataset.ok=1;pn.innerHTML='<h3>VYBER LETADLO</h3>'+Object.entries(PLANES).map(([k,P])=>`<button data-fly="${k}"><span>${P.ic}</span><b>${P.name}</b><small>${k==='jet'?'kanón + naváděné rakety • přídavné spalování':k==='sport'?'obratné • kulomet':'velké a pomalé • bez zbraní'}</small></button>`).join('')+'<p>Letadlo je nezničitelné — o střechy a zem se jen odrazí.</p>';
 pn.querySelectorAll('[data-fly]').forEach(e=>e.onclick=ev=>{ev.stopPropagation();flyStart(e.dataset.fly)})}
function flyTouchInit(){const J=FLY.joy,jz=$('flyJoy'),kn=jz.firstChild;
 jz.addEventListener('pointerdown',e=>{e.preventDefault();e.stopPropagation();J.id=e.pointerId;J.ox=e.clientX;J.oy=e.clientY;J.x=J.y=0;jz.setPointerCapture(e.pointerId)});
 jz.addEventListener('pointermove',e=>{if(e.pointerId!==J.id)return;const dx=e.clientX-J.ox,dy=e.clientY-J.oy,R=55,d=Math.hypot(dx,dy),k=d>R?R/d:1;J.x=dx*k/R;J.y=dy*k/R;kn.style.transform=`translate(${dx*k}px,${dy*k}px)`});
 const up=e=>{if(e.pointerId!==J.id)return;J.id=null;J.x=J.y=0;kn.style.transform=''};jz.addEventListener('pointerup',up);jz.addEventListener('pointercancel',up);
 const hold=(id,key)=>{const el=$(id);el.addEventListener('pointerdown',e=>{e.preventDefault();e.stopPropagation();FLY[key]=true});for(const ev of['pointerup','pointercancel','pointerleave'])el.addEventListener(ev,()=>{FLY[key]=false})};
 hold('flyFire','tfire');hold('flyBo','tboost');hold('flyBr','tbrake');$('flyW').addEventListener('pointerdown',e=>{e.preventDefault();e.stopPropagation();flyWpn()})}
addEventListener('keydown',e=>{FLY.k[e.code]=true;if(e.code==='KeyV'&&G.mode==='roam'){if(FLY.on)flyEnd();else{FLY.open=!FLY.open;flyDraw()}}if(FLY.on&&e.code==='Space')e.preventDefault()});
addEventListener('keyup',e=>{FLY.k[e.code]=false});addEventListener('blur',()=>{FLY.k={}});
setInterval(()=>{if(typeof G==='undefined')return;const p=G.world&&G.world.player;if(FLY.on&&(G.mode!=='roam'&&G.mode!=='paused'||!p||!p.air)){flyEnd()}flyDraw()},700);
{const st=document.createElement('style');st.textContent=`
#flyB{position:fixed;right:calc(max(12px,env(safe-area-inset-right)) + 176px);top:max(8px,env(safe-area-inset-top));z-index:31;display:none;flex-direction:column;align-items:center;padding:4px 11px;border-radius:12px;border:2px solid #fff;background:linear-gradient(135deg,#1aa3ff,#0b4fd1);color:#fff;font:400 17px Bangers,sans-serif;letter-spacing:1.5px;box-shadow:0 4px 18px rgba(0,0,0,.5);cursor:pointer}
#flyB small{font:10px Oswald,sans-serif;letter-spacing:.3px;opacity:.85}@media (pointer:coarse){#flyB small{display:none}}
#flyPan{position:fixed;left:50%;top:50%;transform:translate(-50%,-50%);z-index:40;display:none;background:rgba(8,10,20,.95);border:2px solid #1aa3ff;border-radius:14px;padding:14px;width:min(92vw,460px);color:#fff;font-family:Oswald,sans-serif;text-align:center}
#flyPan.on{display:block}#flyPan h3{font:400 30px Bangers,sans-serif;letter-spacing:2px;margin:0 0 10px;color:#7fd0ff}
#flyPan button{display:grid;grid-template-columns:54px 1fr;grid-template-rows:auto auto;align-items:center;text-align:left;width:100%;margin:6px 0;padding:8px 12px;border-radius:10px;border:1px solid rgba(255,255,255,.25);background:linear-gradient(90deg,rgba(26,163,255,.25),rgba(255,255,255,.04));color:#fff;cursor:pointer}
#flyPan button span{grid-row:1/3;font-size:34px}#flyPan button b{font:400 22px Bangers,sans-serif;letter-spacing:1.2px}#flyPan button small{font-size:12px;opacity:.8}#flyPan p{font-size:12px;opacity:.7;margin:8px 0 0}
#flyHud{position:fixed;left:50%;transform:translateX(-50%);bottom:calc(max(10px,env(safe-area-inset-bottom)) + 8px);z-index:14;display:none;gap:12px;align-items:center;background:rgba(5,8,16,.7);border:1px solid rgba(127,208,255,.5);border-radius:10px;padding:6px 14px;color:#fff;font:15px Oswald,sans-serif;white-space:nowrap}
#flyHud b{font:400 18px Bangers,sans-serif;letter-spacing:1px;color:#7fd0ff}#flyHud .w{color:#ffcc1a}
body.flying #flyHud{display:flex}
#flyLock{position:fixed;width:46px;height:46px;margin:-23px 0 0 -23px;border:2px solid rgba(255,210,60,.8);border-radius:50%;z-index:13;display:none;pointer-events:none;transition:border-color .1s}
#flyLock.ok{border-color:#ff3030;box-shadow:0 0 12px #ff3030}#flyLock.ok:after{content:'LOCK';position:absolute;top:100%;left:50%;transform:translateX(-50%);color:#ff4040;font:12px Oswald,sans-serif}
#flyTouch{display:none}body.flying #flyTouch.on{display:block}
#flyJoy{position:fixed;left:max(22px,env(safe-area-inset-left));bottom:calc(max(22px,env(safe-area-inset-bottom)) + 20px);width:150px;height:150px;border-radius:50%;background:rgba(255,255,255,.1);border:2px solid rgba(255,255,255,.35);z-index:15;touch-action:none}
#flyJoy i{position:absolute;left:50%;top:50%;width:60px;height:60px;margin:-30px 0 0 -30px;border-radius:50%;background:rgba(127,208,255,.55);border:2px solid #fff;pointer-events:none}
#flyFire,#flyW,#flyBo,#flyBr{position:fixed;z-index:15;border-radius:50%;border:2px solid rgba(255,255,255,.6);color:#fff;font:400 20px Bangers,sans-serif;touch-action:none}
#flyFire{right:max(22px,env(safe-area-inset-right));bottom:calc(max(22px,env(safe-area-inset-bottom)) + 30px);width:92px;height:92px;background:rgba(220,40,40,.6);font-size:26px}
#flyW{right:calc(max(22px,env(safe-area-inset-right)) + 110px);bottom:calc(max(22px,env(safe-area-inset-bottom)) + 96px);width:54px;height:54px;background:rgba(30,30,40,.6)}
#flyBo{right:calc(max(22px,env(safe-area-inset-right)) + 106px);bottom:calc(max(22px,env(safe-area-inset-bottom)) + 22px);width:64px;height:64px;background:rgba(26,163,255,.55)}
#flyBr{right:calc(max(22px,env(safe-area-inset-right)) + 182px);bottom:calc(max(22px,env(safe-area-inset-bottom)) + 26px);width:52px;height:52px;background:rgba(30,30,40,.6)}
body.flying #kL,body.flying #kR,body.flying #kU,body.flying #kD,body.flying #kA,body.flying #kAt,body.flying #kF,body.flying #keyB,body.flying #apB,body.flying #apad,body.flying #wheel,body.flying #wpB,body.flying #rbtn,body.flying #tbtn,body.flying #djsub,body.flying #whg,body.flying #twHint,body.flying #spd,body.flying #wpnBar,body.flying #vsBtn{display:none!important}
`;document.head.appendChild(st)}
