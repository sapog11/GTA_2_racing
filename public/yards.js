/* Dvory a detaily domů (modely: tools/blender/yards.py -> models/city/yards.glb): prádlo, klepadla, pískoviště, skluzavky, garáže, popelnice; vchody, okapy, antény, satelity, klimatizace.
   Každý druh = jeden InstancedMesh, kreslí se jen to, co je blízko. */
const YARD={c:new Map(),C:600,n:0,K:['laundry','klepadlo','sandbox','slide','swing','dome','pingpong','picnic','garage','dump','door_panel','door_old','pipe','aerial','dish','ac'],
 add(k,x,y,z,a,sy,s){const q=((x/this.C)|0)+','+((y/this.C)|0);let L=this.c.get(q);if(!L)this.c.set(q,L={});(L[k]||(L[k]=[])).push([x,y,z||0,a||0,sy||1,s||1]);this.n++},
 /* volá se z generátoru mapy před stromy na dvorech: used/take/free = obsazená políčka */
 place(hs,free,take){const G=t=>t===GRASS,PI=Math.PI,near=(tx,ty,r)=>{for(let j=-r;j<=r;j++)for(let i=-r;i<=r;i++)if(tileAt(tx+i,ty+j)===BUILD)return true;return false},rd=t=>t===ROAD||t===BRIDGE;
  const nearRoad=(tx,ty)=>{for(let j=-1;j<=1;j++)for(let i=-1;i<=1;i++)if(rd(tileAt(tx+i,ty+j)))return true;return false};
  const toRoad=(tx,ty)=>{for(let r=1;r<5;r++)for(const[dx,dy,a]of[[0,1,0],[1,0,PI/2],[0,-1,PI],[-1,0,-PI/2]])if(tileAt(tx+dx*r,ty+dy*r)!==GRASS&&tileAt(tx+dx*r,ty+dy*r)!==BUILD)return a;return 0};
  const fen=new Set();for(const f of DECO.fence){const fx=(f.x/T)|0,fy=(f.y/T)|0;for(let j=-1;j<=1;j++)for(let i=-1;i<=1;i++)fen.add((fx+i)+','+(fy+j))}
  let ng=0;
  for(let ty=2;ty<MAPH-4;ty++)for(let tx=2;tx<MAPW-4;tx++){if(tileAt(tx,ty)!==GRASS)continue;const h=hs(tx*1.91+3,ty*2.37+1);if(h>.2||!near(tx,ty,3)||!free(tx,ty,1,1,G)||nearRoad(tx,ty)||fen.has(tx+','+ty)||fen.has((tx+1)+','+(ty+1)))continue;const cx=(tx+.5)*T,cy=(ty+.5)*T,a=((hs(ty,tx*2)*4)|0)*PI/2;
   if(h<.03){/* řada garáží: plné políčko, dá se do nich narazit */
    const w=2+((h*100)|0);let ok=0;if(ng<900&&free(tx,ty-1,w,4,G)){ok=1;for(let i=-1;i<=w&&ok;i++)for(const j of[-2,3])if(rd(tileAt(tx+i,ty+j)))ok=0}
    if(ok){take(tx,ty-1,w,4);for(let i=0;i<w;i++){this.add('garage',(tx+i+.5)*T,cy,0,0);tiles[ty*MAPW+tx+i]=BUILD;ng++}continue}}
   if(h<.075){take(tx,ty,1,1);this.add('laundry',cx,cy,0,a);if(h>.05&&free(tx+2,ty,1,1,G))this.add('klepadlo',(tx+2.5)*T,cy,0,a)}
   else if(h<.1){take(tx,ty,1,1);this.add('dump',cx,cy,0,toRoad(tx,ty))}
   else if(h<.15&&free(tx,ty,2,2,G)){/* hřiště: čtyři věci na 2×2 políčkách */take(tx,ty,2,2);const S=['sandbox','slide','swing','dome','pingpong','picnic'],o=(h*997)|0;for(let i=0;i<4;i++){if(i===3&&o%3===0)continue;this.add(S[(o+i*(o%2?1:5))%6],cx+(i&1)*T,cy+(i>>1)*T,0,a+(i%2)*PI/2)}}
   else if(h<.17){take(tx,ty,1,1);this.add(h<.16?'picnic':'klepadlo',cx,cy,0,a)}}
  this.houses(hs)},
 houses(hs){const PI=Math.PI,HK=620;for(const b of buildings){if(b.chimney||b.pylon||b.tower||b.castle||b.church||b.w<40||b.h<40)continue;
   const H=Math.min(b.ht*HK,900);if(H<34)continue;const X0=b.x,X1=b.x+b.w,Z0=b.y,Z1=b.y+b.h,hsh=((b.x*13+b.y*7)/T|0),fk=b.panel?'panel':b.factory?'industrial':b.hotel?'modern':['brick','plaster','baroque','plaster2','brick2','func','plaster','baroque','brick','plaster2'][hsh%10],band=!b.panel&&!b.factory&&H>50&&(b.shop||b.bar||b.hotel||hsh%3!==0)?40:0;
   const S=[[X0,Z1,1,0,0,1],[X1,Z1,0,-1,1,0],[X1,Z0,-1,0,0,-1],[X0,Z0,0,1,-1,0]].map(([x,y,ux,uy,nx,ny])=>{const L=ux?b.w:b.h,t=tileAt(Math.floor((x+ux*L/2+nx*30)/T),Math.floor((y+uy*L/2+ny*30)/T));return{x,y,ux,uy,nx,ny,L,a:Math.atan2(nx,ny),t,ok:t!==BUILD&&t!==WATER}});
   const P=(s,d,o)=>[s.x+s.ux*d+s.nx*o,s.y+s.uy*d+s.ny*o];
   const fr=(p,s)=>{const q=tileAt(Math.floor((p[0]+s.nx*20)/T),Math.floor((p[1]+s.ny*20)/T));return q!==BUILD&&q!==WATER};
   const bay=(s,d)=>{const nf=Math.max(1,Math.round((H-band)/40)),bw=s.L/Math.max(1,Math.round(s.L/((H-band)/nf*.78)));return(Math.floor(d/bw)+.5)*bw};
   const F=S.filter(s=>s.ok&&s.L>=50&&s.t!==ROAD).sort((p,q)=>(q.L-p.L)||0);
   if(b.panel){const s=F[0];if(s){const n=Math.max(1,Math.round(s.L/170));for(let i=0;i<n;i++){const p=P(s,bay(s,(i+.5)*s.L/n),0);if(fr(p,s))this.add('door_panel',p[0],p[1],0,s.a)}}}
   else if(!band&&!b.factory&&!b.hotel){const s=F[0];if(s){const p=P(s,bay(s,s.L*(.35+.3*hs(b.x,b.y))),0);if(fr(p,s))this.add('door_old',p[0],p[1],0,s.a)}}
   if(!b.panel&&!b.hotel)for(const s of S){if(!s.ok||s.L<60)continue;const p=P(s,4,band?1:0);this.add('pipe',p[0],p[1],0,s.a,(H-5)/100)}
   /* satelity a klimatizace mezi okny */
   const m=hsh%5;if(H>75&&m<3&&!b.factory)for(const s of F.slice(0,2)){const nf=Math.max(1,Math.round((H-band)/40)),fh=(H-band)/nf,nb=Math.max(1,Math.round(s.L/(fh*.78))),bw=s.L/nb,k=1+(hsh>>2)%2;for(let i=0;i<k&&nf>1;i++){const c=1+((hs(b.x+i*7,b.y+s.a*3)*(nb-1))|0),f=1+((hs(b.y+i,b.x)*(nf-1))|0),p=P(s,Math.min(s.L-6,c*bw),0);this.add(m===1?'ac':'dish',p[0],p[1],band+f*fh+(m===1?1:fh*.5),s.a)}}
   /* televizní anténa u komína na šikmé střeše, na ploché v rohu */
   const mn=Math.min(b.w,b.h);if(!b.panel&&!b.factory&&!b.hotel&&hsh%5<3){if(fk!=='func'&&H<420&&mn>24){const ins=Math.min(mn/2,72),rh=ins*(.72+((hsh>>2)%3)*.14),nc=1+(hsh%3),t=.5/nc,lg=b.w>=b.h,px=lg?X0+ins*.6+(b.w-ins*1.2)*t:(X0+X1)/2,py=lg?(Z0+Z1)/2+(hsh%2?1:-1)*Math.min(b.h*.15,ins*.35):Z0+ins*.6+(b.h-ins*1.2)*t;this.add('aerial',px,py,H+rh+10,(hsh%8)*PI/4,1,.9)}
    else this.add('aerial',X0+b.w*.8,Z0+b.h*.2,H,(hsh%8)*PI/4,1,1.2)}}},
 load(R){if(this.ld)return;this.ld=1;const T3=THREE;new TADD.GLTFLoader().load('models/city/yards.glb?v=1',g=>{const M=new T3.MeshLambertMaterial({vertexColors:true,side:T3.DoubleSide}),L=this.mL=new T3.MeshBasicMaterial({vertexColors:true,toneMapped:false}),mx={garage:70,pipe:260,aerial:90,dish:80,ac:60,door_panel:50,door_old:60};this.im={};g.scene.updateMatrixWorld(true);
   g.scene.traverse(o=>{if(!o.isMesh)return;const m=/^(.*)_([ML])$/.exec(o.name);if(!m)return;const ge=o.geometry.clone().applyMatrix4(o.matrixWorld),im=new T3.InstancedMesh(ge,m[2]==='L'?L:M,isTouch?(mx[m[1]]||40):(mx[m[1]]||40)*2);im.count=0;im.frustumCulled=false;R.scene.add(im);(this.im[m[1]]||(this.im[m[1]]=[])).push(im)})},undefined,()=>{})},
 /* dosah kreslení podle druhu */
 RR:{pipe:700,dish:600,ac:600,aerial:1000,door_panel:1000,door_old:800,garage:1500,dump:1000},
 tick(R){if(!R.focus||!window.TADD)return;this.load(R);if(!this.im)return;const now=performance.now();if(this.mL)this.mL.color.setScalar(R.lampOn?1.3:.75);if(now-(this.t||0)<50)return;this.t=now;
  const ks=this.K,k=ks[this.i=((this.i||0)+1)%ks.length],I=this.im[k];if(!I)return;const hi=R.focus.r>2000,cp=R.cam.position,f={x:(R.focus.x+cp.x)/2,y:(R.focus.y+cp.z)/2},rr=(this.RR[k]||900)*(isTouch?.8:1.2)*(R.q==='low'?.6:1),C=this.C,o=this.o||(this.o=new THREE.Object3D()),cap=I[0].instanceMatrix.count,N=[];
  if(!hi)for(let cy=((f.y-rr)/C)|0;cy<=((f.y+rr)/C)|0;cy++)for(let cx=((f.x-rr)/C)|0;cx<=((f.x+rr)/C)|0;cx++){const L=this.c.get(cx+','+cy);if(!L||!L[k])continue;for(const q of L[k]){const d=(q[0]-f.x)**2+(q[1]-f.y)**2;if(d<rr*rr)N.push([d,q])}}
  if(N.length>cap){N.sort((a,b)=>a[0]-b[0]);N.length=cap}
  for(let i=0;i<N.length;i++){const q=N[i][1];o.position.set(q[0],q[2],q[1]);o.rotation.y=q[3];o.scale.set(q[5],q[5]*q[4],q[5]);o.updateMatrix();for(const m of I)m.setMatrixAt(i,o.matrix)}
  for(const m of I){m.count=N.length;m.visible=N.length>0;m.instanceMatrix.needsUpdate=true}}};
