/* Silnice mimo město (hlavně podél Labe na Děčín): krajnice místo chodníku, svodidla k řece a u srázu, směrové sloupky, les na stráních.
   prep() běží v generátoru mapy (dlaždice), tick() přidá 3D věci do hotových kusů, až je načtený terén. */
const RUR={R:new Set(),on:false,F:null,q:0,
 prep(){if(!window.USTI||/[?&]rural=0/.test(location.search))return;const W=MAPW,H=MAPH;
  /* součtová tabulka domů: kolik políček BUILD je kolem bodu */
  const S=new Uint32Array((W+1)*(H+1));for(let y=0;y<H;y++){let a=0;for(let x=0;x<W;x++){a+=tiles[y*W+x]===BUILD?1:0;S[(y+1)*(W+1)+x+1]=S[y*(W+1)+x+1]+a}}
  const cl=(v,m)=>v<0?0:v>m?m:v,near=(x,y,r)=>{const x0=cl(x-r,W),x1=cl(x+r+1,W),y0=cl(y-r,H),y1=cl(y+r+1,H);return S[y1*(W+1)+x1]-S[y0*(W+1)+x1]-S[y1*(W+1)+x0]+S[y0*(W+1)+x0]};this.near=near;
  const city=new Uint8Array(W*H),rur=new Uint8Array(W*H);
  for(const e of USTI.edges){const P=e[2];let m=0,n=0,s=0;for(let i=1;i<P.length;i++){const L=Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]),k=Math.max(1,Math.ceil(L/4));for(let j=0;j<=k;j++){const x=(P[i-1][0]+(P[i][0]-P[i-1][0])*j/k)|0,y=(P[i-1][1]+(P[i][1]-P[i-1][1])*j/k)|0,c=near(x,y,5);n++;s+=c;m=Math.max(m,c)}}
   const r=e[6]||s/n<4&&m<26,A=r?rur:city,q=Math.ceil(e[3]/2+2.2);if(r)this.R.add(e);
   for(let i=1;i<P.length;i++){const L=Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]),k=Math.max(1,Math.ceil(L));for(let j=0;j<=k;j++){const x=(P[i-1][0]+(P[i][0]-P[i-1][0])*j/k)|0,y=(P[i-1][1]+(P[i][1]-P[i-1][1])*j/k)|0;for(let b=-q;b<=q;b++)for(let a=-q;a<=q;a++){const X=x+a,Y=y+b;if(X>=0&&Y>=0&&X<W&&Y<H)A[Y*W+X]=1}}}}
  let n=0;for(let k=0;k<tiles.length;k++)if(rur[k]&&!city[k]&&tiles[k]===WALK){tiles[k]=GRASS;n++}
  this.n=n;this.on=true},
 is(e){return this.R.has(e)},
 slope(x,y,d){return Math.hypot(TERR.h(x+d,y)-TERR.h(x-d,y),TERR.h(x,y+d)-TERR.h(x,y-d))/(2*d)},
 /* terén je načtený: hřiště, prádlo, lavičky a parkoviště ze strání pryč */
 flat(R){const st=q=>q&&q.x!==undefined&&this.slope(q.x,q.y,40)>.26,cut=a=>{let n=0;for(const q of a)if(!st(q))a[n++]=q;a.length=n};
  for(const k of['play','contA','contB','bench','cafe','kiosk','bbA','bbB'])if(DECO[k])cut(DECO[k]);cut(parked);const seen=new Uint8Array(0);
  if(typeof YARD!=='undefined')for(const L of YARD.c.values())for(const k of['laundry','klepadlo','sandbox','slide','swing','dome','pingpong','picnic','dump'])if(L[k])L[k]=L[k].filter(p=>this.slope(p[0],p[1],40)<=.26);
  let n=0;for(let y=1;y<MAPH-1;y++)for(let x=1;x<MAPW-1;x++)if(tiles[y*MAPW+x]===LOT&&this.slope((x+.5)*T,(y+.5)*T,60)>.26){tiles[y*MAPW+x]=GRASS;n++}this.lots=n},
 /* stromy lesa = karty z hotových modelů (tree_lo, spruce_lo) */
 bake(R){const T3=THREE,F=['tree_lo','spruce_lo'].map((n,i)=>{let m0=null;R.props[n].traverse(o=>{if(o.isMesh&&!m0)m0=o});const g=m0.geometry.index?m0.geometry.toNonIndexed():m0.geometry,s=m0.material,m=new T3.MeshLambertMaterial({map:s.map,alphaTest:.42,side:T3.DoubleSide,vertexColors:true,color:s.color.clone(),emissive:s.emissive.clone()});m.defines=Object.assign({},m.defines,{NOSNOW:''});/* zimní textura už sníh má */
   m.onBeforeCompile=q=>{q.fragmentShader='/*les*/\n'+q.fragmentShader.replace('#include <map_fragment>','#include <map_fragment>\n{vec2 dT=vMapUv*vec2(textureSize(map,0)),dX=dFdx(dT),dY=dFdy(dT);diffuseColor.a*=1.+.3*max(0.,.5*log2(max(dot(dX,dX),dot(dY,dY))));}').replace('#include <normal_fragment_begin>','vec3 normal=normalize(vNormal);vec3 nonPerturbedNormal=normal;')};m.customProgramCacheKey=()=>'les';return{p:g.attributes.position.array,u:g.attributes.uv.array,m}});this.tri=F.map(f=>f.p.length/9);return this.F=F},
 rail(R){if(this.M)return this.M;const T3=THREE,c=document.createElement('canvas');c.width=16;c.height=32;const x=c.getContext('2d'),g=x.createLinearGradient(0,0,0,32);[[0,'#e4e8ea'],[.2,'#aeb5ba'],[.35,'#dfe4e6'],[.5,'#6f767b'],[.65,'#dfe4e6'],[.8,'#a2a9ae'],[1,'#7b8287']].forEach(q=>g.addColorStop(...q));x.fillStyle=g;x.fillRect(0,0,16,32);const t=new T3.CanvasTexture(c);t.colorSpace=T3.SRGBColorSpace;
  const mk=(o,n)=>{const m=new T3.MeshLambertMaterial(o);m.onBeforeCompile=s=>{s.fragmentShader='/*'+n+'*/\n'+s.fragmentShader};m.customProgramCacheKey=()=>n;return m};return this.M=[mk({map:t,side:T3.DoubleSide},'svod'),mk({vertexColors:true},'sloup')]},
 H:null,hash(){const C=960,M=this.H=new Map();for(const e of this.R){if(e[3]<1.9&&!e[6])continue;const P=e[2];const ks=new Set();for(const p of P)for(const[a,b]of[[0,0],[2,0],[-2,0],[0,2],[0,-2]])ks.add(Math.floor((p[0]+a)*T/C)+','+Math.floor((p[1]+b)*T/C));for(let i=1;i<P.length;i++){const L=Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]);for(let d=8;d<L;d+=8)ks.add(Math.floor((P[i-1][0]+(P[i][0]-P[i-1][0])*d/L)*T/C)+','+Math.floor((P[i-1][1]+(P[i][1]-P[i-1][1])*d/L)*T/C))}for(const k of ks)(M.get(k)||M.set(k,[]).get(k)).push(e)}},
 /* u úzké silničky stojí les hned za krajnicí */
 nrw(x,y){if(!this.NR){this.NR=new Set();for(const e of USTI.edges)if(e[6]){const P=e[2];for(let i=1;i<P.length;i++){const L=Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]),k=Math.max(1,Math.ceil(L/2));for(let j=0;j<=k;j++){const a=(P[i-1][0]+(P[i][0]-P[i-1][0])*j/k)>>2,b=(P[i-1][1]+(P[i][1]-P[i-1][1])*j/k)>>2;for(let q=-1;q<2;q++)for(let r=-1;r<2;r++)this.NR.add((b+q)*4096+a+r)}}}}return this.NR.has((y/T>>2)*4096+(x/T>>2))},
 water(x,y,nx,ny){for(let d=70;d<=560;d+=50)if(tileAt(Math.floor((x+nx*d)/T),Math.floor((y+ny*d)/T))===WATER)return true;return false},
 chunk(R,grp,cx,cy){const T3=THREE,S=960,x0=cx*S,y0=cy*S,x1=x0+S,y1=y0+S;
  /* les: jen dost daleko od silnic a domů, ve shlucích */
  const F=this.F;if(F){const Q=[0,1].map(()=>({p:[],u:[],n:[],c:[]})),hs=(a,b)=>{let h=(a*374761393+b*668265263)>>>0;h=(h^(h>>>13))*1274126177>>>0;return((h^(h>>>16))>>>0)/4294967296},tx0=x0/T|0,ty0=y0/T|0,MX=isTouch?90:190;let N=0;const L=[];
   for(let ty=ty0;ty<ty0+16;ty++)for(let tx=tx0;tx<tx0+16;tx++){const t=tileAt(tx,ty);if(t!==FOREST&&t!==GRASS)continue;const X=(tx+.5)*T,Y=(ty+.5)*T,s=this.slope(X,Y,60);if(t===GRASS&&s<.2)continue;if(BLK.far(X,Y)<(t===FOREST?(this.nrw(X,Y)?40:70):100)||this.near(tx,ty,2))continue;
    const cl=Math.sin(tx*.21+Math.sin(ty*.13)*2)+Math.sin(ty*.24+tx*.07),d=t===FOREST?1.1:Math.min(1,(s-.14)*2.4)*(cl>-.5?1:.25),k=d+hs(tx,ty)|0;for(let i=0;i<k;i++)L.push([tx,ty,i,hs(ty+i,tx*7)])}
   const tree=(x,y,sp,h,b,a)=>{const ca=Math.cos(a)*h,sa=Math.sin(a)*h,f=F[sp],q=Q[sp];for(let i=0;i<f.p.length;i+=3){q.p.push(x+f.p[i]*ca+f.p[i+2]*sa,f.p[i+1]*h-1,y-f.p[i]*sa+f.p[i+2]*ca);q.n.push(0,1,0);const v=b*(.62+.5*f.p[i+1]);q.c.push(v,v,v*.94)}for(let i=0;i<f.u.length;i++)q.u.push(f.u[i])};
   L.sort((a,b)=>a[3]-b[3]);for(const[tx,ty,k]of L.slice(0,MX)){const x=(tx+.5+hs(tx*3+k,ty)-.5)*T,y=(ty+.5+hs(tx,ty*3+k)-.5)*T,z=hs(tx*5,ty*7+k),sp=hs(tx>>2,ty>>2)*.5+z*.5>.55?1:0,h=(sp?76:62)+z*32,b=.68+.34*hs(ty+k,tx);tree(x,y,sp,h,b,z*6.28)}
   /* kolem úzkých silniček: v lese hustý okraj, v polích místy alej */
   if(this.H.get(cx+','+cy))for(const e of this.H.get(cx+','+cy)){if(!e[6])continue;const P=e[2],hw=e[3]*T/2;let acc=0;for(let i=1;i<P.length;i++){const ax=P[i-1][0]*T,ay=P[i-1][1]*T,bx=P[i][0]*T,by=P[i][1]*T,l=Math.hypot(bx-ax,by-ay);if(l<1)continue;const ux=(bx-ax)/l,uy=(by-ay)/l;
     for(let d=(38-acc%38)%38;d<l;d+=38){const gx=ax+ux*d,gy=ay+uy*d;if(gx<x0||gx>=x1||gy<y0||gy>=y1)continue;for(const sd of[-1,1]){const r=hs(gx*3|0,gy*3+sd|0),r2=hs(gy|0,gx*5+sd|0);let o=hw+40+r*18,X=gx-uy*sd*o,Y=gy+ux*sd*o,tt=tileAt(Math.floor((gx-uy*sd*(hw+75))/T),Math.floor((gy+ux*sd*(hw+75))/T)),fo=tt===FOREST;
       if(!fo){if(tt!==GRASS||hs(gx/1500|0,(gy/1500|0)*3+sd)>.5||Math.round((acc+d)/38)%2)continue;o=hw+36;X=gx-uy*sd*o;Y=gy+ux*sd*o}
       for(let q=0;q<(fo?2:1);q++){if(q){X=gx-uy*sd*(o+42+r2*20)+ux*16;Y=gy+ux*sd*(o+42+r2*20)+uy*16}if(BLK.far(X,Y)<32||this.near(Math.floor(X/T),Math.floor(Y/T),1)||BLK.push(X,Y,30))continue;tree(X,Y,fo&&hs(X>>8,Y>>8)*.55+r2*.45>.5?1:0,fo?74+r*34:54+r*14,.7+.3*r2,r*6.28)}}}acc+=l}}
   Q.forEach((q,i)=>{if(!q.p.length)return;const g=new T3.BufferGeometry();g.setAttribute('position',new T3.Float32BufferAttribute(q.p,3));g.setAttribute('uv',new T3.Float32BufferAttribute(q.u,2));g.setAttribute('normal',new T3.Float32BufferAttribute(q.n,3));g.setAttribute('color',new T3.Float32BufferAttribute(q.c,3));const o=new T3.Mesh(g,F[i].m);grp.add(o)})}
  /* svodidla a sloupky */
  const E=this.H.get(cx+','+cy);if(E){const p=[],u=[],bp=[],bc=[],bn=[],M=this.rail(R),box=(x,y,w,z0,z1,col)=>{const V=[[-w,-w],[w,-w],[w,w],[-w,w]];for(let i=0;i<4;i++){const a=V[i],b=V[(i+1)%4],nx=(a[0]+b[0])/2/w,ny=(a[1]+b[1])/2/w;for(const[q,z]of[[a,z0],[b,z1],[b,z0],[a,z0],[a,z1],[b,z1]]){bp.push(x+q[0],z,y+q[1]);bc.push(...col);bn.push(nx,0,ny)}}};
   for(const e of E){const P=e[2],hw=e[3]*T/2;for(const sd of[-1,1]){let acc=0,L0=null,k=0;for(let i=1;i<P.length;i++){const ax=P[i-1][0]*T,ay=P[i-1][1]*T,bx=P[i][0]*T,by=P[i][1]*T,L=Math.hypot(bx-ax,by-ay);if(L<1)continue;const ux=(bx-ax)/L,uy=(by-ay)/L,nx=-uy*sd,ny=ux*sd;for(let d=(24-acc%24)%24;d<L;d+=24){k++;const o=hw+13,x=ax+ux*d+nx*o,y=ay+uy*d+ny*o,ok=x>=x0&&x<x1&&y>=y0&&y<y1&&BLK.far(x,y)>10&&tileAt(Math.floor(x/T),Math.floor(y/T))!==BRIDGE;
       if(!ok){L0=null;continue}const need=this.water(x,y,nx,ny)||TERR.h(x,y)-TERR.h(x+nx*80,y+ny*80)>16;
       if(need){if(L0&&Math.hypot(L0[0]-x,L0[1]-y)<40){const[a,b]=L0,l=(k&1)*.5;p.push(a,5.2,b,x,5.2,y,x,9.6,y,a,5.2,b,x,9.6,y,a,9.6,b);u.push(0,0,1,0,1,1,0,0,1,1,0,1)}if(k%2===0)box(x+nx*1.2,y+ny*1.2,.7,-1,8.6,[.36,.38,.4]);L0=[x,y]}
       else{L0=null;if(k%7===0){box(x,y,.9,-1,8,[.86,.86,.84]);box(x,y,.96,8,10,[.05,.05,.05]);box(x,y,1,8.5,9.5,[1,.45,.05]);box(x,y,.9,10,11,[.86,.86,.84])}}}acc+=L}}}
   const add=(q,m,f)=>{if(!q.length)return;const g=new T3.BufferGeometry();g.setAttribute('position',new T3.Float32BufferAttribute(q,3));f(g);grp.add(new T3.Mesh(g,m))};add(p,M[0],g=>{g.setAttribute('uv',new T3.Float32BufferAttribute(u,2));g.computeVertexNormals()});add(bp,M[1],g=>{g.setAttribute('color',new T3.Float32BufferAttribute(bc,3));g.setAttribute('normal',new T3.Float32BufferAttribute(bn,3))})}},
 /* jeden kus za snímek, nejbližší první */
 tick(R){if(!this.on||!TERR.on||!TERR.ready||!R.chunks||!R.focus)return;if(!this.H)this.hash();if(!this.F){if(!R.props||!R.props.tree_lo||!R.props.spruce_lo)return;try{this.bake(R)}catch(e){console.warn('RUR',e);this.on=false;return}}
  if((this.q=(this.q+1)%3))return;let B=null,bd=1e18;for(const[k,c]of R.chunks){if(c.rur||!c.grp)continue;const[x,y]=typeof k==='string'?k.split(',').map(Number):[k%1000,k/1000|0],d=((x+.5)*960-R.focus.x)**2+((y+.5)*960-R.focus.y)**2;if(d<bd){bd=d;B=[c,x,y]}}
  if(!B)return;B[0].rur=1;try{this.chunk(R,B[0].grp,B[1],B[2])}catch(e){console.warn('RUR',e)}}};
window.RUR=RUR;
