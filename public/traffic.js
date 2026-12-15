// Semafory na větších křižovatkách: logika (pro auta civilů) + 3D lampy poblíž hráče.
// Cyklus 21 s: osa 0 zelená 8 s → žlutá 1,5 → všechny červená 1 → osa 1 zelená 8 → žlutá 1,5 → červená 1.
const TRF={deg:null,jn:null,grp:new Map(),tq:0,mats:null,
prep(){if(this.deg||typeof RG==='undefined'||!RG.edges||!RG.edges.length)return;const deg=new Map(),mw=new Map();for(const E of RG.edges){for(const n of[E.a,E.b]){deg.set(n,(deg.get(n)||0)+1);mw.set(n,Math.max(mw.get(n)||0,E.w))}}this.deg=deg;this.mw=mw},
sig(J){this.prep();return this.deg&&(this.deg.get(J)||0)>=3&&(this.mw.get(J)||0)>=2.4},
off(J){let h=0;for(const c of String(J))h=(h*31+c.charCodeAt(0))%1000;return h%21},
state(J,ax,ay,t){const axis=Math.abs(ax)>Math.abs(ay)?0:1,c=(t+this.off(J))%21;if(c<8)return axis===0?0:2;if(c<9.5)return axis===0?1:2;if(c<10.5)return 2;if(c<18.5)return axis===1?0:2;if(c<20)return axis===1?1:2;return 2},
// pro auto: má před sebou (d px) stát?
stop(J,ax,ay,t,d){if(!this.sig(J))return false;const s=this.state(J,ax,ay,t);return s===2||(s===1&&d>48)},
build(){this.prep();if(this.jn||!this.deg)return;const jn=new Map();const add=(E,nd,P)=>{if(!this.sig(nd))return;let k=jn.get(nd);if(!k){k={J:nd,x:P[0].x,y:P[0].y,ap:[]};jn.set(nd,k)}let Q=P[P.length-1];for(const q of P){if(Math.hypot(q.x-P[0].x,q.y-P[0].y)>=26){Q=q;break}}const L=Math.hypot(P[0].x-Q.x,P[0].y-Q.y)||1,ax=(P[0].x-Q.x)/L,ay=(P[0].y-Q.y)/L,hw=E.w*T/2;k.ap.push({ax,ay,x:P[0].x-ax*34+(-ay)*(hw+7),y:P[0].y-ay*34+ax*(hw+7)})};
 for(const E of RG.edges){add(E,E.b,E.pts.slice().reverse());if(!E.ow)add(E,E.a,E.pts)}this.jn=[...jn.values()]},
mk(){if(this.mats)return;const L=(c)=>new THREE.MeshBasicMaterial({color:c});this.mats={pole:new THREE.MeshStandardMaterial({color:0x2b2d33,roughness:.8}),r1:L(0xff2a2a),r0:L(0x3a0b0b),y1:L(0xffc21a),y0:L(0x3a2e08),g1:L(0x2aff6a),g0:L(0x0b3a1a)};this.pg=new THREE.BoxGeometry(1.6,36,1.6);this.hg=new THREE.BoxGeometry(5,12.5,3.5);this.bg=new THREE.BoxGeometry(2.4,2.4,1)},
make(k){const g=new THREE.Group();k.ap.forEach(a=>{const s=new THREE.Group();s.position.set(a.x,0,a.y);s.rotation.y=-Math.atan2(a.ay,a.ax)+Math.PI/2;const p=new THREE.Mesh(this.pg,this.mats.pole);p.position.y=18;s.add(p);const h=new THREE.Mesh(this.hg,this.mats.pole);h.position.set(0,38,0);s.add(h);a.b=[0,1,2].map(i=>{const m=new THREE.Mesh(this.bg,this.mats.r0);m.position.set(0,42-i*4,-1.9);s.add(m);return m});g.add(s)});R3.scene.add(g);return g},
render(R,w,dt){if(typeof THREE==='undefined'||!w.player)return;this.build();if(!this.jn)return;this.mk();const P=w.player,t=w.t||0;this.tq-=dt;
 if(this.tq<=0){this.tq=.6;const near=new Set();for(const k of this.jn){if(Math.hypot(k.x-P.x,k.y-P.y)<700){near.add(k);if(!this.grp.has(k))this.grp.set(k,this.make(k))}}for(const[k,g]of this.grp){if(!near.has(k)){R3.scene.remove(g);this.grp.delete(k)}}}
 for(const[k,g]of this.grp)for(const a of k.ap){const s=this.state(k.J,a.ax,a.ay,t),M=this.mats;a.b[0].material=s===2?M.r1:M.r0;a.b[1].material=s===1?M.y1:M.y0;a.b[2].material=s===0?M.g1:M.g0}}};
