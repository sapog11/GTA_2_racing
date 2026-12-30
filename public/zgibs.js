/* ---------- ZOMBÍCI NA KUSY: pod autem a výbuchem se trhají nohy, ruce, hlava nebo celé tělo (hniloba a bláto, žádná krev) ----------
   Tělo se řeže přímo v okamžité póze: zbytek zůstává kostra s menším indexem, kusy se „zapečou“ do obyčejné sítě a létají samy. */
Object.assign(ZM,{gibs:[],
 // díly: 0 trup, 1 hlava, 2/3 ruce, 4/5 stehna, 6 pánev, 7/8 lýtka
 PB:[[/^head/,1],[/^(upper_arm|forearm|hand|index|middle|pinky|ring|thumb).*L$/,2],[/^(upper_arm|forearm|hand|index|middle|pinky|ring|thumb).*R$/,3],[/^thigh.*L$/,4],[/^thigh.*R$/,5],[/^(shin|foot|toe).*L$/,7],[/^(shin|foot|toe).*R$/,8],[/^(pelvis|root)/,6]],
 // co se dá utrhnout: [díly, kloub]
 CUT:{head:[[1],/^head$/],armL:[[2],/^upper_arm.?L$/],armR:[[3],/^upper_arm.?R$/],legL:[[4,7],/^thigh.?L$/],legR:[[5,8],/^thigh.?R$/],kneeL:[[7],/^shin.?L$/],kneeR:[[8],/^shin.?R$/],low:[[4,5,6,7,8],/^spine$/]},
 gprep(sk){const G=sk.geometry,U=G.userData;if(U.gib)return U.gib;const B=sk.skeleton.bones,bp=B.map(b=>{for(const[r,k]of this.PB)if(r.test(b.name))return k;return 0}),I=G.index,SI=G.attributes.skinIndex,SW=G.attributes.skinWeight,n=SI.count,vb=new Uint8Array(n);
  for(let i=0;i<n;i++){let m=-1;for(let c=0;c<4;c++){const w=SW.getComponent(i,c);if(w>m){m=w;vb[i]=SI.getComponent(i,c)}}}
  const T=I.count/3,tp=new Uint8Array(T),ix=I.array;for(let t=0;t<T;t++){const a=bp[vb[ix[t*3]]],b=bp[vb[ix[t*3+1]]],c=bp[vb[ix[t*3+2]]];tp[t]=b===c?b:a}
  return U.gib={vb,tp,bp,ix,sub:{},cut:{}}},
 // zbytek těla bez dílů v masce: sdílí vrcholy, má jen jiný index
 gsub(G,Q,mask){let s=Q.sub[mask];if(s)return s;const o=[];for(let t=0;t<Q.tp.length;t++)if(!(mask>>Q.tp[t]&1))o.push(Q.ix[t*3],Q.ix[t*3+1],Q.ix[t*3+2]);s=new THREE.BufferGeometry();for(const k in G.attributes)s.setAttribute(k,G.attributes[k]);s.setIndex(new THREE.BufferAttribute(new Q.ix.constructor(o),1));s.boundingSphere=new THREE.Sphere(new THREE.Vector3(0,1,0),3);s.boundingBox=G.boundingBox;return Q.sub[mask]=s},
 // místo řezu: střed a poloměr v klidové póze + seznam vrcholů kusu
 gcut(sk,Q,name){let c=Q.cut[name];if(c)return c;const[P,re]=this.CUT[name];let m=0;for(const p of P)m|=1<<p;const bone=sk.skeleton.bones.findIndex(b=>re.test(b.name));if(bone<0)return null;const n=Q.vb.length,map=new Int32Array(n).fill(-1),vs=[],ix=[],A=sk.geometry.attributes.position,ring=[];
  for(let t=0;t<Q.tp.length;t++){if(!(m>>Q.tp[t]&1))continue;let mix=0;for(let k=0;k<3;k++){const v=Q.ix[t*3+k];if(map[v]<0){map[v]=vs.length;vs.push(v)}ix.push(map[v]);if(!(m>>Q.bp[Q.vb[v]]&1))mix=1}if(mix)for(let k=0;k<3;k++)ring.push(Q.ix[t*3+k])}
  if(ix.length<30)return Q.cut[name]=null;const C=new THREE.Vector3(),q=new THREE.Vector3();for(const v of ring)C.add(q.fromBufferAttribute(A,v));C.divideScalar(ring.length||1);let r=0;for(const v of ring)r+=q.fromBufferAttribute(A,v).distanceTo(C);r/=ring.length||1;
  return Q.cut[name]={mask:m,bone,vs,ix,C,r}},
 // pahýl: roztrhaná hnilá tkáň a kus kosti
 stump(){if(this.stG)return;const g=new THREE.IcosahedronGeometry(1,2),P=g.attributes.position,co=[],c=new THREE.Color(),h=(x,y,z)=>{const s=Math.sin(x*12.9+y*78.2+z*37.7)*43758.5;return s-Math.floor(s)};
  for(let i=0;i<P.count;i++){const x=P.getX(i),y=P.getY(i),z=P.getZ(i),k=h(Math.round(x*50),Math.round(y*50),Math.round(z*50)),f=.8+.5*k;P.setXYZ(i,x*f,y*.62*f,z*f);c.set(k>.8?0x56601f:k>.45?0x3b2a18:0x1d150d);co.push(c.r,c.g,c.b)}g.setAttribute('color',new THREE.Float32BufferAttribute(co,3));g.deleteAttribute('uv');{const N=g.attributes.normal,v=new THREE.Vector3();for(let i=0;i<P.count;i++){v.fromBufferAttribute(P,i).normalize();N.setXYZ(i,v.x,v.y,v.z)}}
  const b=new THREE.CylinderGeometry(.24,.2,2.5,7,1).toNonIndexed(),bc=[];c.set(0xb9ad88);for(let i=0;i<b.attributes.position.count;i++)bc.push(c.r,c.g,c.b);b.setAttribute('color',new THREE.Float32BufferAttribute(bc,3));b.deleteAttribute('uv');
  this.stG=TADD.mergeGeometries([g.index?g.toNonIndexed():g,b]);this.stM=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.42})},
 gmat(m){return m.userData.st||(m.userData.st=(()=>{const q=m.clone();if(m._zs){const c=m.color.clone();ZM.zskin(q);q.color.copy(c)}q.userData={};q.side=THREE.DoubleSide;return q})())},
 // zapéct kus v aktuální póze do světa
 bake(sk,Q,c){const S=sk.skeleton,G=sk.geometry,A=G.attributes,N=c.vs.length,pos=new Float32Array(N*3),nor=new Float32Array(N*3),uv=new Float32Array(N*2),M=[],v=new THREE.Vector3(),w=new THREE.Vector3(),pre=new THREE.Matrix4().multiplyMatrices(sk.matrixWorld,sk.bindMatrixInverse),mt=b=>M[b]||(M[b]=new THREE.Matrix4().fromArray(S.boneMatrices,b*16).premultiply(pre).multiply(sk.bindMatrix));
  const ce=new THREE.Vector3();for(let i=0;i<N;i++){const k=c.vs[i];w.set(0,0,0);let sw=0;for(let j=0;j<4;j++){const a=A.skinWeight.getComponent(k,j);if(a<=0)continue;sw+=a;v.fromBufferAttribute(A.position,k).applyMatrix4(mt(A.skinIndex.getComponent(k,j)));w.addScaledVector(v,a)}w.divideScalar(sw||1);w.toArray(pos,i*3);ce.add(w);
   const e=mt(Q.vb[k]).elements,x=A.normal.getX(k),y=A.normal.getY(k),z=A.normal.getZ(k);v.set(e[0]*x+e[4]*y+e[8]*z,e[1]*x+e[5]*y+e[9]*z,e[2]*x+e[6]*y+e[10]*z).normalize().toArray(nor,i*3);if(A.uv){uv[i*2]=A.uv.getX(k);uv[i*2+1]=A.uv.getY(k)}}
  ce.divideScalar(N);const mn=[1e9,1e9,1e9],mx=[-1e9,-1e9,-1e9];for(let i=0;i<N;i++)for(let a=0;a<3;a++){const q=pos[i*3+a]-=a?a>1?ce.z:ce.y:ce.x;if(q<mn[a])mn[a]=q;if(q>mx[a])mx[a]=q}
  /* nejdelší osa kusu: od místa řezu k těžišti */const j=c.C.clone().applyMatrix4(mt(c.bone)).sub(ce),g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(pos,3));g.setAttribute('normal',new THREE.BufferAttribute(nor,3));g.setAttribute('uv',new THREE.BufferAttribute(uv,2));g.setIndex(c.ix);const s=[0,1,2].map(a=>mx[a]-mn[a]).sort((a,b)=>a-b);g.boundingSphere=new THREE.Sphere(new THREE.Vector3(),s[2]);
  return{g,ce,j,ax:j.lengthSq()>.01?j.clone().normalize():new THREE.Vector3(0,1,0),th:Math.max(.5,s[0]*.36),bm:mt(c.bone)}},
 // utrhnout: d = mrtvola, L = názvy řezů, f(jméno) -> rychlost kusu
 tear(d,L,f){let sk=null;d.U.body.traverse(o=>{if(o.isSkinnedMesh)sk=o});if(!sk||d.torn)return 0;d.torn=1;this.stump();const G=sk.geometry,Q=this.gprep(sk),W=G.userData;d.g.updateMatrixWorld(true);sk.skeleton.update();let mask=0,n=0;const kM=sk.matrixWorld.getMaxScaleOnAxis(),mat=this.gmat(sk.material),bones=sk.skeleton.bones;
  for(const nm of L){const c=this.gcut(sk,Q,nm);if(!c||mask&c.mask)continue;mask|=c.mask;const b=this.bake(sk,Q,c),m=new THREE.Mesh(b.g,mat),v=f(nm),bn=bones[c.bone],q=new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().extractRotation(bn.matrixWorld)),bs=bn.getWorldScale(new THREE.Vector3()).x||1,r=c.r*kM*.74;
   m.castShadow=!isTouch;const s1=new THREE.Mesh(this.stG,this.stM);s1.position.copy(b.j);s1.quaternion.copy(q);s1.scale.setScalar(r);m.add(s1);
   const s2=new THREE.Mesh(this.stG,this.stM);s2.position.copy(bn.worldToLocal(b.j.clone().add(b.ce)));s2.scale.setScalar(r/bs);s2.frustumCulled=false;bn.add(s2);
   m.position.copy(b.ce);R3.scene.add(m);this.gibs.push({m,g:b.g,ax:b.ax,th:b.th,vx:v[0],vy:v[1],vh:v[2],wx:rr(-1,1),wy:rr(-1,1),wz:rr(-1,1),w:v[3]||rr(5,13),t:0,dr:0});n++}
  if(mask)sk.geometry=this.gsub(G,Q,mask);const mx=isTouch?14:44;while(this.gibs.length>mx)this.gdrop(this.gibs.shift());return n},
 gdrop(q){R3.scene.remove(q.m);q.g.dispose();if(q.pud)R3.scene.remove(q.pud)},
 gibTick(dt){const L=this.gibs,T=this.gt||(this.gt={v:new THREE.Vector3(),u:new THREE.Vector3(),q:new THREE.Quaternion()}),p=G.world&&G.world.player;for(let i=L.length-1;i>=0;i--){const q=L[i],P=q.m.position;q.t+=dt;if(q.t>24){P.y-=dt*4;if(q.pud){R3.scene.remove(q.pud);q.pud=null}if(q.t>27){this.gdrop(q);L.splice(i,1)}continue}
   /* auto kus znovu odkopne */if(q.still){if(p&&q.t>(q.kt||0)&&Math.abs(P.x-p.x)<40&&Math.abs(P.z-p.y)<40){const v=Math.hypot(p.vx,p.vy);if(v>90&&this.edge({x:P.x,y:P.z},p)<1){q.kt=q.t+1;q.still=0;q.vx=p.vx*rr(.4,.8)+rr(-40,40);q.vy=p.vy*rr(.4,.8)+rr(-40,40);q.vh=rr(30,90);q.w=rr(6,12);this.mud(P.x,P.z,3,1)}}if(q.still)continue}
   P.x+=q.vx*dt;P.z+=q.vy*dt;P.y+=q.vh*dt;q.vh-=520*dt;const fl=.9+q.th;if(P.y>fl){T.v.set(q.wx,q.wy,q.wz).normalize();q.m.quaternion.premultiply(T.q.setFromAxisAngle(T.v,q.w*dt));if((q.dr+=dt)>.09&&q.t<.8){q.dr=0;this.mud(P.x,P.z,1,1)}continue}
   P.y=fl;if(q.vh<-90){q.vh*=-.3;q.w*=.6;if(!q.hit){q.hit=1;this.mud(P.x,P.z,3,1);this.say('fall',P.x,P.z,.35)}}else q.vh=0;const f=Math.max(0,1-dt*5);q.vx*=f;q.vy*=f;
   /* dole se kus položí nadélku */T.v.copy(q.ax).applyQuaternion(q.m.quaternion);T.u.set(T.v.x,0,T.v.z);if(T.u.lengthSq()<.001)T.u.set(1,0,0);T.u.normalize();T.q.setFromUnitVectors(T.v,T.u);const id=this.gid||(this.gid=new THREE.Quaternion());q.m.quaternion.premultiply(T.q.slerp(id,1-Math.min(1,dt*9)));if(q.vh===0&&Math.hypot(q.vx,q.vy)<4&&Math.abs(T.v.y)<.06)q.still=1}},
 /* mrtvé tělo povolí: paže, předloktí, stehna a lýtka klesnou k zemi místo ztuhlé pózy */
 limp(d,dt){const K=this.lk||(this.lk={a:new THREE.Vector3(),b:new THREE.Vector3(),q:new THREE.Quaternion(),p:new THREE.Quaternion(),i:new THREE.Quaternion()});if(!d.lb){d.lb=[];const o={};d.U.body.traverse(b=>{if(b.isBone)o[b.name.replace(/[^a-z0-9_]/gi,'')]=b});for(const s of['L','R'])for(const[n,c,r]of[['upper_arm','forearm',.05],['forearm','hand',.035],['thigh','shin',.08],['shin','foot',.05]])if(o[n+s]&&o[c+s])d.lb.push([o[n+s],o[c+s],r,s==='L'?1:-1])}
  d.g.updateMatrixWorld(true);const fl=d.g.position.y,k=Math.min(1,dt*7);for(const[b,c,r,sd]of d.lb){b.updateWorldMatrix(true,false);c.updateWorldMatrix(false,false);K.a.setFromMatrixPosition(b.matrixWorld);K.b.setFromMatrixPosition(c.matrixWorld).sub(K.a);const l=K.b.length();if(l<.01)continue;K.b.divideScalar(l);let hx=K.b.x,hz=K.b.z,h=Math.hypot(hx,hz);if(h<.25){/* končetina kolmo nahoru: spadne do strany od těla */const e=d.g.matrixWorld.elements;hx+=e[8]*sd*.5;hz+=e[10]*sd*.5;h=Math.hypot(hx,hz)||1}
   const y=clamp((fl+r*d.U.k-K.a.y)/l,-.95,.35),f=Math.sqrt(1-y*y)/h;K.a.set(hx*f,y,hz*f);K.q.setFromUnitVectors(K.b,K.a);K.i.identity().slerp(K.q,k);b.parent.getWorldQuaternion(K.p);b.quaternion.premultiply(K.p).premultiply(K.i).premultiply(K.p.invert());b.updateMatrixWorld(true)}},
 // co se utrhne při přejetí / výbuchu
 rip(d,z,how,v,c){if(z.boss||z.king)return;const cr=d.U.n==='crawler',s=clamp((v-110)/230,0,1),f=Math.random(),sd=Math.random()<.5?'L':'R',od=sd==='L'?'R':'L';let L;
  if(how==='boom'){L=f<.5?['head','armL','armR','legL','legR']:f<.8?['low','arm'+sd]:['leg'+sd,'arm'+od]}
  else if(how==='ram'){if(v<100)return;
   if(z.heavy)L=f<.6?['arm'+sd]:f<.8?['arm'+sd,'head']:null;
   else if(cr)L=f<.35+.3*s?['low','arm'+sd]:f<.8?['arm'+sd]:['head','arm'+sd];
   else L=f<.05+.2*s?['head','armL','armR','legL','legR']:f<.28+.25*s?['low']:f<.62+.12*s?(Math.random()<.5?['legL','legR']:['kneeL','kneeR']):f<.9?['leg'+sd,Math.random()<.5?'arm'+od:'knee'+od]:['knee'+sd]}
  if(!L)return;const boom=how==='boom',C=boom?0:Math.cos(c.a)*(d.dir||1),S=boom?0:Math.sin(c.a)*(d.dir||1),a0=Math.atan2(d.vy||0,d.vx||0);
  const n=this.tear(d,L,nm=>{if(boom){const a=a0+rr(-1.3,1.3),q=rr(90,260);return[Math.cos(a)*q,Math.sin(a)*q,rr(120,260)]}const k=nm==='head'?rr(.9,1.2):nm==='low'?rr(.55,.9):rr(.6,1.1),l=rr(-.32,.32)*v+(nm.endsWith('L')?-1:nm.endsWith('R')?1:0)*25,h=nm==='head'?rr(130,210):nm[0]==='a'?rr(90,190):nm==='low'?rr(45,90):rr(40,130);return[C*v*k-S*l,S*v*k+C*l,h]});
  if(n){this.mud(z.x,z.y,isTouch?10:20,(z.scl||1)*1.5);if(Snd.pb)Snd.pb('z_claw1',.5,rr(.6,.75));this.slInit();const q=this.gibs[this.gibs.length-1];if(q&&!q.pud&&n>0){const u=q.pud=this.plane(this.pm,Math.floor(Math.random()*4)),r=rr(9,14)*(z.scl||1);u.position.set(z.x,1.02,z.y);u.rotation.y=Math.random()*6;u.scale.set(r,1,r)}
   /* beznohé tělo nespadne jako prkno: hned se láme přes kapotu */if(!d.car&&!cr)d.w+=2.2}}});
{const die=ZM.die,clr=ZM.clear,cor=ZM.corpses,msh=ZM.mesh;
 ZM.die=function(z,how){const g=R3.peds.get(z);die.call(this,z,how);const d=this.dead[this.dead.length-1];if(!d||d.g!==g)return;const p=G.world.player;try{this.rip(d,z,how,Math.hypot(p.vx||0,p.vy||0),p)}catch(e){console.warn('rip',e)}};
 ZM.clear=function(){clr.call(this);for(const q of this.gibs)this.gdrop(q);this.gibs.length=0};
 /* ležící mrtvola pod koly se roztrhne také */
 ZM.corpses=function(dt){cor.call(this,dt);this.gibTick(dt);for(const d of this.dead){if(d.car||d.t<.3||d.h>1||(d.lt||0)>1.3)continue;if(Math.abs(d.r)<d.T*.75)continue;d.lt=(d.lt||0)+dt;this.limp(d,dt)}const p=G.world&&G.world.player;if(!p)return;const v=Math.hypot(p.vx,p.vy);if(v<130)return;for(const d of this.dead){if(!d.still||d.torn||d.t>24)continue;const a=-d.g.rotation.y,o=-Math.sign(Math.sin(d.r))*6*d.sc,x=d.x+Math.cos(a)*o,y=d.y+Math.sin(a)*o;if(Math.abs(x-p.x)>40||Math.abs(y-p.y)>40||this.edge({x,y},p)>1)continue;this.rip(d,{x,y,scl:d.sc},'ram',v,p);if(!d.torn)d.torn=1;shake(2);break}};
 /* řezy a shader připravit předem, ať první přejetí neškubne */
 ZM.mesh=function(R,p){const g=msh.call(this,R,p);if(g){const M=g.userData.M;if(!M.gp){M.gp=1;setTimeout(()=>{try{let sk=null;M.sc.traverse(o=>{if(o.isSkinnedMesh)sk=o});if(!sk)return;this.stump();const Q=this.gprep(sk);for(const n in this.CUT)this.gcut(sk,Q,n);const o=new THREE.Group(),t=new THREE.BufferGeometry();for(const k of['position','normal','uv'])t.setAttribute(k,sk.geometry.attributes[k]);t.setIndex([0,1,2]);const m=new THREE.Mesh(t,this.gmat(sk.material));m.castShadow=true;o.add(m,new THREE.Mesh(this.stG,this.stM));R.precomp(o)}catch(e){console.warn('gib',e)}},200)}}return g}}
/* nové věci za jízdy: nejdřív se na pozadí přeloží shader, teprve pak se objeví ve scéně – žádné cuknutí */
{const tk=ZM.tick;ZM.tick=function(R,w,dt){const S=R.scene;if(!S.userData.dfr){S.userData.dfr=1;const add=S.add,rem=S.remove,W=new Map(),seen=new Set(),key=(o,m)=>m.uuid+(o.isSkinnedMesh?'s':o.isInstancedMesh?'i'+!!o.instanceColor:'');
  S.traverse(o=>{if(o.material)for(const m of[].concat(o.material))seen.add(key(o,m))});
  S.add=function(...L){for(const o of L){if(W.has(o))continue;let nw=0;if(o.isObject3D&&!o.isLight&&o.parent!==S)o.traverse(q=>{if(q.isLight)nw=-1e9;if(q.material)for(const m of[].concat(q.material)){const k=key(q,m);if(!seen.has(k)){seen.add(k);nw++}}});
    if(nw>0&&G.zombie&&!(typeof LDR!=='undefined'&&LDR.on)){const p=R.precomp(o);if(p){const go=()=>{if(W.get(o)!==go)return;W.delete(o);add.call(S,o)};W.set(o,go);p.then(go,go);setTimeout(go,1500);continue}}add.call(S,o)}return S};
  S.remove=function(...L){for(const o of L)W.delete(o);return rem.apply(S,L)}}
 return tk.call(this,R,w,dt)}}
/* Hladká jízda: věc s novým materiálem se kreslí, až když je shader přeložený a textury v grafické kartě. Do té doby se vynechá a hra nečeká. */
const GATE={W:new WeakMap(),Q:[],on:false,skip:0,
 v:o=>(o.isSkinnedMesh?1:0)|(o.isInstancedMesh?2:0)|(o.instanceColor?4:0)|(o.receiveShadow?8:0),
 init(R){if(this.R)return;this.R=R;const r=R.renderer,d=r.renderBufferDirect,W=this.W,me=this;if(!d||!r.compileAsync)return;
  r.renderBufferDirect=function(cam,sc,g,m,o,gr){if(me.on&&cam===R.cam&&!m.isShaderMaterial&&!m.isMeshDepthMaterial&&!m.isMeshNormalMaterial&&o.isMesh){let s=W.get(m);const k=me.v(o);if(!s)W.set(m,s={});const q=s[k];if(q!==1){if(q===undefined){s[k]=0;me.Q.push({m,o,s,k,st:0,t:performance.now()})}me.skip++;return}}else if(!me.on&&cam===R.cam&&o.isMesh){let s=W.get(m);if(!s)W.set(m,s={});s[me.v(o)]=1}
   return d.call(this,cam,sc,g,m,o,gr)}},
 tick(R){this.init(R);this.on=(!!G.zombie||G.mode==='roam'||G.mode==='race')&&!(typeof LDR!=='undefined'&&LDR.on);const Q=this.Q;if(!Q.length)return;const now=performance.now(),r=R.renderer;if(!this.on){for(const q of Q)q.s[q.k]=undefined;Q.length=0;return}
  const L=[];for(const q of Q)if(!q.st&&L.length<3){q.st=1;L.push(q)}
  if(L.length)R.precomp({traverse:f=>{for(const q of L)f(q.o.material===q.m?q.o:Object.assign(Object.create(q.o),{material:q.m}))},traverseVisible(){}});
  let tx=0;for(let i=0;i<Q.length;i++){const q=Q[i];if(q.st!==1)continue;let ok=now-q.t>2500;if(!ok){const p=r.properties.get(q.m).currentProgram;ok=!p||!p.isReady||p.isReady();if(ok){if(!q.T){q.T=[];for(const k of['map','normalMap','emissiveMap','roughnessMap','metalnessMap','aoMap','alphaMap','lightMap'])if(q.m[k]&&q.m[k].image&&!r.properties.get(q.m[k]).__webglTexture)q.T.push(q.m[k])}
     if(q.T.length){ok=false;if(!tx){tx=1;try{r.initTexture(q.T.shift())}catch(e){}ok=!q.T.length}}}}
   if(ok){q.s[q.k]=1;Q.splice(i--,1)}}}};
{const tk=ZM.tick;ZM.tick=function(R,w,dt){try{GATE.tick(R)}catch(e){console.warn('gate',e)}return tk.call(this,R,w,dt)}}
/* pohled shora: světlo přímo nad hlavou zombíky přepalovalo do běla, proto tmavší a sytější barva */
{const tk=ZM.tick;let last=null;ZM.tick=function(R,w,dt){const n=Object.keys(this.M).length,vn=Object.values(this.M).reduce((a,m)=>a+(m.vs?Object.keys(m.vs).length:0),0),key=R.camMode+'|'+R.tod+'|'+n+'|'+vn;if(key!==last){last=key;const top=R.camMode==='top'&&R.tod==='night',k=top?.85:1;for(const M of Object.values(this.M))for(const m of Object.values(M.vs||{})){const c=m.userData.c0||(m.userData.c0=m.color.toArray());m.color.setRGB(c[0]*k*(top?1.06:1),c[1]*k,c[2]*k*(top?.86:1));const st=m.userData.st;if(st&&st.color)st.color.copy(m.color)}}return tk.call(this,R,w,dt)}}
