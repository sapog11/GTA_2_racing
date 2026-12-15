/* Zvířata ve městě: psi (s páníčky na vodítku i toulaví), kočky a holubi.
   Vlastní systém mimo w.peds – nezasahuje do chodců, zombie ani míření. Zvířata se nikdy nezraní: před autem uskočí / uletí.
   Vypnutí: SAVE.animals=false. Volá se z index.html (ANI.update) a r3.js (ANI.render). */
const ANI={list:[],spT:0,sndT:0,geo:null,mats:{},leash:null,
 on(w){return !!(w&&w.player&&G.mode==='roam'&&!G.zombie&&!G.vs&&SAVE.animals!==false&&typeof R3!=='undefined'&&R3.ok&&typeof THREE!=='undefined')},
 max(){return(typeof isTouch!=='undefined'&&isTouch)?5:9},
 free(x,y){return isWalk(tileAt(Math.floor(x/T),Math.floor(y/T)))&&!carAt(x,y,3)},
 // --- zvuk (syntéza, tlumení podle vzdálenosti) ---
 snd(kind,x,y,w){const S=typeof Snd!=='undefined'?Snd:null;if(!S||!S.ctx||!S.sfx||SAVE.mute)return;const P=w.player||w.cam;const d=Math.hypot(x-P.x,y-P.y),g=Math.max(0,1-d/520);if(g<.05)return;if(w.t-this.sndT<.9)return;this.sndT=w.t;
  const c=S.ctx,t0=c.currentTime,o=c.createOscillator(),gn=c.createGain(),bp=c.createBiquadFilter();o.connect(bp);bp.connect(gn);gn.connect(S.sfx);
  if(kind==='bark'){o.type='sawtooth';bp.type='bandpass';bp.frequency.value=900;bp.Q.value=1.4;const f=300+Math.random()*120;o.frequency.setValueAtTime(f*1.5,t0);o.frequency.exponentialRampToValueAtTime(f*.7,t0+.13);gn.gain.setValueAtTime(0,t0);gn.gain.linearRampToValueAtTime(.32*g,t0+.015);gn.gain.exponentialRampToValueAtTime(.001,t0+.16);o.start(t0);o.stop(t0+.2);if(Math.random()<.5){const o2=c.createOscillator(),g2=c.createGain();o2.type='sawtooth';o2.connect(bp);const t1=t0+.22;o2.frequency.setValueAtTime(f*1.4,t1);o2.frequency.exponentialRampToValueAtTime(f*.7,t1+.12);bp.connect(g2);g2.connect(S.sfx);g2.gain.setValueAtTime(0,t1);g2.gain.linearRampToValueAtTime(.28*g,t1+.015);g2.gain.exponentialRampToValueAtTime(.001,t1+.15);o2.start(t1);o2.stop(t1+.2)}}
  else if(kind==='meow'){o.type='triangle';bp.type='bandpass';bp.frequency.value=1500;bp.Q.value=2;o.frequency.setValueAtTime(520,t0);o.frequency.linearRampToValueAtTime(900,t0+.18);o.frequency.linearRampToValueAtTime(560,t0+.5);gn.gain.setValueAtTime(0,t0);gn.gain.linearRampToValueAtTime(.2*g,t0+.06);gn.gain.linearRampToValueAtTime(.001,t0+.55);o.start(t0);o.stop(t0+.6)}
  else{o.type='sine';bp.type='lowpass';bp.frequency.value=700;o.frequency.setValueAtTime(300,t0);o.frequency.linearRampToValueAtTime(230,t0+.25);gn.gain.setValueAtTime(0,t0);gn.gain.linearRampToValueAtTime(.14*g,t0+.05);gn.gain.linearRampToValueAtTime(.001,t0+.3);o.start(t0);o.stop(t0+.35)}},
 // --- spawn ---
 spawn(w){const q=randWalkTile(w,380,900);if(!q)return;const k=Math.random();
  if(k<.32){const o=makePed('walker',q.x,q.y);o.run=0;w.peds.push(o);this.list.push({k:'dog',x:q.x-8,y:q.y,a:0,sp:0,st:'walk',t:0,owner:o,side:Math.random()<.5?-1:1,col:Math.floor(Math.random()*5),ph:Math.random()*6,barkT:4+Math.random()*12,sz:.85+Math.random()*.4})}
  else if(k<.47)this.list.push({k:'dog',x:q.x,y:q.y,a:Math.random()*6.28,sp:0,st:'idle',t:1+Math.random()*3,owner:null,col:Math.floor(Math.random()*5),ph:Math.random()*6,barkT:6+Math.random()*20,sz:.8+Math.random()*.4});
  else if(k<.72)this.list.push({k:'cat',x:q.x,y:q.y,a:Math.random()*6.28,sp:0,st:'sit',t:2+Math.random()*6,col:Math.floor(Math.random()*4),ph:Math.random()*6,barkT:8+Math.random()*25,sz:.9+Math.random()*.2});
  else{const n=3+Math.floor(Math.random()*3);for(let i=0;i<n;i++){const x=q.x+(Math.random()-.5)*22,y=q.y+(Math.random()-.5)*22;if(this.free(x,y))this.list.push({k:'bird',x,y,a:Math.random()*6.28,sp:0,st:'peck',t:Math.random()*2,z:0,col:Math.floor(Math.random()*3),ph:Math.random()*6,barkT:15+Math.random()*30,sz:1})}}},
 drop(a){if(a.g&&a.g.parent)a.g.parent.remove(a.g);if(a.l&&a.l.parent)a.l.parent.remove(a.l);a.g=a.l=null},
 pick(a,w){for(let i=0;i<8;i++){const ang=Math.random()*6.28,d=40+Math.random()*90,x=a.x+Math.cos(ang)*d,y=a.y+Math.sin(ang)*d;if(this.free(x,y)&&offRoad(x,y,6)){a.tx=x;a.ty=y;return true}}return false},
 scare(a,w){/* nejbližší auto / hráč blízko a rychlé → uskočit */const P=w.player;let best=null,bd=1e9;const L=w.cars;for(const c of L){const d=Math.hypot(c.x-a.x,c.y-a.y);if(d<bd){const v=Math.hypot(c.vx||0,c.vy||0);if(v>45){bd=d;best=c}}}
  const pv=P?Math.hypot(P.vx||0,P.vy||0):0,pd=P?Math.hypot(P.x-a.x,P.y-a.y):1e9;if(P&&pv>45&&pd<bd){bd=pd;best=P}return bd<(a.k==='bird'?110:a.k==='cat'?85:60)?best:null},
 update(w,dt){if(!this.on(w)){if(this.list.length)this.clear();return}if(dt>.1)dt=.1;const P=w.player;
  this.spT-=dt;if(this.spT<=0){this.spT=1.4;if(this.list.length<this.max())this.spawn(w)}
  for(let i=this.list.length-1;i>=0;i--){const a=this.list[i];if(Math.hypot(a.x-P.x,a.y-P.y)>1350){this.drop(a);this.list.splice(i,1);continue}
   a.t-=dt;a.barkT-=dt;a.ph+=dt;
   if(a.k==='bird')this.updBird(a,w,dt);else this.updAnimal(a,w,dt)}},
 clear(){for(const a of this.list)this.drop(a);this.list.length=0},
 step(a,tx,ty,sp,dt){const dx=tx-a.x,dy=ty-a.y,d=Math.hypot(dx,dy);if(d<1.5)return 0;const s=Math.min(d,sp*dt),nx=a.x+dx/d*s,ny=a.y+dy/d*s;if(!this.free(nx,ny)){a.blk=(a.blk||0)+dt;return -1}a.blk=0;a.x=nx;a.y=ny;const ta=Math.atan2(dy,dx);let da=ta-a.a;da=Math.atan2(Math.sin(da),Math.cos(da));a.a+=da*Math.min(1,dt*9);return s},
 updAnimal(a,w,dt){const dog=a.k==='dog',sc=this.scare(a,w);
  if(sc&&a.st!=='flee'){a.st='flee';a.t=1.2+Math.random()*1.2;a.fx=a.x-sc.x;a.fy=a.y-sc.y;const l=Math.hypot(a.fx,a.fy)||1;a.fx/=l;a.fy/=l;if(dog)this.snd('bark',a.x,a.y,w);else this.snd('meow',a.x,a.y,w)}
  if(a.st==='flee'){const r=this.step(a,a.x+a.fx*40,a.y+a.fy*40,dog?58:62,dt);a.sp=r>0?58:0;if(r<0)a.t=Math.min(a.t,.2);if(a.t<=0){a.st=a.owner?'walk':'idle';a.t=1.5}return}
  if(a.owner){const o=a.owner;if(w.peds.indexOf(o)<0){a.owner=null;a.st='idle';a.t=1;return}
   const ca=Math.cos(o.a),sa=Math.sin(o.a),tx=o.x-ca*10-sa*a.side*7,ty=o.y-sa*10+ca*a.side*7,d=Math.hypot(tx-a.x,ty-a.y);
   if(d>90){a.owner=null;a.st='idle';a.t=1;return}
   if(d>3){const r=this.step(a,tx,ty,Math.min(40,6+d*3),dt);a.sp=r>0?Math.min(40,6+d*3):0;a.mvt=(a.mvt||0)+1}else a.sp=0;
   if(a.blk>1.2){a.x=tx;a.y=ty;a.blk=0}
   if(a.barkT<=0){a.barkT=10+Math.random()*25;this.snd('bark',a.x,a.y,w)}return}
  if(a.st==='idle'||a.st==='sit'){a.sp=0;if(a.t<=0){if(a.st==='sit'||Math.random()<.5){if(this.pick(a,w)){a.st='walk';a.t=6}else a.t=2}else{a.st='sit';a.t=2+Math.random()*5}}
   if(dog&&a.barkT<=0){a.barkT=8+Math.random()*25;this.snd('bark',a.x,a.y,w)}else if(!dog&&a.barkT<=0){a.barkT=15+Math.random()*30;this.snd('meow',a.x,a.y,w)}return}
  if(a.st==='walk'){const r=this.step(a,a.tx,a.ty,dog?17:13,dt);a.sp=r>0?(dog?17:13):0;if(r===0||a.t<=0||a.blk>1){a.st=Math.random()<.5?'sit':'idle';a.t=2+Math.random()*5;a.sp=0}}},
 updBird(a,w,dt){const sc=this.scare(a,w);
  if(sc&&a.st!=='fly'){a.st='fly';a.t=5;a.fx=a.x-sc.x+(Math.random()-.5)*30;a.fy=a.y-sc.y+(Math.random()-.5)*30;const l=Math.hypot(a.fx,a.fy)||1;a.fx/=l;a.fy/=l;a.vz=45+Math.random()*30;if(Math.random()<.5)this.snd('coo',a.x,a.y,w)}
  if(a.st==='fly'){a.x+=a.fx*70*dt;a.y+=a.fy*70*dt;a.z=Math.min(110,(a.z||0)+a.vz*dt);a.a=Math.atan2(a.fy,a.fx);a.sp=70;if(a.t<=0){const P=w.player;if(Math.hypot(a.x-P.x,a.y-P.y)<600||a.z>=110){/* odletěl */a.dead=1}}if(a.dead){this.drop(a);const i=this.list.indexOf(a);if(i>=0)this.list.splice(i,1)}return}
  a.sp=0;a.z=0;if(a.t<=0){a.t=.8+Math.random()*2.2;if(Math.random()<.35&&this.free(a.x+Math.cos(a.a)*3,a.y+Math.sin(a.a)*3)){a.x+=Math.cos(a.a)*3;a.y+=Math.sin(a.a)*3}else a.a+=(Math.random()-.5)*2;if(a.barkT<=0){a.barkT=20+Math.random()*30;this.snd('coo',a.x,a.y,w)}}},
 // --- 3D ---
 M(c,r,m){const k=c+'_'+(r||0.9);if(!this.mats[k])this.mats[k]=new THREE.MeshStandardMaterial({color:c,roughness:r||.9,metalness:0});return this.mats[k]},
 B(w,h,d){const k=w+','+h+','+d;this.geo=this.geo||{};return this.geo[k]||(this.geo[k]=new THREE.BoxGeometry(w,h,d))},
 box(par,w,h,d,x,y,z,mat){const m=new THREE.Mesh(this.B(w,h,d),mat);m.position.set(x,y,z);par.add(m);return m},
 limb(par,w,h,d,x,y,z,mat){const g=new THREE.Group();g.position.set(x,y,z);const m=new THREE.Mesh(this.B(w,h,d),mat);m.position.y=-h/2;g.add(m);par.add(g);return g},
 build(a){const g=new THREE.Group(),inner=new THREE.Group();g.add(inner);a.in=inner;const s=a.sz||1;
  if(a.k==='dog'){const C=[0x8a5a2b,0x1c1b1b,0xe8e2d4,0xc89a3c,0x6b6b70][a.col%5],D=[0x4a2f17,0x0a0a0a,0xb8b2a4,0x8a6a22,0x3a3a3e][a.col%5],mb=this.M(C),md=this.M(D),mk=this.M(0x111111);
   a.body=this.box(inner,7,3.2,3,0,4.7,0,mb);a.head=new THREE.Group();a.head.position.set(4.2,6.1,0);inner.add(a.head);this.box(a.head,3,2.6,2.6,0,0,0,mb);this.box(a.head,1.7,1.3,1.6,1.9,-.5,0,md);this.box(a.head,.5,.5,.8,2.8,-.1,0,mk);this.box(a.head,.8,1.4,.7,-.3,1.6,-1.1,md);this.box(a.head,.8,1.4,.7,-.3,1.6,1.1,md);
   a.tail=this.limb(inner,3,.8,.8,-3.4,5.8,0,mb);a.tail.rotation.z=.9;a.legs=[this.limb(inner,.9,3.2,.9,2.6,3.2,-1,mb),this.limb(inner,.9,3.2,.9,2.6,3.2,1,mb),this.limb(inner,.9,3.2,.9,-2.6,3.2,-1,mb),this.limb(inner,.9,3.2,.9,-2.6,3.2,1,mb)];
   if(a.owner){const lm=new THREE.LineBasicMaterial({color:0xcc2222});const lg=new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(),new THREE.Vector3(1,0,0)]);a.l=new THREE.Line(lg,lm);a.l.frustumCulled=false;R3.scene.add(a.l)}}
  else if(a.k==='cat'){const C=[0x777a80,0xd9822b,0x151515,0xe9e6dd][a.col%4],mb=this.M(C),mk=this.M(0x0c0c0c);
   a.body=this.box(inner,4.6,2,1.9,0,2.9,0,mb);a.head=new THREE.Group();a.head.position.set(2.8,3.9,0);inner.add(a.head);this.box(a.head,1.9,1.7,1.8,0,0,0,mb);this.box(a.head,.5,.8,.5,-.1,1.1,-.65,mb);this.box(a.head,.5,.8,.5,-.1,1.1,.65,mb);this.box(a.head,.3,.4,.4,.95,-.1,0,mk);
   a.tail=this.limb(inner,3.4,.6,.6,-2.3,3.6,0,mb);a.tail.rotation.z=1.2;a.legs=[this.limb(inner,.7,1.9,.7,1.6,1.9,-.6,mb),this.limb(inner,.7,1.9,.7,1.6,1.9,.6,mb),this.limb(inner,.7,1.9,.7,-1.6,1.9,-.6,mb),this.limb(inner,.7,1.9,.7,-1.6,1.9,.6,mb)]}
  else{const C=[0x8d9097,0x6e7484,0xb9bcc4][a.col%3],mb=this.M(C),mn=this.M(0x3d6b57),mo=this.M(0xe5a24a);
   a.body=this.box(inner,2.4,1.3,1.3,0,1.9,0,mb);a.head=new THREE.Group();a.head.position.set(1.4,2.7,0);inner.add(a.head);this.box(a.head,1,1,1,0,0,0,mn);this.box(a.head,.5,.25,.25,.7,-.1,0,mo);
   a.legs=[this.limb(inner,.25,1.3,.25,0,1.3,-.3,mo),this.limb(inner,.25,1.3,.25,0,1.3,.3,mo)];
   a.wing=[this.box(inner,1.7,.12,1.6,-.1,2.3,-1.2,mb),this.box(inner,1.7,.12,1.6,-.1,2.3,1.2,mb)];a.wing[0].visible=a.wing[1].visible=false;a.tail=this.box(inner,1.2,.12,.8,-1.7,1.9,0,mb)}
  inner.scale.setScalar(s);R3.scene.add(g);return g},
 render(R,w,dt){if(!this.list.length)return;const P=w.player||w.cam,R2=Math.pow(this.vis||620,2);const t=w.t;
  for(const a of this.list){const near=(a.x-P.x)**2+(a.y-P.y)**2<R2;if(!a.g){if(!near)continue;a.g=this.build(a)}a.g.visible=near;if(!near){if(a.l)a.l.visible=false;continue}
   a.g.position.set(a.x,a.z||0,a.y);let ra=a.ra===undefined?-a.a:a.ra,ta=-a.a,d=ta-ra;d=Math.atan2(Math.sin(d),Math.cos(d));ra+=d*Math.min(1,(dt||.016)*10);a.ra=ra;a.g.rotation.y=ra;
   const mv=a.sp>1,ph=a.ph*(a.k==='bird'?10:a.k==='cat'?9:11);
   if(a.k==='bird'){const fl=a.st==='fly';a.wing[0].visible=a.wing[1].visible=fl;if(fl){const f=Math.sin(a.ph*30)*.9;a.wing[0].rotation.x=f;a.wing[1].rotation.x=-f;a.legs[0].visible=a.legs[1].visible=false}else{a.legs[0].visible=a.legs[1].visible=true;a.head.rotation.z=Math.sin(a.ph*5+a.col)>.3?-.9:0}continue}
   const sit=a.st==='sit'&&!mv;a.in.rotation.z=sit?-.5:0;a.in.position.y=sit?-.6:0;
   for(let i=0;i<4;i++){const L=a.legs[i];L.rotation.z=mv?Math.sin(ph+(i%2?Math.PI:0)+(i>1?Math.PI:0))*.7:0}
   if(a.tail)a.tail.rotation.y=a.k==='dog'?(a.owner||mv?Math.sin(a.ph*12)*.6:Math.sin(a.ph*5)*.3):0;
   if(a.head)a.head.rotation.z=(a.st==='idle'&&a.k==='dog')?Math.sin(a.ph*2)*.2:(mv&&a.k==='dog'?-.15:0);
   if(a.l){a.l.visible=true;const o=a.owner;if(o){const pos=a.l.geometry.attributes.position;pos.setXYZ(0,o.x+Math.cos(o.a)*3,7,o.y+Math.sin(o.a)*3);pos.setXYZ(1,a.x+Math.cos(a.a)*3.5,5.2*(a.sz||1),a.y+Math.sin(a.a)*3.5);pos.needsUpdate=true}else a.l.visible=false}}}
};
