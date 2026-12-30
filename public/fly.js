/* ✈ LETADLA — free flight over Ústí & Děčín: sport plane, fighter jet, airliner.
   The player's car object becomes the aircraft (p.air = type). Indestructible: buildings/ground just bounce it. */
const PLANES={
 sport:{name:'SPORTOVNÍ LETADLO',ic:'🛩️',min:180,cruise:360,max:640,turn:1.9,roll:3.4,pitch:1.7,len:60,wpn:['mg','rpg','gren','bomb']},
 jet:{name:'STÍHAČKA',ic:'🚀',min:320,cruise:680,max:1450,turn:1.45,roll:4,pitch:1.35,len:120,ab:1,wpn:['cannon','rocket','rpg','gren','bomb']},
 su7:{name:'ŠERŠEŇ',ic:'🐝',min:300,cruise:640,max:1350,turn:1.25,roll:3.6,pitch:1.2,len:104,ab:1,wpn:['cannon','rpg','rocket','bomb']},
 koncept:{name:'KONCEPT Z',ic:'🔺',min:330,cruise:740,max:1600,turn:1.6,roll:4.4,pitch:1.5,len:110,ab:1,wpn:['laser','rocket','rpg','gren','bomb']},
 liner:{name:'DOPRAVNÍ LETADLO',ic:'✈️',min:300,cruise:520,max:850,turn:.75,roll:1.5,pitch:.75,len:320,wpn:['gren','rpg','bomb']}
};
const FWPN={mg:{n:'KULOMET',cd:.065},cannon:{n:'KANÓN',cd:.085},rocket:{n:'NAVÁDĚNÉ RAKETY',cd:.75},rpg:{n:'RAKETOMET',cd:.5},gren:{n:'GRANÁTY',cd:.35},laser:{n:'FIALOVÝ LASER',cd:.05},bomb:{n:'KOBEROVÉ BOMBY',cd:2.2}};
function fwu(k,sk){return typeof wu==='function'&&typeof WUP!=='undefined'&&WUP[k]?wu(k,sk):({fgun:{rate:1,dmg:1},frk:{rad:120,cnt:1},fbomb:{cnt:6,rad:130}}[k]||{})[sk]}
const FWIC={
 mg:'<svg viewBox="0 0 48 48"><g stroke="#2a1a00" stroke-width="1.5">'+[8,19,30].map(x=>`<path d="M${x} 40V20q0-10 5-14q5 4 5 14v20z" fill="#ffcc1a"/><rect x="${x}" y="34" width="10" height="6" fill="#c8901a"/>`).join('')+'</g></svg>',
 cannon:'<svg viewBox="0 0 48 48"><g stroke="#2a1a00" stroke-width="1.6"><path d="M15 43V20q0-14 9-17q9 3 9 17v23z" fill="#e0b04a"/><rect x="15" y="34" width="18" height="9" fill="#a8742a"/><path d="M15 22h18" stroke="#7a4a10" stroke-width="2.5"/></g></svg>',
 rocket:'<svg viewBox="0 0 48 48"><circle cx="34" cy="14" r="10" fill="none" stroke="#ff4d4d" stroke-width="2"/><path d="M34 1v6M34 21v6M21 14h6M41 14h6" stroke="#ff4d4d" stroke-width="2"/><g transform="rotate(-45 22 26)" stroke="#222" stroke-width="1.3"><rect x="6" y="22" width="26" height="8" rx="2" fill="#e8ecf2"/><path d="M32 22l8 4-8 4z" fill="#d0202a"/><path d="M8 22l-4-6h7l3 6zM8 30l-4 6h7l3-6z" fill="#8a929e"/></g></svg>',
 rpg:'<svg viewBox="0 0 48 48"><g transform="rotate(-35 24 24)"><path d="M2 24l10-6v12z" fill="#ff8a1a"/><path d="M0 24l12-3v6z" fill="#ffe14d"/><g stroke="#222" stroke-width="1.3"><rect x="12" y="20" width="22" height="8" rx="2" fill="#6b7a3a"/><path d="M34 18q10 6 0 12z" fill="#4a5228"/><path d="M14 20l-3-5h6l2 5zM14 28l-3 5h6l2-5z" fill="#3a4020"/></g></g></svg>',
 gren:'<svg viewBox="0 0 48 48"><g stroke="#111" stroke-width="1.6"><ellipse cx="24" cy="29" rx="12" ry="14" fill="#4f6b2a"/><path d="M14 23h20M13 30h22M14 37h20M20 16v26M28 16v26" stroke="#2e4214" stroke-width="1.4"/><rect x="19" y="10" width="10" height="7" rx="1" fill="#8a8f96"/><circle cx="35" cy="10" r="5" fill="none" stroke="#c8ccd2" stroke-width="2"/><path d="M29 12l3-1" stroke="#c8ccd2" stroke-width="2"/></g></svg>',
 laser:'<svg viewBox="0 0 48 48"><path d="M10 38L44 6" stroke="#b060ff" stroke-width="9" stroke-linecap="round" opacity=".35"/><path d="M10 38L44 6" stroke="#f0d0ff" stroke-width="3" stroke-linecap="round"/><path d="M4 30l10 10-6 4-8-8z" fill="#2a2d38" stroke="#c060ff" stroke-width="1.5"/><circle cx="44" cy="6" r="3.5" fill="#fff"/></svg>',
 bomb:'<svg viewBox="0 0 48 48"><path d="M10 4v8M16 2v8" stroke="#ffcc1a" stroke-width="2" opacity=".7"/><g stroke="#111" stroke-width="1.5"><path d="M24 46c-8 0-10-10-10-17s3-13 10-13 10 6 10 13-2 17-10 17z" fill="#3a3f48"/><path d="M17 16l-5-10h24l-5 10z" fill="#5a606c"/><path d="M15 32h18" stroke="#ffcc1a" stroke-width="3"/></g></svg>'};
function flyWIcon(){const p=G.world&&G.world.player;if(!p||!p.air)return;const L=PLANES[p.air].wpn,k=L.length?L[FLY.wi%L.length]:'';if(FLY.wIk===k)return;FLY.wIk=k;const b=$('flyW');if(b)b.innerHTML=k?FWIC[k]||'🎯':'🚫'}
const FLY={fls:[],flc:4,on:false,mir:(()=>{try{return localStorage.flyMir!=='0'}catch(e){return true}})(),wi:0,cd:0,side:1,shots:[],trail:[],k:{},joy:{id:null,x:0,y:0,ox:0,oy:0},tfire:false,tboost:false,tbrake:false,lock:null,lockT:0,gT:0,gH:0,open:false,glb:{}};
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
 else if(type==='jet'||type==='su7'){const gr=flyMat(0x75808a,{metalness:.55,roughness:.38}),dk=flyMat(0x3a4047,{metalness:.6,roughness:.4});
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
 else if(type==='koncept'){const bk=flyMat(0x454a58,{metalness:.7,roughness:.3,emissive:0x0e0e18}),dk=flyMat(0x15161c,{metalness:.6,roughness:.4,emissive:0x050509}),PU=new T3.Color(.58,.12,1),pu=new T3.MeshBasicMaterial({color:PU.clone().multiplyScalar(1.25)}),pg=flyMat(0x1a0c2a,{metalness:.95,roughness:.05,emissive:0x2a0c44});
  const w=flyWing([[7.8,0],[-4.4,7.9],[-3.2,6.4],[-3.6,0],[-3.2,-6.4],[-4.4,-7.9]],.3,bk);inner.add(w);
  const sp=new T3.Mesh(new T3.SphereGeometry(1,28,14),bk);sp.scale.set(7,.62,2);sp.position.set(.4,.2,0);inner.add(sp);
  const can=new T3.Mesh(new T3.SphereGeometry(.6,20,12,0,Math.PI*2,0,Math.PI/2),pg);can.scale.set(2.4,.8,.95);can.position.set(3.4,.62,0);inner.add(can);
  const bar=(x1,z1,x2,z2,y,wd)=>{const L=Math.hypot(x2-x1,z2-z1),m=new T3.Mesh(new T3.BoxGeometry(L+wd,.07,wd),pu);m.position.set((x1+x2)/2,y,(z1+z2)/2);m.rotation.y=-Math.atan2(z2-z1,x2-x1);inner.add(m)};
  bar(1.6,-1.3,1.6,1.3,.86,.26);bar(1.6,1.3,-.9,-1.3,.86,.26);bar(-.9,-1.3,-.9,1.3,.86,.26);
  for(const s of[-1,1]){bar(7.6,0,-4.3,s*7.8,.33,.12);bar(-4.3,s*7.8,-3.25,s*6.4,.33,.09);
   const nc=new T3.Mesh(new T3.CylinderGeometry(.72,.82,4.6,20),dk);nc.rotation.z=Math.PI/2;nc.position.set(-1.6,.72,s*1.65);inner.add(nc);
   const ri=new T3.Mesh(new T3.TorusGeometry(.66,.11,8,22),pu);ri.rotation.y=Math.PI/2;ri.position.set(-3.92,.72,s*1.65);inner.add(ri);
   const ex=new T3.Mesh(new T3.CircleGeometry(.58,20),new T3.MeshBasicMaterial({color:PU.clone().multiplyScalar(1.05)}));ex.rotation.y=-Math.PI/2;ex.position.set(-3.95,.72,s*1.65);inner.add(ex);
   const intake=new T3.Mesh(new T3.CircleGeometry(.6,18),new T3.MeshBasicMaterial({color:0x050508}));intake.rotation.y=Math.PI/2;intake.position.set(.71,.72,s*1.65);inner.add(intake);
   const fin=flyWing([[-1.4,0],[-3.9,0],[-4.6,2.7],[-3.5,2.7]],.12,bk);fin.rotation.x=Math.PI/2;const fg=new T3.Group();fg.add(fin);fg.position.set(0,1,s*2.5);fg.rotation.x=-s*.38;inner.add(fg);
   }
  const lz=new T3.Mesh(new T3.CylinderGeometry(.12,.2,1.4,10),dk);lz.rotation.z=Math.PI/2;lz.position.set(3.6,-.42,0);inner.add(lz);
  const lt=new T3.Mesh(new T3.SphereGeometry(.17,10,8),pu);lt.position.set(4.35,-.42,0);inner.add(lt);
  const ab=new T3.Group(),am=new T3.MeshBasicMaterial({color:PU.clone().multiplyScalar(2.2),transparent:true,opacity:.75,blending:T3.AdditiveBlending,depthWrite:false});
  for(const s of[-1,1]){const c=new T3.Mesh(new T3.ConeGeometry(.6,4.2,16,1,true),am);c.rotation.z=Math.PI/2;c.position.set(-2.1,.72,s*1.65);ab.add(c)}ab.position.x=-4;inner.add(ab);U.ab=ab;
  flyNav(inner,7.9,-4.4,.25);U.len=13.8}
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
 const GB=FLY.glb[type];if(GB&&GB!=='load'&&GB!=='fail'){const keep=[U.ab].filter(Boolean);for(const c of[...inner.children])if(!keep.includes(c))inner.remove(c);U.mis=null;U.prop=null;
  const m=GB.clone(true),cf=FLY_GLB[type];m.rotation.y=cf.r;m.scale.setScalar(U.len/cf.l);m.position.y=cf.y||0;if(cf.noz)flyFlames(inner,m,U,cf.noz);U.prop=m.getObjectByName('prop')||null;U.fans=['fan_L','fan_R'].map(n=>m.getObjectByName(n)).filter(Boolean);inner.add(m);U.glb=1}
 inner.traverse(o=>{if(o.isMesh){o.frustumCulled=false}});
 const sc=document.createElement('canvas');sc.width=256;sc.height=256;{const g=sc.getContext('2d');g.filter='blur(4px)';g.fillStyle='#000';g.beginPath();g.ellipse(128,128,118,15,0,0,7);g.fill();g.fillRect(104,18,46,220);g.fillRect(14,119,36,18);g.fillRect(14,86,30,84);g.beginPath();g.moveTo(40,128);g.lineTo(60,128);g.fill()}
 const sh=new T3.Mesh(new T3.PlaneGeometry(1,1),new T3.MeshBasicMaterial({map:new T3.CanvasTexture(sc),color:0,transparent:true,opacity:.4,depthWrite:false}));sh.rotation.order='YXZ';sh.rotation.x=-Math.PI/2;sh.renderOrder=2;U.sh=sh;
 const k=8;inner.scale.setScalar(k);/* bez vlastního světla: každé nové světlo ve scéně = překlad všech shaderů a dlouhý zásek */flyClean(inner);
 {const gf=SAVE.pgraf&&SAVE.pgraf[type];if(gf&&R3.grafApply)R3.grafApply(inner,gf,'plane')}
 const bc=new T3.Mesh(new T3.SphereGeometry(type==='liner'?.2:.09,8,6),new T3.MeshBasicMaterial({color:new T3.Color(1,.15,.1).multiplyScalar(3)}));bc.position.set(0,type==='liner'?2.1:type==='jet'?1:type==='koncept'?1:.8,0);inner.add(bc);U.bc=bc;g.userData=U;return g}

/* na letadla a kokpity nepadá zimní sníh z budov */
function flyClean(o){o.traverse(q=>{if(q.isMesh)for(const m of[].concat(q.material))if(m&&(!m.defines||!m.defines.NOSNOW)){m.defines=Object.assign({},m.defines,{NOSNOW:1});m.needsUpdate=true}})}
function flyFlames(inner,m,U,nz){const T3=THREE;m.updateMatrixWorld(true);const bb=new T3.Box3().setFromObject(m),L=U.len;U.fl=[];
 const mk=(r,l,c,o)=>{const k=new T3.Mesh(new T3.ConeGeometry(r,l,14,1,true),new T3.MeshBasicMaterial({color:c,transparent:true,opacity:o,blending:T3.AdditiveBlending,depthWrite:false,side:T3.DoubleSide}));k.rotation.z=Math.PI/2;k.position.x=-l/2;return k};
 for(const s of[-1,1]){const f=new T3.Group();f.add(mk(L*nz.r,L*.3,new T3.Color(1,.38,.06).multiplyScalar(1.15),.8));f.add(mk(L*nz.r*.55,L*.17,new T3.Color(1,.8,.45).multiplyScalar(1.3),.9));const gl=new T3.Mesh(new T3.CircleGeometry(L*nz.r*1.05,16),new T3.MeshBasicMaterial({color:new T3.Color(1,.55,.2).multiplyScalar(1.1),transparent:true,opacity:.75,blending:T3.AdditiveBlending,depthWrite:false,side:T3.DoubleSide}));gl.rotation.y=Math.PI/2;f.add(gl);
  f.position.set(bb.min.x+L*nz.x,bb.min.y+(bb.max.y-bb.min.y)*nz.y,s*L*nz.z);inner.add(f);U.fl.push(f)}}
const FLY_GLB={jet:{r:0,l:19.1,noz:{x:.01,y:.21,z:.03,r:.021},v:2},sport:{r:0,l:7.6,v:2},liner:{r:0,l:37.5,v:2},su7:{r:0,l:16.7,noz:{x:.038,y:.44,z:.001,r:.027},v:2},koncept:{r:0,l:13.8,v:3}};
function flyLoadGlb(type){if(!FLY_GLB[type]||FLY.glb[type]||!window.TADD||!TADD.GLTFLoader)return;FLY.glb[type]='load';
 new TADD.GLTFLoader().load('models/planes/'+(type==='su7'?'sersen':type)+'.glb?v='+(FLY_GLB[type].v||1),g=>{const sc=g.scene;sc.traverse(o=>{if(o.isMesh&&o.material){const m=o.material;if(m.map){m.emissive=new THREE.Color(1,1,1);m.emissiveMap=m.map;m.emissiveIntensity=.09}/* kov s odleskem oblohy, ostrá textura i ze šikma; šedé stroje tmavší, ať nesplývají se sněhem */
   const S=m.map&&{jet:[.4,.46,.56,.6,.36],su7:[1,1,1,.45,.4],liner:[.64,.68,.74,.35,.3],sport:[.86,.86,.86,.2,.3],koncept:[.9,.9,.9,.45,.32]}[type];if(m.map)m.map.anisotropy=8;if(S){m.color.setRGB(S[0],S[1],S[2]);m.metalness=S[3];m.roughness=S[4];m.envMapIntensity=1.35}else{m.metalness=Math.min(m.metalness??.3,.6);m.roughness=Math.max(.2,Math.min(m.roughness??.6,.7));if(m.color)m.color.multiplyScalar(.82)}}});flyClean(sc);FLY.glb[type]=sc;if(R3.precomp)R3.precomp(sc);
  const p=G.world&&G.world.player;if(FLY.on&&p&&p.air===type&&FLY.mesh){R3.scene.remove(FLY.mesh);R3.scene.remove(FLY.mesh.userData.sh);FLY.mesh=flyModel(type);R3.scene.add(FLY.mesh);R3.scene.add(FLY.mesh.userData.sh)}},undefined,()=>{FLY.glb[type]='fail'})}
/* ---------- first-person 3-D cockpits (blender/cockpits): eye at origin, X fwd, Y up, Z right; built in metres, shown x4 so near=1 never clips */
const FLY_CK_S=4;FLY.CKW={sport:[.42,.7,-.27],jet:[.44,.7,-.27],su7:[.44,.7,-.27],liner:[.6,.85,-.32],koncept:[.48,.72,-.27]};
function flyCkLoad(type){FLY.ck=FLY.ck||{};if(FLY.ck[type]||!window.TADD||!TADD.GLTFLoader)return FLY.ck[type];FLY.ck[type]='load';
 new TADD.GLTFLoader().load('models/planes/ck_'+(type==='su7'?'sersen':type)+'.glb?v=3',g=>{const sc=g.scene,U={};sc.scale.setScalar(FLY_CK_S);
  sc.traverse(o=>{if(/^(yoke|col|thr)2?$/.test(o.name)){U[o.name]=o;o.userData.p0=o.position.clone()}if(o.isMesh){o.frustumCulled=false;o.castShadow=o.receiveShadow=false;const m=o.material;if(m&&m.name==='Panel'){m.emissiveIntensity=.55}}});
  {const w=FLY.CKW[type]||[.44,.7,-.27],G=new THREE.PlaneGeometry(1,1),bk=new THREE.Mesh(G,new THREE.MeshBasicMaterial({color:type==='koncept'?0x120818:0x0d0f13,side:THREE.DoubleSide}));bk.rotation.y=-Math.PI/2;const top=w[2]-.06,bot=-3;bk.scale.set(6,top-bot,1);bk.position.set(w[1]+.12,(top+bot)/2,0);bk.frustumCulled=false;bk.renderOrder=-1;sc.add(bk)}flyClean(sc);sc.traverse(o=>{const m=o.isMesh&&o.material;if(m&&m.isMeshStandardMaterial&&m.name!=='Panel'&&!m.userData.ckL){m.userData.ckL=1;if(!m.emissiveMap&&m.emissive.getHex()===0){m.emissive.copy(m.color);m.emissiveMap=m.map;m.emissiveIntensity=.16}}});sc.userData=U;sc.visible=false;R3.scene.add(sc);FLY.ck[type]=sc},undefined,()=>{FLY.ck[type]='fail'})}
function flyCkPose(C,p,on){const ck=FLY.ck&&FLY.ck[p.air];for(const k in FLY.ck||{}){const o=FLY.ck[k];if(o&&o.isObject3D)o.visible=on&&k===p.air}
 const el=$('flyCk');if(el)el.classList.toggle('ck3',!!(on&&ck&&ck.isObject3D));if(!on)return;if(!ck){flyCkLoad(p.air);return}if(!ck.isObject3D)return;
 const q=FLY.ckq||(FLY.ckq=new THREE.Quaternion().setFromEuler(new THREE.Euler(0,Math.PI/2,.0599,'YZX')));ck.position.copy(C.position);ck.quaternion.copy(C.quaternion).multiply(q);{/* narrow (portrait) screens: step the eye back so the whole panel fits the width, keep its top in the lower third */const hw=FLY.CKW[p.air]||[.44,.7,-.27],th=Math.tan(C.fov*Math.PI/360),fw=Math.max(0,hw[0]/(th*C.aspect*.97)-hw[1]);if(fw>0){const dy=Math.max(0,hw[2]+.33*th*(hw[1]+fw)),v=FLY.ckv||(FLY.ckv=new THREE.Vector3());v.set(fw,-dy,0).multiplyScalar(FLY_CK_S).applyQuaternion(ck.quaternion);ck.position.add(v)}}
 const U=ck.userData,r=FLY.yr||0,pt=FLY.yp||0;
 for(const n of['yoke','yoke2']){const y=U[n];if(!y)continue;if(U.col){y.rotation.x=r*1.1;y.position.x=y.userData.p0.x-pt*.07}else{y.rotation.x=r*.32;y.rotation.z=pt*.28}}
 for(const n of['col','col2']){const c=U[n];if(c)c.position.x=c.userData.p0.x-pt*.07}
 if(U.thr)U.thr.rotation.z=-((p.boost?1:0)*.35+.12)}
/* ---------- helpers ---------- */
function flyDim(type){FLY.dim=FLY.dim||{};if(FLY.dim[type])return FLY.dim[type];const m=flyModel(type);m.updateMatrixWorld(true);const b=new THREE.Box3().setFromObject(m),P=PLANES[type];return FLY.dim[type]={foot:Math.max(0,-b.min.y),l:b.max.x-b.min.x||P.len,w:b.max.z-b.min.z||P.len}}
/* heights here are above the local terrain: the terrain shader and R3.camFor lift everything, planes and shots too. Adding TERR.h again put an invisible floor in the air */
function flyGround(x,y){return flyGround0(x,y)}
function flyGround0(x,y){const R=R3;if(!R||!R.chunks)return 0;const S=R.CH*T,cx=Math.floor(x/S),cy=Math.floor(y/S),c=R.chunks.get(R.chunkKey(cx,cy)),G=c&&c.hg;if(!G)return 0;
 const k=96/S,u=Math.min(95,(x-cx*S)*k|0),v=Math.min(95,(y-cy*S)*k|0);return G[v*96+u]}
function flyFwd(p){const cp=Math.cos(p.pitch||0);return{x:Math.cos(p.a)*cp,y:Math.sin(p.a)*cp,z:Math.sin(p.pitch||0)}}
function flyRoad(x,y){let best=null,bd=1e18;if(typeof RG==='undefined'||!RG.edges)return null;for(const E of RG.edges){if(E.w<1.2)continue;for(let i=1;i<E.pts.length;i++){const A=E.pts[i-1],B=E.pts[i],dx=B.x-A.x,dy=B.y-A.y,l2=dx*dx+dy*dy||1;let t=((x-A.x)*dx+(y-A.y)*dy)/l2;t=t<0?0:t>1?1:t;const qx=A.x+dx*t,qy=A.y+dy*t,d=(qx-x)**2+(qy-y)**2;if(d<bd){bd=d;best={x:qx,y:qy,a:Math.atan2(dy,dx)}}}}return best}
function flyCanHit(c){return !(c.st&&c.st.police&&!c.st.gang)&&c.kind!=='police'&&c.kind!=='net'&&!c.wreck&&!c.air}

/* ---------- enter / leave ---------- */
function flySwitch(){const w=G.world,p=w&&w.player;if(!FLY.on||!p)return;const o=flyOwned(),i=o.indexOf(p.air),t=o[(i+1)%o.length];if(!t||t===p.air)return;const z=p.z,pi=p.pitch,sp=p.spd;flyStart(t);p.z=z;p.pitch=pi;p.spd=Math.min(sp,PLANES[t].max);SAVE.plane=t;try{save()}catch(e){}Snd.click&&Snd.click()}
function flyStart(type){const w=G.world,p=w&&w.player;if(!p||!(G.mode==='roam'||(G.mode==='race'&&G.flyMis))||G.zombie||G.vs)return;const P=PLANES[type];FLY.ap=true;try{localStorage.flyAp='1'}catch(e){}
 Object.assign(p,{air:type,z:Math.max(260,(p.z||0)+260),pitch:.08,roll:0,spd:P.cruise,vz:0});p.v=P.cruise*.3;FLY.on=true;FLY.gnd=false;FLY.hold=undefined;FLY.lkU=false;FLY.wi=0;FLY.shots.length=0;FLY.lock=null;FLY.mesh&&R3.scene.remove(FLY.mesh)&&R3.scene.remove(FLY.mesh.userData.sh);
 flyLoadGlb(type);FLY.mesh=flyModel(type);R3.scene.add(FLY.mesh);R3.scene.add(FLY.mesh.userData.sh);R3.cp=null;FLY.cam=null;document.body.classList.add('flying');FLY.open=false;flyDraw();$('flyTouch').classList.toggle('on',!!isTouch);
 const a=$('area');a.textContent=P.ic+' '+P.name;a.classList.add('on');areaT=2.5;FLY.tip=8;if(!SAVE.helpFly&&typeof helpOpen==='function'){SAVE.helpFly=1;save();setTimeout(()=>helpOpen('letadla'),500)}}
function flyEnd(){if(typeof DF!=='undefined'&&DF.on)dfEnd(1);if(typeof AM!=='undefined'&&AM.on)airEnd(1);const w=G.world,p=w&&w.player;FLY.on=false;if(FLY.ck)for(const k in FLY.ck){const o=FLY.ck[k];if(o&&o.isObject3D)o.visible=false}FLY.las=null;if(FLY.lz)FLY.lz.visible=FLY.lzH.visible=false;document.body.classList.remove('flying');if(FLY.mesh){R3.scene.remove(FLY.mesh);R3.scene.remove(FLY.mesh.userData.sh);FLY.mesh=null}
 if(FLY.tr)FLY.tr.count=0;for(const k of['rb','rn','rf','ob','of','ol'])if(FLY[k])FLY[k].count=0;if(FLY.sm)FLY.sm.count=0;FLY.shots.length=0;FLY.trail.length=0;if(R3.cam.far!==5200){R3.cam.far=5200;R3.cam.updateProjectionMatrix()}R3.fogMul=1;
 if(p&&p.air){const r=flyRoad(p.x,p.y);if(r){p.x=r.x;p.y=r.y;p.a=r.a}p.air=null;p.z=0;p.pitch=p.roll=0;p.v=0;p.vx=p.vy=0;R3.cp=null}flyDraw()}

/* ---------- physics + weapons (called from updateWorld for the player) ---------- */
function flyPhys(w,p,ctl,dt){const P=PLANES[p.air],K=FLY.k,J=FLY.joy;
 let roll=(K.ArrowRight||K.KeyD?1:0)-(K.ArrowLeft||K.KeyA?1:0),pit=(K.ArrowUp?1:0)-(K.ArrowDown?1:0),thr=(K.KeyW?1:0)-(K.KeyS?1:0);const gp=typeof GP!=='undefined'&&GP.on;
 // gamepad/arrows: stick forward/up = nose up, back/down = nose down; touch: finger down = nose down, up = nose up
 if(J.id!==null){roll=J.x;pit=-J.y}if(gp){if(Math.abs(GP.steer)>.05)roll=GP.steer;if(Math.abs(GP.ly||0)>.05)pit=-GP.ly}FLY.inR=roll;FLY.inP=pit;
 const boost=K.Space||K.ShiftLeft||K.ShiftRight||FLY.tboost||(gp&&GP.ba),brake=FLY.tbrake||(gp&&GP.bb);if(boost)thr=1;if(brake)thr=-1;
 p.roll+=((roll*1.15)-p.roll)*Math.min(1,dt*P.roll*.8);
 const free=!pit&&Math.abs(roll)<.05;FLY.apAct=FLY.ap&&free;
 if(pit){p.pitch+=pit*P.pitch*dt;FLY.hold=Math.max(0,p.z-(FLY.gH||0))}else if(FLY.ap){/* autopilot keeps the height the player chose and climbs only over a house ahead */const alt=p.z-(FLY.gH||0),want=Math.min(160,FLY.hold===undefined?160:FLY.hold);
  FLY.lkT=(FLY.lkT||0)-dt;if(FLY.lkT<=0){FLY.lkT=.25;FLY.lkU=!FLY.gnd&&alt<400&&Math.max(flyGround(p.x+p.vx*.45,p.y+p.vy*.45),flyGround(p.x+p.vx*.9,p.y+p.vy*.9))+30>p.z}
  const tp=FLY.gnd?0:FLY.lkU?.5:alt<want-4?clamp((want-alt)/300,0,.35):alt>900?-.12:0;p.pitch+=(tp-p.pitch)*Math.min(1,dt*1.8)}else p.pitch*=1-dt*.6;
 if(FLY.apAct)p.roll*=1-Math.min(1,dt*2.5);p.pitch=clamp(p.pitch,-1.25,1.25);
 p.a+=P.turn*Math.sin(p.roll)*dt*(.55+.45*Math.cos(p.pitch));
 const tgt=thr>0?(boost&&P.ab?P.max:P.cruise+(P.max-P.cruise)*.55):thr<0?(FLY.gnd?40:P.min):P.cruise;p.spd+=(tgt-p.spd)*Math.min(1,dt*.7);p.spd-=Math.sin(p.pitch)*180*dt;p.spd=clamp(p.spd,FLY.gnd&&thr<0?50:Math.min(P.min*.85,Math.max(50,p.spd)+260*dt),P.max*1.05);
 const h=p.spd*Math.cos(p.pitch);p.vx=Math.cos(p.a)*h;p.vy=Math.sin(p.a)*h;p.vz=p.spd*Math.sin(p.pitch);
 if(typeof WLD!=='undefined'&&WLD.bb){const B=WLD.bb;p.x=clamp(p.x+p.vx*dt,B[0]-3000,B[2]+3000);p.y=clamp(p.y+p.vy*dt,B[1]-3000,B[3]+3000)}else{p.x=clamp(p.x+p.vx*dt,200,MAPPX-200);p.y=clamp(p.y+p.vy*dt,200,MAPPY-200);if(p.x<=200||p.x>=MAPPX-200||p.y<=200||p.y>=MAPPY-200){p.a+=Math.PI*dt*1.5}}
 p.z+=p.vz*dt;p.z=Math.min(p.z,3400);p.v=Math.min(260,p.spd*.32);p.boost=!!(boost&&P.ab);p.hp=p.maxhp;p.steer=roll;
 // indestructible: ground & roofs push the plane up (sampled ahead of the nose)
 FLY.gT-=dt;if(FLY.gT<=0||p.z<FLY.gH+60){FLY.gT=.12;const la=Math.min(.06,16/Math.max(1,p.spd));FLY.gH=Math.max(flyGround(p.x,p.y),flyGround(p.x+p.vx*la,p.y+p.vy*la))}
 const fl=FLY.gH+flyDim(p.air).foot+1.5,dz=fl-p.z,was=FLY.gnd;if(dz>0){const wall=FLY.gH>12&&dz>22,fresh=!FLY.bumpT||w.t<FLY.bumpT||w.t-FLY.bumpT>1.1,snd=(n,v)=>{if(!fresh)return;FLY.bumpT=w.t;Snd.pb&&Snd.pb(n,v,.94+Math.random()*.12)};
  if(wall){p.z+=Math.min(dz,Math.max(900*dt,dz*.3));if(p.pitch<.32)p.pitch=.32;FLY.gnd=false;shake(6);if(fresh)sparks(w,p.x,p.y,10,'#ffd27a');snd('pwall',.75)}
  else{/* touch down: roll on the wheels, no bounce */p.z=fl;p.pitch=Math.max(p.pitch,0);if(!was){if(p.vz<-420){shake(5);sparks(w,p.x,p.y,8,'#ffd27a');snd('pslam',.7)}else if(p.vz<-15)snd('pland',.5)}FLY.gnd=true}}
 else if(was){if(dz>-7&&pit<=0&&p.pitch<.02)p.z=fl;else if(dz<-10)FLY.gnd=false}if(FLY.gnd)p.roll=clamp(p.roll,-.22,.22);
 // weapons
 FLY.cd-=dt;const L=P.wpn;if(L.length){const wk=L[FLY.wi%L.length];if(/^(rocket|laser|mg|cannon|rpg)$/.test(wk)||gp&&L.some(k=>/^(rocket|laser|mg|cannon|rpg)$/.test(k)))flyLockScan(w,p,dt);else FLY.lock=null;
  const fire=K.ControlLeft||K.ControlRight||K.KeyF||K.KeyK||FLY.tfire||(typeof ZG!=='undefined'&&ZG.mfire);if(fire&&FLY.cd<=0){flyShoot(w,p,wk);if(SAVE.hero==='marek')FLY.cd*=.5}
  // gamepad: R1 gun/laser, R2 rockets, L2 bombs (own cooldowns, can combine)
  if(gp){if(GP.l2&&!FLY.gl2)flyFlare();FLY.gl2=GP.l2;const pk=a=>a.find(k=>L.includes(k)),G2=FLY.gcd=FLY.gcd||{};for(const[on,k]of[[GP.r1,pk(['laser','cannon','mg'])],[GP.r2,pk(['rocket','rpg'])],[GP.l1,pk(['bomb'])]]){if(!k)continue;G2[k]=(G2[k]||0)-dt;if(on&&G2[k]<=0){const c=FLY.cd;flyShoot(w,p,k);if(SAVE.hero==='marek')FLY.cd*=.5;G2[k]=FLY.cd;FLY.cd=c}}}}
 flyShots(w,dt);if(typeof DF!=='undefined'&&DF.on)dfTick(w,dt);if(typeof airTick==='function')airTick(w,dt)}
function flyLockScan(w,p,dt){const f=flyFwd(p);let best=null,bs=.93;const cand=[];for(const c of w.cars)if(c!==p&&flyCanHit(c))cand.push(c);for(const q of w.peds)if(!(q.down>0))cand.push(q);if(typeof DF!=='undefined'&&DF.on)for(const b of DF.bots)if(!b.dead&&!b.fall)cand.push(b);
 for(const c of cand){const dx=c.x-p.x,dy=c.y-p.y,dz=(c.zz||4)-p.z,d=Math.hypot(dx,dy,dz);if(d>3200||d<80)continue;const s=(dx*f.x+dy*f.y+dz*f.z)/d;if(s>bs){bs=s;best=c}}
 if(best!==FLY.lock){FLY.lock=best;FLY.lockT=0}else if(best)FLY.lockT+=dt}
function flyAim(f,x0,y0,z0,v){const t=FLY.lock;if(!t||!(typeof aimOn!=='function'||aimOn()))return f;const tz=t.dfb?t.z:(t.zz||4);let dx=t.x-x0,dy=t.y-y0,dz=tz-z0;const d=Math.hypot(dx,dy,dz);if(d<1||d>3200)return f;const tt=d/v;dx+=(t.vx||0)*tt;dy+=(t.vy||0)*tt;const l=Math.hypot(dx,dy,dz);return{x:dx/l,y:dy/l,z:dz/l}}
function flyShoot(w,p,wk){const f=flyFwd(p),P=PLANES[p.air],sa=Math.sin(p.a),ca=Math.cos(p.a);
 if(wk==='gren'){FLY.cd=FWPN.gren.cd;FLY.side=-FLY.side;const off=FLY.side*P.len*.12;FLY.shots.push({k:'g',x:p.x-sa*off,y:p.y+ca*off,z:p.z-P.len*.08-3,vx:p.vx*.92+rr(-20,20),vy:p.vy*.92+rr(-20,20),vz:Math.min(0,p.vz)-60,life:14,sp:rr(0,6)});Snd.pb&&Snd.pb('blowoff',.35,1.3);return}
 if(wk==='laser'){FLY.cd=FWPN.laser.cd;flyLaser(w,p,f,P);return}
 if(wk==='bomb'){FLY.cd=FWPN.bomb.cd;FLY.bq={n:fwu('fbomb','cnt'),t:0};return}
 if(wk==='rpg'){FLY.cd=FWPN.rpg.cd;FLY.side=-FLY.side;const off=FLY.side*P.len*.1,v=Math.max(1800,p.spd+1300),f=flyAim(flyFwd(p),p.x+ca*P.len*.3,p.y+sa*P.len*.3,p.z-3,v);{const rn=fwu('frk','cnt');for(let q=0;q<rn;q++){const o2=off+(q-(rn-1)/2)*6,sp2=(q-(rn-1)/2)*.035;FLY.shots.push({k:'r',x:p.x+ca*P.len*.3-sa*o2,y:p.y+sa*P.len*.3+ca*o2,z:p.z-3,vx:(f.x-sa*sp2)*v,vy:(f.y+ca*sp2)*v,vz:f.z*v,life:4,tg:null,sm:0})}}Snd.pb&&Snd.pb('blowoff',.6,.85)||Snd.shot();return}
 if(wk==='rocket'){FLY.cd=FWPN.rocket.cd;FLY.side=-FLY.side;const off=FLY.side*(p.air==='jet'?14:6);const v=Math.max(1700,p.spd+1100);
  const rn=fwu('frk','cnt');for(let q=0;q<rn;q++){const o2=off+(q-(rn-1)/2)*7,sp2=(q-(rn-1)/2)*.04;FLY.shots.push({k:'r',x:p.x-sa*o2,y:p.y+ca*o2,z:p.z-4,vx:(f.x-sa*sp2)*v,vy:(f.y+ca*sp2)*v,vz:f.z*v,life:4.5,m:1,tg:FLY.lockT>.35?FLY.lock:null,sm:0})}Snd.pb&&Snd.pb('blowoff',.6,.7)||Snd.shot();return}
 const can=wk==='cannon';FLY.cd=FWPN[wk].cd/fwu('fgun','rate');FLY.side=-FLY.side;const v=p.spd+(can?2600:2900),off=can?FLY.side*3:FLY.side*5;
 const f2=flyAim(f,p.x+ca*P.len*.45,p.y+sa*P.len*.45,p.z+f.z*P.len*.45-2,v),sp=.012,ax=f2.x+(Math.random()-.5)*sp,ay=f2.y+(Math.random()-.5)*sp,az=f2.z+(Math.random()-.5)*sp;
 FLY.shots.push({k:can?'c':'m',x:p.x+ca*P.len*.45-sa*off,y:p.y+sa*P.len*.45+ca*off,z:p.z+f.z*P.len*.45-2,vx:ax*v,vy:ay*v,vz:az*v,life:1.6});w.muzzle=.04;Snd.shot()}
function flyLaser(w,p,f,P){const x0=p.x+f.x*P.len*.5,y0=p.y+f.y*P.len*.5,z0=p.z+f.z*P.len*.5-2;let d=0,hx=x0,hy=y0,hz=z0,hit=null;const MAX=2800;
 if(FLY.lock&&(typeof aimOn!=='function'||aimOn())){const t=FLY.lock,tz=t.dfb?t.z:(t.zz||4),dx=t.x-x0,dy=t.y-y0,dz=tz-z0,dl=Math.hypot(dx,dy,dz);if(dl>1&&dl<MAX)f={x:dx/dl,y:dy/dl,z:dz/dl}}
 for(d=30;d<=MAX;d+=30){hx=x0+f.x*d;hy=y0+f.y*d;hz=z0+f.z*d;if(typeof DF!=='undefined'&&DF.on){const b=dfAt(hx,hy,hz);if(b){hit=b;break}}if(hz<40){for(const c of w.cars){if(c===p||!flyCanHit(c))continue;if(Math.abs(c.x-hx)<(c.L||42)*.6&&Math.abs(c.y-hy)<(c.L||42)*.6){hit=c;break}}if(hit)break}
  if(hz<130&&hz<=flyGround(hx,hy)+1)break;if(hz<-5)break}
 FLY.las={x0,y0,z0,x1:hx,y1:hy,z1:hz,t:.09};
 if(d<=MAX){if(hit){if(hit.dfb)dfDmg(hit,3.5*(SAVE.hero==='marek'?1.6:1),'P');else hurt(hit,7)}for(const q of w.peds)if(Math.abs(q.x-hx)<22&&Math.abs(q.y-hy)<22&&!(q.down>0)){q.down=2.4;q.kvx=rr(-80,80);q.kvy=rr(-80,80)}
  FLY.lasB=(FLY.lasB||0)+1;if(FLY.lasB%6===0)blast(w,hx,hy,46,hit?30:20);else sparks(w,hx,hy,4,'#c060ff');if(FLY.lasB%2)FLY.trail.push({x:hx,y:hy,z:hz+4,t:0,max:.7,s:rr(5,10)})}
 if(!FLY.lasS||w.t-FLY.lasS>.12){FLY.lasS=w.t;Snd.pb&&Snd.pb('blowoff',.18,2.2)||Snd.shot()}}
function flyImpact(w,s,x,y,z,car){const nb=(w.booms||[]).length,np=(w.parts||[]).length;flyImpact0(w,s,x,y,z,car);if(z>18){const B=w.booms||[];for(let i=Math.max(0,nb-1);i<B.length;i++)if(B[i].z===undefined)B[i].z=z;const Pp=w.parts||[];for(let i=np;i<Pp.length;i++)Pp[i].bz=z}}
function flyImpact0(w,s,x,y,z,car){if(s.o){if(s.k==='r')dfBoom(x,y,z+8,.6);else sparks(w,x,y,3,'#ffd27a');return}if(s.k==='g'){blast(w,x,y,105,140);for(let i=0;i<5;i++)FLY.trail.push({x:x+rr(-18,18),y:y+rr(-18,18),z:z+rr(0,20),t:0,max:rr(1,2),s:rr(14,28),fire:i<3});return}if(s.k==='b'){const R=fwu('fbomb','rad');blast(w,x,y,R,220);for(let i=0;i<7;i++)FLY.trail.push({x:x+rr(-R*.25,R*.25),y:y+rr(-R*.25,R*.25),z:z+rr(0,30),t:0,max:rr(1.4,2.6),s:rr(22,40),fire:i<4});return}if(s.k==='r'){blast(w,x,y,fwu('frk','rad'),160);for(let i=0;i<6;i++)FLY.trail.push({x:x+rr(-20,20),y:y+rr(-20,20),z:z+rr(0,25),t:0,max:rr(1.2,2.2),s:rr(18,34),fire:i<3});return}
 if(s.k==='c'){blast(w,x,y,42,38*fwu('fgun','dmg'));return}
 sparks(w,x,y,5,'#ffd27a');if(car)hurt(car,16*fwu('fgun','dmg'));for(const q of w.peds)if(Math.abs(q.x-x)<16&&Math.abs(q.y-y)<16&&!(q.down>0)){q.down=2.2;q.kvx=rr(-60,60);q.kvy=rr(-60,60)}}
function flyShots(w,dt){FLY.mw=Math.max(0,(FLY.mw||0)-dt);FLY.flcd=Math.max(0,(FLY.flcd||0)-dt);if(FLY.flc<4){FLY.flr=(FLY.flr||0)+dt;if(FLY.flr>7){FLY.flr=0;FLY.flc++;flyFlUI()}}
 for(let i=FLY.fls.length-1;i>=0;i--){const q=FLY.fls[i];q.t+=dt;q.vz-=70*dt;q.vx*=1-dt*.6;q.vy*=1-dt*.6;q.x+=q.vx*dt;q.y+=q.vy*dt;q.z+=q.vz*dt;FLY.trail.push({x:q.x,y:q.y,z:q.z,t:0,max:.45,s:rr(7,12),fire:true});if(q.t>q.max||q.z<2)FLY.fls.splice(i,1)}
if(FLY.bq&&FLY.bq.n>0){FLY.bq.t-=dt;if(FLY.bq.t<=0){FLY.bq.t=.085;FLY.bq.n--;const p=w.player,P=PLANES[p.air],sa=Math.sin(p.a),ca=Math.cos(p.a),off=(FLY.bq.n%2?1:-1)*P.len*.08;FLY.shots.push({k:'b',x:p.x-sa*off,y:p.y+ca*off,z:p.z-P.len*.1-3,vx:(p.vx||Math.cos(p.a)*p.spd)*.95,vy:(p.vy||Math.sin(p.a)*p.spd)*.95,vz:Math.min(0,p.vz||0)-240,life:16,sp:0});Snd.pb&&Snd.pb('blowoff',.25,.6)}}for(let i=FLY.shots.length-1;i>=0;i--){const s=FLY.shots[i];s.life-=dt;
  if(s.k==='r'){if(s.tg===w.player&&FLY.fls.length){let bf=null,bd=2400;for(const q of FLY.fls){const d=Math.hypot(q.x-s.x,q.y-s.y,q.z-s.z);if(d<bd){bd=d;bf=q}}if(bf)s.tg=bf}
   if(s.tg===w.player)FLY.mw=Math.max(FLY.mw||0,Math.hypot(s.x-w.player.x,s.y-w.player.y,s.z-w.player.z)<3200?.3:0);
   const t=s.tg;if(t&&t.flare&&Math.hypot(t.x-s.x,t.y-s.y,t.z-s.z)<60){s.life=0}
   if(t&&(t.flare?t.t<t.max:t.dfb?!t.dead&&!t.fall:(w.cars.includes(t)||w.peds.includes(t)))&&!t.wreck){const dx=t.x-s.x,dy=t.y-s.y,dz=(t.flare||t.dfb||t.air?t.z:4)-s.z,d=Math.hypot(dx,dy,dz)||1,v=Math.hypot(s.vx,s.vy,s.vz),k=Math.min(1,dt*3.2);s.vx+=(dx/d*v-s.vx)*k;s.vy+=(dy/d*v-s.vy)*k;s.vz+=(dz/d*v-s.vz)*k}
   s.sm-=dt;if(s.sm<=0){s.sm=.03;FLY.trail.push({x:s.x,y:s.y,z:s.z,t:0,max:1.1,s:rr(2.5,5)})}}
  if(s.k==='g'||s.k==='b'){s.vz-=(s.k==='b'?1100:420)*dt;s.vx*=1-dt*.15;s.vy*=1-dt*.15}
  const st=Math.max(1,Math.ceil(Math.hypot(s.vx,s.vy,s.vz)*dt/30));let hit=false;
  for(let j=0;j<st&&!hit;j++){s.x+=s.vx*dt/st;s.y+=s.vy*dt/st;s.z+=s.vz*dt/st;
   if(s.z<40&&!s.o){for(const c of w.cars){if(c===w.player||!flyCanHit(c))continue;if(Math.abs(c.x-s.x)<(c.L||42)*.55&&Math.abs(c.y-s.y)<(c.L||42)*.55&&s.z<22){flyImpact(w,s,s.x,s.y,s.z,c);hit=true;break}}}
   if(!hit&&typeof DF!=='undefined'&&DF.on&&dfHit(w,s))hit=true;
   if(!hit&&s.z<460){const gh=flyGround(s.x,s.y);if(s.z<=gh+1){flyImpact(w,s,s.x,s.y,gh,null);hit=true}}}
  if(hit||s.life<=0||s.z<-5){if(!hit&&(s.k==='r'||s.k==='g'||s.k==='b'))flyImpact(w,s,s.x,s.y,Math.max(0,s.z),null);FLY.shots.splice(i,1)}}
 for(let i=FLY.trail.length-1;i>=0;i--){const q=FLY.trail[i];q.t+=dt;q.z+=dt*8;if(q.t>q.max)FLY.trail.splice(i,1)}if(FLY.trail.length>400)FLY.trail.splice(0,FLY.trail.length-400)}

/* ---------- camera (called from R3.camFor) ---------- */
function flyCam(R,w,dt){const C=R.cam,p=w.player,P=PLANES[p.air],f=flyFwd(p),L=P.len;
 if(C.far!==14000){C.far=14000;C.near=4;C.updateProjectionMatrix()}R.fogMul=.32;
 if(FLY.cockpit){const ck={sport:[.12,.11],jet:[.28,.1],su7:[.3,.1],liner:[.44,.06],koncept:[.2,.1]}[p.air]||[.25,.1],ax=FLY.ax||(FLY.ax=new THREE.Vector3()),q=FLY.q||(FLY.q=new THREE.Quaternion());ax.set(f.x,f.z,f.y).normalize();
  const sk=shakeA*.25,hy=L*ck[1]+3;C.position.set(p.x+f.x*L*ck[0]+rr(-sk,sk),p.z+f.z*L*ck[0]+hy,p.y+f.y*L*ck[0]+rr(-sk,sk));FLY.cam={x:C.position.x,y:C.position.y,z:C.position.z};
  q.setFromAxisAngle(ax,p.roll);C.up.set(0,1,0).applyQuaternion(q);C.lookAt(C.position.x+f.x*1000,C.position.y+f.z*1000-60,C.position.z+f.y*1000);C.up.set(0,1,0);
  C.fov+=((72+Math.min(10,p.spd/140)+(p.boost?6:0))-C.fov)*Math.min(1,dt*3);if(C.near!==1)C.near=1;C.updateProjectionMatrix();flyCkPose(C,p,true);R.focus={x:p.x+f.x*900,y:p.y+f.y*900,r:Math.min(isTouch?2300:3200,1500+p.z*1.1)};return}
 if(C.near!==4){C.near=4;C.updateProjectionMatrix()}if(FLY.ck)flyCkPose(C,p,false);
 const D=L*1.35+48,H=L*.4+24;const tx=p.x-f.x*D,ty=p.z-f.z*D+H,tz=p.y-f.y*D;
 const c=FLY.cam||(FLY.cam={x:tx,y:ty,z:tz});const k=Math.min(1,dt*7);c.x+=(tx-c.x)*k;c.y+=(ty-c.y)*k;c.z+=(tz-c.z)*k;
 const sk=shakeA*.5;C.position.set(c.x+rr(-sk,sk),Math.max(c.y,(FLY.gH||0)+12),c.z+rr(-sk,sk));
 const q=FLY.q||(FLY.q=new THREE.Quaternion()),ax=FLY.ax||(FLY.ax=new THREE.Vector3());ax.set(f.x,f.z,f.y).normalize();q.setFromAxisAngle(ax,p.roll*.45);C.up.set(0,1,0).applyQuaternion(q);
 C.lookAt(p.x+f.x*L*1.8,p.z+f.z*L*1.8-L*.25,p.y+f.y*L*1.8);C.up.set(0,1,0);
 C.fov+=((64+Math.min(16,p.spd/90)+(p.boost?8:0))-C.fov)*Math.min(1,dt*3);C.updateProjectionMatrix();
 R.focus={x:p.x+f.x*700,y:p.y+f.y*700,r:Math.min(isTouch?2300:3200,1500+p.z*1.1)}}

/* ---------- render plane, shots, trails (called before R3.render) ---------- */
function flyRender(w,dt){if(!FLY.on||!FLY.mesh||!w.player||!w.player.air)return;const p=w.player,g=FLY.mesh,U=g.userData,T3=THREE;
 g.position.set(p.x,p.z,p.y);g.children[0].visible=!FLY.cockpit;const ckE=$('flyCk');if(ckE)ckE.className=FLY.cockpit?'on '+p.air:'';if(ckE&&FLY.cockpit){const k=Math.min(1,dt*9);FLY.yr=(FLY.yr||0)+((FLY.inR||0)-(FLY.yr||0))*k;FLY.yp=(FLY.yp||0)+((FLY.inP||0)-(FLY.yp||0))*k;const y=ckE.querySelector('.yk');if(y)y.style.transform='translateY('+(-FLY.yp*3.5).toFixed(2)+'vh) rotate('+(FLY.yr*28).toFixed(1)+'deg)'}g.rotation.set(0,0,0);g.rotation.order='YZX';g.rotation.y=-p.a;g.rotation.z=p.pitch;g.rotation.x=p.roll;
 if(U.prop)U.prop.rotation.x+=dt*40;if(U.fans)for(const f of U.fans)f.rotation.x+=dt*25;U.bc.visible=(w.t*1.6%1)<.12;if(U.ab){U.ab.visible=!!p.boost&&!U.fl;U.ab.scale.set(1,.8+Math.random()*.4,1)}if(U.fl){const b=p.boost,k=(b?1.7:1)*(.85+Math.random()*.3),r=b?1.2:1;for(const f of U.fl){f.scale.set(k,r,r);f.children[0].material.opacity=b?.85:.7}}
 if(U.mis){const n=1;for(let i=0;i<U.mis.length;i++)U.mis[i].visible=FLY.cd<.2||i%2!==(FLY.side>0?0:1)}
 const gh=FLY.gH||0,alt=p.z-gh;{const D=flyDim(p.air),k=1+alt/1400;U.sh.position.set(p.x,gh+1.2,p.y);U.sh.rotation.y=-p.a;U.sh.scale.set(D.l*k,D.w*k,1);U.sh.material.opacity=Math.max(0,.5-alt/1300)}
 if(!FLY.tr){FLY.tr=new T3.InstancedMesh(new T3.BoxGeometry(1,1,1),new T3.MeshBasicMaterial({color:new T3.Color(1,.78,.35).multiplyScalar(3),transparent:true,blending:T3.AdditiveBlending,depthWrite:false}),400);FLY.tr.frustumCulled=false;R3.scene.add(FLY.tr);
  {const sg=new T3.PlaneGeometry(2.4,2.4),fa=new T3.InstancedBufferAttribute(new Float32Array(400).fill(1),1);sg.setAttribute('aFade',fa);const sm=new T3.MeshBasicMaterial({color:0xd8d8d8,map:R3.puffTex(),transparent:true,depthWrite:false});sm.onBeforeCompile=sh=>{sh.vertexShader='attribute float aFade;\nvarying float vFade;\n'+sh.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvFade=aFade;');sh.fragmentShader='varying float vFade;\n'+sh.fragmentShader.replace('#include <dithering_fragment>','gl_FragColor.a*=vFade;\n#include <dithering_fragment>')};FLY.sm=new T3.InstancedMesh(sg,sm,400);FLY.smF=fa}FLY.sm.frustumCulled=false;FLY.sm.instanceColor=null;R3.scene.add(FLY.sm);
  const IM=(g,m,n)=>{const q=new T3.InstancedMesh(g,m,n);q.frustumCulled=false;R3.scene.add(q);return q};
  FLY.rb=IM(new T3.CylinderGeometry(1,1,1,10).rotateZ(Math.PI/2),new T3.MeshStandardMaterial({color:0xd8dce2,metalness:.6,roughness:.35,emissive:0x202226}),160);
  FLY.rn=IM(new T3.ConeGeometry(1,1,10).rotateZ(-Math.PI/2),new T3.MeshStandardMaterial({color:0xd0202a,metalness:.3,roughness:.4,emissive:0x400608}),160);
  FLY.rf=IM(new T3.ConeGeometry(1,1,10,1,true).rotateZ(Math.PI/2),new T3.MeshBasicMaterial({color:new T3.Color(1,.55,.15).multiplyScalar(2.2),transparent:true,opacity:.9,blending:T3.AdditiveBlending,depthWrite:false,side:T3.DoubleSide}),160);
  FLY.ob=IM(new T3.SphereGeometry(1,12,8),new T3.MeshStandardMaterial({color:0x3a4228,metalness:.4,roughness:.5,emissive:0x0c0e08}),200);
  FLY.of=IM(new T3.BoxGeometry(1,1,1),new T3.MeshStandardMaterial({color:0x2a2e22,metalness:.4,roughness:.5}),400);
  FLY.ol=IM(new T3.SphereGeometry(1,8,6),new T3.MeshBasicMaterial({color:new T3.Color(1,.25,.15).multiplyScalar(2.5)}),200);
  FLY.m4=new T3.Matrix4();FLY.qq=new T3.Quaternion();FLY.vx=new T3.Vector3(1,0,0);FLY.vd=new T3.Vector3();FLY.vp=new T3.Vector3();FLY.vs=new T3.Vector3();flyPrj(IM)}
 let n=0,nr=0,no=0,nf=0,nl=0,nm=0,nb2=0,ngg=0,nbb=0;const PG=FLY.pg&&FLY.pg.rocket;const put=(M,i,d,sx,sy,sz)=>{FLY.m4.compose(FLY.vp.set(FLY._px+FLY.vd.x*d,FLY._py+FLY.vd.y*d,FLY._pz+FLY.vd.z*d),FLY.qq,FLY.vs.set(sx,sy,sz));M.setMatrixAt(i,FLY.m4)};
 for(const s of FLY.shots){FLY.vd.set(s.vx,s.vz,s.vy).normalize();FLY.qq.setFromUnitVectors(FLY.vx,FLY.vd);FLY._px=s.x;FLY._py=s.z;FLY._pz=s.y;
  if(s.k==='r'&&nr<160){if(PG){if(s.m)put(FLY.rm,nm++,0,24,1.3,1.3);else put(FLY.rb,nb2++,0,16,1.2,1.2)}else{put(FLY.rb,nr,0,12,1.6,1.6);put(FLY.rn,nr,7.5,3.2,1.6,1.6)}put(FLY.rf,nr,(PG?(s.m?-15:-11.5):-9)-Math.random()*2,6+Math.random()*5,1.4,1.4);nr++}
  else if((s.k==='g'||s.k==='b')&&no<200){const b=s.k==='b';if(PG){if(b)put(FLY.obb,nbb++,0,20,1.9,1.9);else put(FLY.ob,ngg++,0,8.2,1.9,1.9)}else{put(FLY.ob,no,0,b?8.5:4,b?3.2:3.2,b?3.2:3.2);if(b&&nf<398){put(FLY.of,nf++,-6.5,2.6,7,.5);put(FLY.of,nf++,-6.5,2.6,.5,7)}}if(nl<200&&(s.life*6|0)%2)put(FLY.ol,nl++,b?2:0,1.1,1.1,1.1);no++}
  else if(n<400){put(FLY.tr,n++,0,s.k==='c'?40:46,s.k==='c'?2.6:2.2,s.k==='c'?2.6:2.2)}}
 FLY.tr.count=n;FLY.tr.instanceMatrix.needsUpdate=true;for(const[M,c]of[[FLY.rb,nr],[FLY.rn,nr],[FLY.rf,nr],[FLY.ob,no],[FLY.of,nf],[FLY.ol,nl]]){M.count=c;M.instanceMatrix.needsUpdate=true}if(PG){FLY.rb.count=nb2;FLY.rn.count=0;FLY.ob.count=ngg;for(const[M,c]of[[FLY.rm,nm],[FLY.obb,nbb]]){M.count=c;M.instanceMatrix.needsUpdate=true}}n=0;FLY.qq.identity();
 const cq=R3.cam?R3.cam.quaternion:FLY.qq;for(const q of FLY.trail){if(n>=400)break;const a=q.t/q.max,sc=q.s*(1+a*2.2);FLY.m4.compose(FLY.vp.set(q.x,q.z,q.y),cq,FLY.vs.set(sc,sc,sc));FLY.sm.setMatrixAt(n,FLY.m4);FLY.smF.array[n++]=Math.min(1,(1-a)*1.6)*.75}FLY.smF.needsUpdate=true;
 FLY.sm.count=n;FLY.sm.instanceMatrix.needsUpdate=true;
 if(!FLY.lz){FLY.lz=new T3.Group();const c1=new T3.Mesh(new T3.CylinderGeometry(1,1,1,10,1,true),new T3.MeshBasicMaterial({color:new T3.Color(.8,.3,1).multiplyScalar(3),transparent:true,opacity:.95,blending:T3.AdditiveBlending,depthWrite:false})),c2=new T3.Mesh(new T3.CylinderGeometry(1,1,1,12,1,true),new T3.MeshBasicMaterial({color:new T3.Color(.55,.1,1),transparent:true,opacity:.35,blending:T3.AdditiveBlending,depthWrite:false}));c1.scale.set(1.6,1,1.6);c2.scale.set(5,1,5);FLY.lz.add(c1,c2);FLY.lz.children.forEach(m=>m.frustumCulled=false);FLY.lzH=new T3.Mesh(new T3.SphereGeometry(1,12,8),c1.material);FLY.lzH.frustumCulled=false;R3.scene.add(FLY.lz,FLY.lzH)}
 {const L=FLY.las;if(L&&L.t>0){L.t-=dt;const dx=L.x1-L.x0,dy=L.y1-L.y0,dz=L.z1-L.z0,len=Math.hypot(dx,dy,dz)||1;FLY.lz.visible=FLY.lzH.visible=true;FLY.lz.position.set((L.x0+L.x1)/2,(L.z0+L.z1)/2,(L.y0+L.y1)/2);FLY.vd.set(dx/len,dz/len,dy/len);FLY.lz.quaternion.setFromUnitVectors(FLY.vy||(FLY.vy=new T3.Vector3(0,1,0)),FLY.vd);FLY.lz.scale.set(1+Math.random()*.4,len,1+Math.random()*.4);FLY.lzH.position.set(L.x1,L.z1,L.y1);FLY.lzH.scale.setScalar(10+Math.random()*8)}else FLY.lz.visible=FLY.lzH.visible=false}
 // HUD
 flyWIcon();
 if(FLY.tip>0){FLY.tip-=dt;const h=$('hint');if(h)h.textContent=isTouch?'':'←→ náklon • ↑ nos nahoru ↓ nos dolů • W/S rychlost • MEZERNÍK nitro • CTRL/MYŠ střelba • Q zbraň • C kokpit • T autopilot • X jiné letadlo • R rádio • B písnička • V přistát'}const hud=$('flyHud');if(hud){const P=PLANES[p.air],wk=P.wpn.length?P.wpn[FLY.wi%P.wpn.length]:null;hud.innerHTML=`<b>${P.ic} ${P.name}</b><span>${Math.round(p.spd*.42*1.6)} km/h</span><span>▲ ${Math.round(alt*flyM)} m</span>${wk?`<span class="w">${FWPN[wk].n}</span>`:'<span class="w">BEZ ZBRANÍ</span>'}${FLY.ap?'<span class="ap">AP</span>':''}`}
 const lk=$('flyLock');if(lk){const t=FLY.lock;if(t&&/^(rocket|laser|mg|cannon|rpg)$/.test(PLANES[p.air].wpn[FLY.wi%PLANES[p.air].wpn.length])){const v=FLY.vp.set(t.x,t.dfb?t.z:6,t.y).project(R3.cam);if(v.z<1){lk.style.display='block';lk.style.left=((v.x+1)/2*VW)+'px';lk.style.top=((1-v.y)/2*VH)+'px';lk.classList.toggle('ok',FLY.lockT>.35)}else lk.style.display='none'}else lk.style.display='none'}}

/* ---------- hangar ---------- */
const PINFO={sport:{price:0,d:'Lehké akrobatické letadlo. Obratné, hravé, s kulometem, raketometem a granáty.'},liner:{price:80000,d:'Velký dopravní stroj. Pomalý a těžký, ale z výšky uvidíš celé Ústí. Shodí granáty a vystřelí rakety.'},jet:{price:200000,d:'Stíhačka s kanónem, naváděnými raketami a přídavným spalováním. Nejrychlejší nad Labem.'},su7:{price:150000,d:'Místní úprava staré stíhačky: grafitový trup se žlutými pruhy, oranžový kužel v nose a žihadlo v ocase. Dva kanóny, bloky raket a pumy. Těžší v zatáčkách, zato pořádně kousne.'},koncept:{price:350000,d:'Tajný trojúhelník se znakem Z. Fialový laser pálí bez přestávky, k tomu raketomet a granáty.'}};
const PORD=['sport','liner','jet','su7','koncept'];let hIdx=0;
function flyOwned(){if(!SAVE.planes)SAVE.planes=['sport'];return SAVE.planes}
function flyBuy(k){const P=PINFO[k];if(flyOwned().includes(k))return true;if(SAVE.cash<P.price){floatMsg('Málo prachů',1.5);return false}SAVE.cash-=P.price;SAVE.planes.push(k);SAVE.plane=k;save();toast('✈ '+PLANES[k].name+' JE TVOJE!');AN&&AN.ev&&AN.ev('plane_unlock',{plane:k});return true}
const PGRAF=[['none','Bez'],['usti','ÚSTÍ tag'],['andel','Anděl'],['labe','Labe'],['plamen','Plameny'],['zoryx','Neon hvězdy'],['komix','Komiks BUM!']];
function showHangar(){hIdx=Math.max(0,PORD.indexOf(SAVE.plane||'sport'));show('scr-hangar');renderHangar()}
function renderHangar(){const el=$('scr-hangar'),k=PORD[hIdx],P=PLANES[k],I=PINFO[k],own=flyOwned().includes(k),bar=(l,v)=>`<div class="stat"><span>${l}</span><div class="bar"><i style="width:${clamp(v,5,100)}%"></i></div></div>`;
 const btn=own?(SAVE.plane===k?'<button class="btn" disabled>VYBRÁNO</button>':`<button class="btn" data-hpick="${k}">VYBRAT</button>`):`<button class="btn pink" data-hbuy="${k}" ${SAVE.cash<I.price?'disabled':''}>KOUPIT • ${I.price.toLocaleString('cs-CZ')} Kč</button>`;
 el.innerHTML=topBar('HANGÁR')+`<div class="card" style="width:100%;max-width:560px"><div class="carview ${own?'':'locked'}" style="background-image:url(art/plane_${k==='su7'?'sersen':k}.jpg?v=1)">${own?'':'<span class="hlk">🔒 ZAMČENO</span>'}</div>
 <div class="gnav"><button class="btn sm dark" data-hnav="-1">‹</button><div style="text-align:center"><h3>${P.ic} ${P.name}</h3><div class="tag">${hIdx+1} / ${PORD.length}${own?'':' • ZAMČENO'}</div></div><button class="btn sm dark" data-hnav="1">›</button></div>
 <p>${I.d}</p>${bar('Rychlost',P.max/18)}${bar('Obratnost',P.roll*22)}${bar('Výzbroj',P.wpn.length*24+(k==='koncept'?10:0))}<p class="note" style="margin:4px 0 8px">🎯 ${P.wpn.map(w=>FWPN[w].n).join(' • ')}</p>
 ${own?`<div style="font:700 11px Oswald,sans-serif;letter-spacing:3px;color:#aab;margin:10px 0 4px;text-align:center">🖌 GRAFFITI NA LETADLE</div><div class="hgraf">${PGRAF.map(([v,n])=>`<button class="btn sm ${((SAVE.pgraf||{})[k]||'none')===v?'':'dark'}" data-hgraf="${v}">${n}</button>`).join('')}</div>`:''}
 <div style="text-align:center">${btn}</div><p class="note">Letadlo vybereš ve městě tlačítkem ✈ LETADLA (klávesa V). Je nezničitelné.</p></div>`;
 el.querySelectorAll('[data-hnav]').forEach(b=>b.onclick=()=>{Snd.click&&Snd.click();hIdx=(hIdx+Number(b.dataset.hnav)+PORD.length)%PORD.length;renderHangar()});
 el.querySelectorAll('[data-hbuy]').forEach(b=>b.onclick=()=>{Snd.click&&Snd.click();if(flyBuy(b.dataset.hbuy)){FLY.panK=null;renderHangar()}});
 el.querySelectorAll('[data-hgraf]').forEach(b=>b.onclick=()=>{Snd.click&&Snd.click();SAVE.pgraf=SAVE.pgraf||{};SAVE.pgraf[k]=b.dataset.hgraf;save();renderHangar();if(FLY.on&&G.world.player.air===k&&FLY.mesh){}})
 el.querySelectorAll('[data-hpick]').forEach(b=>b.onclick=()=>{Snd.click&&Snd.click();SAVE.plane=b.dataset.hpick;save();renderHangar()})}

/* ---------- UI ---------- */
const FLY_CK_OFF=1; // cockpit view temporarily disabled (user 2026-12-12)
function flyCockpit(){if(FLY_CK_OFF){FLY.cockpit=false;toast&&toast('🎥 Pohled z kokpitu zatím není');return}FLY.cockpit=!FLY.cockpit;try{localStorage.flyCk=FLY.cockpit?1:''}catch(e){}toast&&toast(FLY.cockpit?'🎥 KAMERA: Z KOKPITU':'🎥 KAMERA: ZVENKU')}
try{FLY.cockpit=!FLY_CK_OFF&&!!localStorage.flyCk;FLY.ap=localStorage.flyAp!=='0'}catch(e){FLY.ap=true}
function flyApT(){FLY.ap=!FLY.ap;try{localStorage.flyAp=FLY.ap?'1':'0'}catch(e){}toast&&toast(FLY.ap?'🛬 AUTOPILOT ZAP — pusť ovládání a letadlo se samo vyrovná':'AUTOPILOT VYP — letíš úplně sám');const b=$('flyAp');if(b)b.classList.toggle('on',FLY.ap)}
function flyWpn(){const w=G.world,p=w&&w.player;if(!p||!p.air)return;const L=PLANES[p.air].wpn;if(!L.length)return;FLY.wi=(FLY.wi+1)%L.length;const a=$('area');a.textContent='🎯 '+FWPN[L[FLY.wi]].n;a.classList.add('on');areaT=1.6}
function flyDraw(){let b=$('flyB');const p=G.world&&G.world.player,can=G.mode==='roam'&&!G.zombie&&!G.vs&&p&&!(typeof VS!=='undefined'&&VS.on);
 if(!b){b=document.createElement('button');b.id='flyB';b.onclick=e=>{e.stopPropagation();Snd.click&&Snd.click();if(FLY.on)flyEnd();else{FLY.open=!FLY.open;flyDraw()}};document.body.appendChild(b);
  const h=document.createElement('div');h.id='flyHud';document.body.appendChild(h);const l=document.createElement('div');l.id='flyLock';document.body.appendChild(l);const ck=document.createElement('div');ck.id='flyCk';ck.innerHTML='<i class="fr"></i><i class="gs"></i><i class="hz"></i><svg class="yk" viewBox="-200 -120 400 260"><defs><linearGradient id="ykg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a3f4a"/><stop offset="1" stop-color="#16181d"/></linearGradient></defs><rect x="-14" y="30" width="28" height="120" rx="6" fill="#111317"/><path d="M-150,-40 Q-160,40 -110,60 L110,60 Q160,40 150,-40 L118,-40 Q122,22 96,30 L-96,30 Q-122,22 -118,-40 Z" fill="url(#ykg)" stroke="#5a606c" stroke-width="3"/><rect x="-170" y="-80" width="44" height="110" rx="18" fill="#1d2026" stroke="#5a606c" stroke-width="3"/><rect x="126" y="-80" width="44" height="110" rx="18" fill="#1d2026" stroke="#5a606c" stroke-width="3"/><rect x="-36" y="18" width="72" height="34" rx="8" fill="#0d0f12" stroke="#7a2bd6" stroke-width="2"/><text x="0" y="42" text-anchor="middle" font-family="Bangers,sans-serif" font-size="22" fill="#ffcc00">ÚSTÍ</text><circle cx="-148" cy="-62" r="7" fill="#ff3b3b"/><circle cx="148" cy="-62" r="7" fill="#3ddc84"/></svg><i class="dash"></i>';document.body.appendChild(ck);
  const pn=document.createElement('div');pn.id='flyPan';document.body.appendChild(pn);
  const tc=document.createElement('div');tc.id='flyTouch';tc.innerHTML='<div id="flyJoy"><i></i></div><button id="flyCam">🎥</button><button id="flyAp" class="on">AP</button><button id="flyFire">PAL</button><button id="flyW">🎯</button><button id="flyBo">⚡</button><button id="flySw">✈⇄</button><button id="flyFl">🎆<small>4</small></button>';document.body.appendChild(tc);flyTouchInit()}
 b.style.display=can?'flex':'none';const bh=FLY.on?'🛬 PŘISTÁT<small>zpět do auta (V)</small>':'✈ LETADLA<small>let nad Ústím (V)</small>';if(b.innerHTML!==bh)b.innerHTML=bh;
 const pn=$('flyPan');pn.classList.toggle('on',!!(FLY.open&&can&&!FLY.on));if(FLY.open&&can)for(const t in FLY_GLB)flyLoadGlb(t);const pk=flyOwned().join()+'|'+SAVE.cash;if(FLY.panK===pk)return;FLY.panK=pk;pn.innerHTML='<h3>VYBER LETADLO</h3>'+PORD.map(k=>[k,PLANES[k]]).map(([k,P])=>{const own=flyOwned().includes(k);return `<button data-fly="${k}" class="${own?'':'lk'}" style="background-image:linear-gradient(90deg,rgba(8,10,20,.92) 30%,rgba(8,10,20,.45)),url(art/plane_${k==='su7'?'sersen':k}.jpg?v=1)"><span>${own?P.ic:'🔒'}</span><b>${P.name}${own?'':` • ${PINFO[k].price.toLocaleString('cs-CZ')} Kč`}</b><small>${k==='koncept'?'trojúhelník Z • FIALOVÝ LASER, raketomet, granáty':k==='jet'?'kanón, naváděné rakety, raketomet, granáty • přídavné spalování':k==='sport'?'obratné • kulomet, raketomet, granáty':'velké a pomalé • granáty a raketomet'}</small></button>`}).join('')+'<button data-df="1" style="background:linear-gradient(90deg,rgba(255,77,77,.45),rgba(120,10,20,.3))"><span>⚔</span><b>VZDUŠNÝ BOJ A LETECKÉ MISE</b><small>boti každý sám za sebe • mise • DOKTOR RAP 🎤</small></button><p>Letadlo je nezničitelné — o střechy a zem se jen odrazí.</p>';
 {const d=pn.querySelector('[data-df]');if(d)d.onclick=ev=>{ev.stopPropagation();if(typeof dfSel==='function')dfSel()}}pn.querySelectorAll('[data-fly]').forEach(e=>e.onclick=ev=>{ev.stopPropagation();const k=e.dataset.fly;if(!flyOwned().includes(k)){if(!flyBuy(k))return}SAVE.plane=k;save();flyStart(k)})}
function flyTouchInit(){const J=FLY.joy,jz=$('flyJoy'),kn=jz.firstChild;
 jz.addEventListener('pointerdown',e=>{e.preventDefault();e.stopPropagation();J.id=e.pointerId;J.ox=e.clientX;J.oy=e.clientY;J.x=J.y=0;jz.setPointerCapture(e.pointerId)});
 jz.addEventListener('pointermove',e=>{if(e.pointerId!==J.id)return;const dx=e.clientX-J.ox,dy=e.clientY-J.oy,R=55,d=Math.hypot(dx,dy),k=d>R?R/d:1;J.x=dx*k/R;J.y=dy*k/R;kn.style.transform=`translate(${dx*k}px,${dy*k}px)`});
 const up=e=>{if(e.pointerId!==J.id)return;J.id=null;J.x=J.y=0;kn.style.transform=''};jz.addEventListener('pointerup',up);jz.addEventListener('pointercancel',up);
 const hold=(id,key)=>{const el=$(id);el.addEventListener('pointerdown',e=>{e.preventDefault();e.stopPropagation();FLY[key]=true});for(const ev of['pointerup','pointercancel','pointerleave'])el.addEventListener(ev,()=>{FLY[key]=false})};
 hold('flyFire','tfire');hold('flyBo','tboost');$('flyW').addEventListener('pointerdown',e=>{e.preventDefault();e.stopPropagation();flyWpn()});$('flySw').addEventListener('pointerdown',e=>{e.preventDefault();e.stopPropagation();flySwitch()});$('flyAp').classList.toggle('on',FLY.ap);$('flyAp').addEventListener('pointerdown',e=>{e.preventDefault();e.stopPropagation();flyApT()});$('flyCam').addEventListener('pointerdown',e=>{e.preventDefault();e.stopPropagation();flyCockpit()});$('flyFl').addEventListener('pointerdown',e=>{e.preventDefault();e.stopPropagation();flyFlare()})}
addEventListener('keydown',e=>{FLY.k[e.code]=true;if(e.code==='KeyX'&&FLY.on&&!e.repeat)flySwitch();if(e.code==='KeyZ'&&FLY.on&&!e.repeat)flyFlare();if(e.code==='KeyV'&&G.mode==='roam'){if(FLY.on)flyEnd();else{FLY.open=!FLY.open;flyDraw()}}if(FLY.on&&e.code==='Space')e.preventDefault()});
addEventListener('keyup',e=>{FLY.k[e.code]=false});addEventListener('blur',()=>{FLY.k={}});
setInterval(()=>{if(typeof G==='undefined')return;const p=G.world&&G.world.player;if(FLY.on&&(G.mode!=='roam'&&G.mode!=='paused'&&!(G.mode==='race'&&G.flyMis)||!p||!p.air)){flyEnd()}flyDraw()},700);
{const st=document.createElement('style');st.textContent=`
#flyB{position:fixed;right:calc(max(12px,env(safe-area-inset-right)) + 176px);top:max(8px,env(safe-area-inset-top));z-index:31;display:none;flex-direction:column;align-items:center;padding:4px 11px;border-radius:12px;border:2px solid #fff;background:linear-gradient(135deg,#1aa3ff,#0b4fd1);color:#fff;font:400 17px Bangers,sans-serif;letter-spacing:1.5px;box-shadow:0 4px 18px rgba(0,0,0,.5);cursor:pointer}
@media (max-aspect-ratio:1/1){#flyB{right:auto;left:54px;top:auto;bottom:calc(max(10px,env(safe-area-inset-bottom)) + 196px);padding:3px 9px;font-size:15px}}
#flyB small{font:10px Oswald,sans-serif;letter-spacing:.3px;opacity:.85}@media (pointer:coarse){#flyB small{display:none}}
#flyPan{position:fixed;left:50%;top:50%;transform:translate(-50%,-50%);z-index:40;display:none;background:rgba(8,10,20,.95);border:2px solid #1aa3ff;border-radius:14px;padding:14px;width:min(92vw,460px);color:#fff;font-family:Oswald,sans-serif;text-align:center}
#flyPan.on{display:block}#flyPan h3{font:400 30px Bangers,sans-serif;letter-spacing:2px;margin:0 0 10px;color:#7fd0ff}
#flyPan button{display:grid;grid-template-columns:54px 1fr;grid-template-rows:auto auto;align-items:center;text-align:left;width:100%;margin:6px 0;padding:8px 12px;border-radius:10px;border:1px solid rgba(255,255,255,.25);background:linear-gradient(90deg,rgba(26,163,255,.25),rgba(255,255,255,.04));color:#fff;cursor:pointer}
#flyPan button{background-size:cover;background-position:center}#flyPan button.lk{opacity:.8}.carview .hlk{position:absolute;left:10px;top:10px;background:rgba(0,0,0,.7);padding:4px 10px;border-radius:6px;font:16px Bangers,sans-serif;letter-spacing:1px}
#flyPan button span{grid-row:1/3;font-size:34px}#flyPan button b{font:400 22px Bangers,sans-serif;letter-spacing:1.2px}#flyPan button small{font-size:12px;opacity:.8}#flyPan p{font-size:12px;opacity:.7;margin:8px 0 0}
#flyHud{position:fixed;left:50%;transform:translateX(-50%);bottom:calc(max(10px,env(safe-area-inset-bottom)) + 8px);z-index:14;display:none;gap:12px;align-items:center;background:rgba(5,8,16,.7);border:1px solid rgba(127,208,255,.5);border-radius:10px;padding:6px 14px;color:#fff;font:15px Oswald,sans-serif;white-space:nowrap}
#flyHud b{font:400 18px Bangers,sans-serif;letter-spacing:1px;color:#7fd0ff}#flyHud .w{color:#ffcc1a}
body.flying #flyHud{display:flex}
#flyLock{position:fixed;width:46px;height:46px;margin:-23px 0 0 -23px;border:2px solid rgba(255,210,60,.8);border-radius:50%;z-index:13;display:none;pointer-events:none;transition:border-color .1s}
#flyLock.ok{border-color:#ff3030;box-shadow:0 0 12px #ff3030}#flyLock.ok:after{content:'LOCK';position:absolute;top:100%;left:50%;transform:translateX(-50%);color:#ff4040;font:12px Oswald,sans-serif}
body.flying #rbtn,body.flying #tbtn{display:block!important;top:calc(max(10px,env(safe-area-inset-top)) + 150px)!important;bottom:auto!important;right:14px!important;z-index:16}body.flying #tbtn{top:calc(max(10px,env(safe-area-inset-top)) + 196px)!important}#flyTouch{display:none}body.flying #flyTouch.on{display:block}
#flyJoy{position:fixed;left:max(22px,env(safe-area-inset-left));bottom:calc(max(22px,env(safe-area-inset-bottom)) + 20px);width:150px;height:150px;border-radius:50%;background:rgba(255,255,255,.1);border:2px solid rgba(255,255,255,.35);z-index:15;touch-action:none}
#flyJoy i{position:absolute;left:50%;top:50%;width:60px;height:60px;margin:-30px 0 0 -30px;border-radius:50%;background:rgba(127,208,255,.55);border:2px solid #fff;pointer-events:none}
#flyCam{right:calc(max(22px,env(safe-area-inset-right)) + 62px);bottom:calc(max(22px,env(safe-area-inset-bottom)) + 148px);width:48px;height:48px;background:rgba(30,30,40,.6)}
#flyCk.ck3 .fr,#flyCk.ck3 .dash,#flyCk.ck3 .yk{display:none!important}#flyCk{display:none;position:fixed;inset:0;z-index:2;pointer-events:none}body.flying #flyCk.on{display:block}
#flyCk .gs{position:absolute;left:50%;top:44%;width:64px;height:64px;margin:-32px 0 0 -32px;border:2px solid rgba(90,255,140,.85);border-radius:50%;box-shadow:0 0 8px rgba(90,255,140,.6)}
#flyCk .gs:before,#flyCk .gs:after{content:'';position:absolute;background:rgba(90,255,140,.9)}#flyCk .gs:before{left:50%;top:-14px;bottom:-14px;width:2px;margin-left:-1px}#flyCk .gs:after{top:50%;left:-14px;right:-14px;height:2px;margin-top:-1px}
#flyCk .fr{position:absolute;inset:0;background:linear-gradient(to bottom,transparent 72%,rgba(10,12,16,.92) 84%),radial-gradient(ellipse 120% 90% at 50% 40%,transparent 62%,rgba(10,12,16,.85) 80%)}
#flyCk.liner .fr{background:linear-gradient(to bottom,rgba(10,12,16,.9) 0 8%,transparent 14% 66%,rgba(30,32,38,.95) 76%),linear-gradient(to right,rgba(10,12,16,.9) 0 3%,transparent 6% 47.5%,rgba(10,12,16,.9) 47.5% 52.5%,transparent 52.5% 94%,rgba(10,12,16,.9) 97%)}#flyCk.liner .gs{display:none}
#flyCk .dash{position:absolute;left:0;right:0;bottom:0;height:16vh;background:linear-gradient(#22252c,#0c0d10);border-top:3px solid #3a3f4a;box-shadow:0 -6px 18px rgba(0,0,0,.6)}#flyCk .yk{position:absolute;left:50%;bottom:-2vh;width:min(46vw,460px);height:auto;transform-origin:50% 60%;margin-left:calc(min(46vw,460px)/-2);z-index:1;filter:drop-shadow(0 6px 10px rgba(0,0,0,.7));will-change:transform}#flyCk.koncept .yk{filter:drop-shadow(0 0 10px rgba(178,92,255,.9)) drop-shadow(0 6px 10px rgba(0,0,0,.7))}#flyCk.koncept .yk path,#flyCk.koncept .yk rect{stroke:#b25cff}#flyCk.koncept .yk text{fill:#e9d4ff}#flyCk.koncept .dash{background:linear-gradient(#2a1240,#0d0616);border-top:3px solid #b25cff;box-shadow:0 -4px 22px rgba(178,92,255,.55)}#flyCk.koncept .dash:after{content:'';position:absolute;left:8%;right:8%;top:22%;height:44%;border-radius:12px;background:repeating-linear-gradient(90deg,rgba(46,240,255,.18) 0 2px,transparent 2px 22px),linear-gradient(90deg,rgba(178,92,255,.25),rgba(46,240,255,.18),rgba(178,92,255,.25));border:1px solid rgba(46,240,255,.5)}@media (orientation:portrait){#flyCk .yk{width:80vw;margin-left:-40vw;bottom:6vh}#flyCk .dash{height:13vh}}#flyCk .hz{position:absolute;left:30%;right:30%;top:44%;height:0;border-top:1px dashed rgba(90,255,140,.35)}
#flySw{right:calc(max(22px,env(safe-area-inset-right)) + 4px);bottom:calc(max(22px,env(safe-area-inset-bottom)) + 192px);width:48px;height:48px;background:rgba(30,30,40,.6);font-size:15px!important;position:fixed;z-index:15;border-radius:50%;border:2px solid rgba(255,255,255,.6);color:#fff;font-family:Bangers,sans-serif;touch-action:none}#flyAp{right:calc(max(22px,env(safe-area-inset-right)) + 4px);bottom:calc(max(22px,env(safe-area-inset-bottom)) + 136px);width:48px;height:48px;background:rgba(30,30,40,.6);font-size:16px!important}#flyAp.on{background:#3ddc84;color:#111}
#flyHud .ap{color:#3ddc84}
#flyFl,#flyMi{position:fixed;z-index:15;border-radius:50%;border:2px solid rgba(255,255,255,.6);color:#fff;font:400 20px Bangers,sans-serif;touch-action:none;width:52px;height:52px;background:rgba(30,30,40,.6);padding:0}#flyFl{right:calc(max(22px,env(safe-area-inset-right)) + 182px);bottom:calc(max(22px,env(safe-area-inset-bottom)) + 24px);width:56px;height:56px;font-size:24px;background:rgba(255,120,30,.55)}#flyFl small{position:absolute;right:-4px;top:-4px;background:#111;border:1px solid #fff;border-radius:9px;font:12px Oswald,sans-serif;padding:0 5px}#flyFl.warn{animation:flyFlW .35s infinite alternate}@keyframes flyFlW{to{background:#ff2a2a;transform:scale(1.15)}}#flyFl.off{opacity:.45}#flyMi{left:calc(max(22px,env(safe-area-inset-left)) + 162px);bottom:calc(max(22px,env(safe-area-inset-bottom)) + 18px);width:42px;height:42px;font-size:17px}#flyMi.on{background:rgba(127,208,255,.55)}
#flyMir{position:fixed;left:50%;top:calc(max(8px,env(safe-area-inset-top)) + 100px);width:min(30vw,300px);aspect-ratio:16/9;margin-left:calc(min(30vw,300px)/-2);border:2px solid rgba(255,255,255,.75);border-radius:10px;box-shadow:0 3px 14px rgba(0,0,0,.55);z-index:13;pointer-events:none;display:none}#flyMir b{position:absolute;left:50%;top:-1px;transform:translate(-50%,-100%);font:11px Oswald,sans-serif;letter-spacing:1px;color:#fff;background:rgba(0,0,0,.55);padding:0 6px;border-radius:4px 4px 0 0;white-space:nowrap}body.flying #flyMir.on{display:block}@media (pointer:coarse){#flyMir{width:min(28vw,190px);margin-left:calc(min(28vw,190px)/-2);top:calc(max(6px,env(safe-area-inset-top)) + 84px)}}
#flyMw{position:fixed;left:50%;top:40%;transform:translateX(-50%);z-index:14;pointer-events:none;display:none;font:400 26px Bangers,sans-serif;letter-spacing:2px;color:#fff;background:rgba(200,20,20,.75);padding:4px 16px;border-radius:8px;text-align:center;animation:flyFlW2 .3s infinite alternate}#flyMw small{display:block;font:13px Oswald,sans-serif;letter-spacing:.5px}@keyframes flyFlW2{to{opacity:.55}}body.flying #flyMw.on{display:block}
#flyFire,#flyW,#flyBo,#flyBr,#flyCam,#flyAp{position:fixed;z-index:15;border-radius:50%;border:2px solid rgba(255,255,255,.6);color:#fff;font:400 20px Bangers,sans-serif;touch-action:none}
#flyFire{right:max(22px,env(safe-area-inset-right));bottom:calc(max(22px,env(safe-area-inset-bottom)) + 30px);width:92px;height:92px;background:rgba(220,40,40,.6);font-size:26px}
#flyW{right:calc(max(22px,env(safe-area-inset-right)) + 110px);bottom:calc(max(22px,env(safe-area-inset-bottom)) + 96px);width:58px;height:58px;background:rgba(30,30,40,.6);padding:7px}#flyW svg{width:100%;height:100%;display:block;pointer-events:none;filter:drop-shadow(0 1px 2px rgba(0,0,0,.7))}
#flyBo{right:calc(max(22px,env(safe-area-inset-right)) + 106px);bottom:calc(max(22px,env(safe-area-inset-bottom)) + 22px);width:64px;height:64px;background:rgba(26,163,255,.55)}
#flyBr{right:calc(max(22px,env(safe-area-inset-right)) + 182px);bottom:calc(max(22px,env(safe-area-inset-bottom)) + 26px);width:52px;height:52px;background:rgba(30,30,40,.6)}
body.flying #kL,body.flying #kR,body.flying #kU,body.flying #kD,body.flying #kA,body.flying #kAt,body.flying #kF,body.flying #keyB,body.flying #apB,body.flying #apad,body.flying #wheel,body.flying #wpB,body.flying #djsub,body.flying #whg,body.flying #twHint,body.flying #spd,body.flying #wpnBar,body.flying #vsBtn{display:none!important}
`;document.head.appendChild(st)}
/* detailed projectile meshes (vertex-coloured, normalised: length 1 along +X, body radius 1) — models/fx/projectiles.glb */
function flyPrj(IM){if(FLY.pg||!window.TADD||!TADD.GLTFLoader)return;FLY.pg='load';new TADD.GLTFLoader().load('models/fx/projectiles.glb?v=1',g=>{const G={};g.scene.traverse(o=>{if(o.isMesh)G[o.name]=o.geometry});if(!G.rocket||!G.missile||!G.bomb||!G.grenade){FLY.pg='fail';return}const m=new THREE.MeshStandardMaterial({vertexColors:true,metalness:.45,roughness:.45});FLY.rb.geometry=G.rocket;FLY.rb.material=m;FLY.ob.geometry=G.grenade;FLY.ob.material=m;FLY.rm=IM(G.missile,m,160);FLY.obb=IM(G.bomb,m,200);FLY.rm.count=FLY.obb.count=0;FLY.pg=G},undefined,()=>{FLY.pg='fail'})}

// ---------- per-plane engine sound (synth) ----------
const FSND={sport:{o1:'sawtooth',w2:'sine',lfoA:.8},jet:{o1:'triangle',w2:'sine',lfoA:0},su7:{o1:'square',w2:'sine',lfoA:0},koncept:{o1:'sine',w2:'triangle',lfoA:.25},liner:{o1:'triangle',w2:'sine',lfoA:0}};
function flySndInit(){const c=Snd.ctx;if(!c)return null;if(FLY.sn)return FLY.sn;const N={},len=c.sampleRate*2,buf=c.createBuffer(1,len,c.sampleRate),d=buf.getChannelData(0);for(let i=0;i<len;i++)d[i]=Math.random()*2-1;
 N.og=c.createGain();N.og.gain.value=0;N.og.connect(Snd.sfx||Snd.master||c.destination);
 N.nz=c.createBufferSource();N.nz.buffer=buf;N.nz.loop=true;N.bp=c.createBiquadFilter();N.bp.type='bandpass';N.bg=c.createGain();N.nz.connect(N.bp);N.bp.connect(N.bg);N.bg.connect(N.og);
 N.lp=c.createBiquadFilter();N.lp.type='lowpass';N.rg=c.createGain();N.nz.connect(N.lp);N.lp.connect(N.rg);N.rg.connect(N.og);
 N.o1=c.createOscillator();N.f1=c.createBiquadFilter();N.f1.type='lowpass';N.g1=c.createGain();N.am=c.createGain();N.o1.connect(N.f1);N.f1.connect(N.am);N.am.connect(N.g1);N.g1.connect(N.og);
 N.lfo=c.createOscillator();N.la=c.createGain();N.lfo.connect(N.la);N.la.connect(N.am.gain);
 N.o2=c.createOscillator();N.g2=c.createGain();N.o2.connect(N.g2);N.g2.connect(N.og);
 [N.nz,N.o1,N.lfo,N.o2].forEach(o=>o.start());N.last=0;FLY.sn=N;
 setInterval(()=>{if(FLY.sn&&performance.now()-FLY.sn.last>250)FLY.sn.og.gain.setTargetAtTime(0,c.currentTime,.12)},200);return N}
function flySnd(p,dt){const N=flySndInit();if(!N||!p||!p.air)return;const c=Snd.ctx,t=c.currentTime,T=p.air,P=PLANES[T],F=FSND[T]||FSND.jet,s=clamp((p.spd-P.min)/(P.max-P.min),0,1),K=FLY.k||{},ab=!!(K.Space||K.ShiftLeft||K.ShiftRight||FLY.tboost),thr=ab?1:FLY.tbrake?0:.55,S=(a,v,k)=>a.setTargetAtTime(v,t,k||.08);
 N.last=performance.now();if(N.ty!==T){N.ty=T;N.o1.type=F.o1;N.o2.type=F.w2}
 let f1,lp1,g1,lf,la,f2,g2,bf,bq,bg,rf,rg;
 if(T==='sport'){f1=55+70*s+20*thr;lp1=700+900*s;g1=.16;lf=28+40*s;la=.8;f2=0;g2=0;bf=900;bq=.7;bg=.03+.04*s;rf=200;rg=.02}
 else if(T==='su7'){f1=95+30*s;lp1=420;g1=.035;lf=0;la=0;f2=1500+1800*s;g2=.009+.006*thr;bf=380+700*s;bq=.6;bg=.08+.06*s;rf=230;rg=.06+(ab?.2:0)}
 else if(T==='koncept'){f1=160+260*s+(ab?120:0);lp1=2400;g1=.09;lf=5+6*s;la=.25;f2=f1*1.505;g2=.04;bf=1800+1500*s;bq=1.2;bg=.02;rf=180;rg=ab?.08:.015}
 else if(T==='liner'){f1=60+20*s;lp1=300;g1=.02;lf=0;la=0;f2=1100+600*s;g2=.015;bf=600+400*s;bq=.5;bg=.09;rf=260;rg=.07}
 else{f1=70;lp1=300;g1=.03;lf=0;la=0;f2=2200+2600*s;g2=.012+.012*thr;bf=500+900*s;bq=.6;bg=.07+.06*s;rf=250;rg=.04+(ab?.16:0)}
 S(N.o1.frequency,f1);S(N.f1.frequency,lp1);S(N.g1.gain,g1);S(N.lfo.frequency,lf||1);S(N.la.gain,la);N.am.gain.value=la?1-la*.5:1;S(N.o2.frequency,f2||1);S(N.g2.gain,g2);S(N.bp.frequency,bf);N.bp.Q.value=bq;S(N.bg.gain,bg);S(N.lp.frequency,rf);S(N.rg.gain,rg);
 S(N.og.gain,SAVE.mute?0:.6,.25)}

// ---------- flares (klamné cíle) ----------
function flyFlUI(){const b=$('flyFl');if(!b)return;b.querySelector('small').textContent=FLY.flc;b.classList.toggle('off',FLY.flc<=0)}
function flyFlare(){const w=G.world,p=w&&w.player;if(!FLY.on||!p||!p.air)return;if(FLY.flc<=0||FLY.flcd>0){if(FLY.flc<=0&&typeof toast==='function')toast('🎆 Klamné cíle se dobíjí…');return}
 FLY.flc--;FLY.flcd=.7;flyFlUI();const P=PLANES[p.air],ca=Math.cos(p.a),sa=Math.sin(p.a),vx=p.vx||ca*p.spd,vy=p.vy||sa*p.spd;
 for(let i=0;i<8;i++){const sd=i%2?1:-1,o=rr(60,220);FLY.fls.push({flare:1,x:p.x-ca*P.len*.35,y:p.y-sa*P.len*.35,z:p.z-4,vx:vx*.35-sa*sd*o+rr(-30,30),vy:vy*.35+ca*sd*o+rr(-30,30),vz:-rr(10,90)+i*6,t:-i*.05,max:3.4})}
 Snd.pb&&Snd.pb('blowoff',.5,1.6);if(typeof floatMsg==='function'&&FLY.mw>0)floatMsg('🎆 KLAMNÉ CÍLE!',1)}
function flyWarnUI(){let e=$('flyMw');if(!e){e=document.createElement('div');e.id='flyMw';e.innerHTML='⚠ RAKETA ZA TEBOU!<small>odpal klamné cíle 🎆 (Z)</small>';document.body.appendChild(e)}const on=FLY.on&&FLY.mw>0;e.classList.toggle('on',on);const b=$('flyFl');if(b)b.classList.toggle('warn',on&&FLY.flc>0);
 if(on){FLY.mwb=(FLY.mwb||0)-1;if(FLY.mwb<=0){FLY.mwb=14;Snd.click&&Snd.click()}}}
// ---------- rear-view mirror (zpětné zrcátko) ----------
function flyMirT(){FLY.mir=!FLY.mir;try{localStorage.flyMir=FLY.mir?'1':'0'}catch(e){}const b=$('flyMi');if(b)b.classList.toggle('on',FLY.mir);toast&&toast(FLY.mir?'🪞 Zpětný pohled ZAP (U)':'🪞 Zpětný pohled VYP (U)')}
function flyMirror(R){let el=$('flyMir');if(!el){el=document.createElement('div');el.id='flyMir';el.innerHTML='<b>ZPĚTNÝ POHLED</b>';document.body.appendChild(el)}
 flyWarnUI();const w=G.world,p=w&&w.player,on=false;el.classList.toggle('on',!!on);if(!on)return;
 const T3=THREE,r=R.renderer,M=FLY.mr||(FLY.mr={});const tw=isTouch?256:400,th=Math.round(tw*9/16);
 if(!M.rt){M.rt=new T3.WebGLRenderTarget(tw,th,{samples:0});M.rt.texture.colorSpace=T3.LinearSRGBColorSpace;M.cam=new T3.PerspectiveCamera(64,16/9,3,9000);M.sc=new T3.Scene();M.oc=new T3.OrthographicCamera(-1,1,1,-1,0,1);M.q=new T3.Mesh(new T3.PlaneGeometry(2,2),new T3.MeshBasicMaterial({map:M.rt.texture,depthTest:false,depthWrite:false}));M.sc.add(M.q);M.f=0}
 M.f++;if(M.f%(isTouch?3:2)===1||!M.ok){const P=PLANES[p.air],L=P.len,f=flyFwd(p),C=M.cam;C.position.set(p.x-f.x*L*.62,p.z+L*.12,p.y-f.y*L*.62);C.lookAt(p.x-f.x*L*9,p.z-L*3.2,p.y-f.y*L*9);C.far=R.cam.far;C.updateMatrixWorld();
  const vis=FLY.mesh&&FLY.mesh.visible;if(FLY.mesh)FLY.mesh.visible=false;const ck=FLY.ck&&FLY.ck[p.air],ckv=ck&&ck.isObject3D&&ck.visible;if(ckv)ck.visible=false;
  const old=r.getRenderTarget();r.setRenderTarget(M.rt);r.clear();r.render(R.scene,C);r.setRenderTarget(old);if(FLY.mesh)FLY.mesh.visible=vis;if(ckv)ck.visible=true;M.ok=1}
 const bb=el.getBoundingClientRect(),ac=r.autoClear;r.autoClear=false;r.setScissorTest(true);r.setScissor(bb.left,VH-bb.bottom,bb.width,bb.height);r.setViewport(bb.left,VH-bb.bottom,bb.width,bb.height);r.render(M.sc,M.oc);r.setScissorTest(false);r.setViewport(0,0,VW,VH);r.autoClear=ac}

/* Start straight in a plane: "HRÁT V LETADLE" before a hero is picked used to drop the player into a car after the hero screen. */
{const _sr=window.startRoam;if(typeof _sr==="function")window.startRoam=function(){const r=_sr.apply(this,arguments);if(window.__flyAfter){window.__flyAfter=0;{let n=0;const t=setInterval(()=>{try{if(++n>40||FLY.on){clearInterval(t);return}if(G.mode==="roam"&&G.world&&G.world.player){clearInterval(t);const o=flyOwned();flyStart(o.includes(SAVE.plane)?SAVE.plane:o[0]||"sport")}}catch(e){clearInterval(t);console.warn("fly start",e)}},250)}}return r}}
