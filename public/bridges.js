/* Mosty přes Labe: najde silnice nad řekou, odstraní travnaté ostrůvky a postaví chodníky, zábradlí, lampy, Mariánskému mostu pylon s lany. */
const BRG={L:[],
 /* souřadnice na mostě: [podél, napříč] */
 at(b,x,y){const dx=x-b.x,dy=y-b.y;return[dx*b.ux+dy*b.uy,-dx*b.uy+dy*b.ux]},
 /* o kolik je hladina pod silnicí: u mostů 4,4 m, dál se ztratí do nuly */
 sink(x,y){let m=0;for(const b of this.L){const d=Math.hypot(x-b.cx,y-b.cy);if(d<2400){const u=d<900?1:1-(d-900)/1500,q=u*u*(3-2*u);if(q>m)m=q}}return m*44},
 /* mostovka je uprostřed vyklenutá; ve výškové mapě (body po cell) */
 arch(x,y){for(const b of this.L){const[t,s]=this.at(b,x,y);if(t<=-60||t>=b.l+60)continue;const a=Math.abs(s)-b.w-90;if(a>=240)continue;const u=a<=0?1:1-a/240;return 26*Math.sin(Math.PI*(t+60)/(b.l+120))*u*u*(3-2*u)}return 0},
 archG(x,y){const C=TERR.cell||64;if(!TERR.ready)return 0;const gx=x/C-.5,gy=y/C-.5,ix=Math.floor(gx),iy=Math.floor(gy),fx=gx-ix,fy=gy-iy,A=(i,j)=>this.arch((i+.5)*C,(j+.5)*C);return(A(ix,iy)*(1-fx)+A(ix+1,iy)*fx)*(1-fy)+(A(ix,iy+1)*(1-fx)+A(ix+1,iy+1)*fx)*fy},
 relief(d,px,nx,ny,C,k,base,range){for(const b of this.L){const r=b.l/2+b.w+400;for(let y=Math.max(0,(b.cy-r)/C|0);y<Math.min(ny,(b.cy+r)/C);y++)for(let x=Math.max(0,(b.cx-r)/C|0);x<Math.min(nx,(b.cx+r)/C);x++){const a=this.arch((x+.5)*C,(y+.5)*C);if(!a)continue;const i=y*nx+x;d[i]+=a;const v=Math.max(0,Math.min(65535,Math.round((d[i]/k+base)/range*65535)));px[i*4]=v>>8;px[i*4+1]=v&255}}},
 wy(x,y){return .6-this.sink(x,y)-this.archG(x,y)},
 /* část dlaždice u mostu, která patří vodě */
 clip(b,i){const E=b.w+15,X=b.wq[i]*T,Y=b.wq[i+1]*T,k=b.wq[i+2],Q=[[X,Y],[X,Y+T],[X+T,Y+T],[X+T,Y]],f=q=>this.at(b,q[0],q[1])[1]*k-E,O=[];for(let j=0;j<Q.length;j++){const A=Q[j],B=Q[(j+1)%Q.length],u=f(A),v=f(B);if(u>=0)O.push(A);if(u*v<0){const t=u/(u-v);O.push([A[0]+(B[0]-A[0])*t,A[1]+(B[1]-A[1])*t])}}return O},
 /* díra v zemi nad sníženou hladinou */
 hole(g,x0,y0,x1,y1){if(!this.sink((x0+x1)/2,(y0+y1)/2)&&![[x0,y0],[x1,y0],[x0,y1],[x1,y1]].some(q=>this.sink(...q)))return false;let n=0;for(let ty=Math.floor(y0/T);ty*T<y1;ty++)for(let tx=Math.floor(x0/T);tx*T<x1;tx++)if(tileAt(tx,ty)===WATER&&this.sink((tx+.5)*T,(ty+.5)*T)>.3){g.clearRect(tx*T,ty*T,T,T);n++}
  g.save();g.globalCompositeOperation='destination-out';g.fillStyle='#000';for(const b of this.L)for(let i=0;i<b.wq.length;i+=3){const X=b.wq[i]*T,Y=b.wq[i+1]*T;if(X+T<x0||X>x1||Y+T<y0||Y>y1)continue;const O=this.clip(b,i);if(O.length<3)continue;g.beginPath();O.forEach((q,j)=>j?g.lineTo(...q):g.moveTo(...q));g.closePath();g.fill();n++}g.restore();return n>0},
 /* kamenné nábřeží od země k hladině */
 quay(R,grp,x0,y0,x1,y1){const pos=[],nor=[],col=[],sn=window.ADV&&ADV.snowOn,wk=this.wk||(this.wk=new Set(this.L.flatMap(b=>{const r=[];for(let i=0;i<b.wq.length;i+=3)r.push(b.wq[i]+','+b.wq[i+1]);return r})));
  const wall=(ax,ay,bx,by,nx,ny)=>{const n=2;for(let i=0;i<n;i++){const px=ax+(bx-ax)*i/n,py=ay+(by-ay)*i/n,qx=ax+(bx-ax)*(i+1)/n,qy=ay+(by-ay)*(i+1)/n,a=this.wy(px,py)-2,b=this.wy(qx,qy)-2;if(a>-2.5&&b>-2.5)continue;const v=(h,s)=>{const c=s*(.92+.16*(((px*7+py*13)/30|0)%3)/2);return[c*.52,c*.5,c*.47]},m=(y,b)=>y+(b-y)*.7;
     for(const[t0,t1,s]of[[1,-5,sn?1.5:1.25],[-5,m(-5,a),1],[m(-5,a),a,.6]]){const u0=t0,u1=t1,w0=t0===1||t0===-5?t0:m(-5,b),w1=t1===-5?-5:t1===a?b:m(-5,b);pos.push(px,u0,py,qx,w0,qy,qx,w1,qy,px,u0,py,qx,w1,qy,px,u1,py);const c=v(0,s);for(let k=0;k<6;k++){nor.push(nx,0,ny);col.push(...c)}}}};
  for(let ty=Math.floor(y0/T);ty*T<y1;ty++)for(let tx=Math.floor(x0/T);tx*T<x1;tx++){const X=tx*T,Y=ty*T,w=tileAt(tx,ty)===WATER,q=!w&&wk.has(tx+','+ty);if(!w&&!q||this.sink(X+30,Y+30)<.3)continue;for(const[dx,dy,a]of[[0,-1,[X,Y,X+T,Y]],[0,1,[X,Y+T,X+T,Y+T]],[-1,0,[X,Y,X,Y+T]],[1,0,[X+T,Y,X+T,Y+T]]]){const n=tileAt(tx+dx,ty+dy);if(n===WATER||wk.has((tx+dx)+','+(ty+dy)))continue;if(this.L.some(b=>{const[t,s]=this.at(b,(a[0]+a[2])/2,(a[1]+a[3])/2);return t>0&&t<b.l&&Math.abs(s)<b.w+16}))continue;wall(...a,-dx,-dy)}}
  if(!pos.length)return;const T3=THREE,g=new T3.BufferGeometry();for(const[k,v]of[['position',pos],['normal',nor],['color',col]])g.setAttribute(k,new T3.Float32BufferAttribute(v,3));const m=new T3.Mesh(g,this.mat());m.userData.brg=1;grp.add(m)},
 mat(){return this.M||(this.M=new THREE.MeshLambertMaterial({vertexColors:true,side:THREE.DoubleSide}))},
 near(x,y,m){for(const b of this.L){const[t,s]=this.at(b,x,y);if(t>-m&&t<b.l+m&&Math.abs(s)<b.w+m)return b}return null},
 find(){const W=(x,y)=>tileAt(Math.floor(x/T),Math.floor(y/T))===WATER,R=[];
  for(const e of USTI.edges){if(!e[5]||e[3]<1.6)continue;const P=e[2],hw=e[3]*T/2;let run=null,acc=0;const end=()=>{if(run&&run.b-run.a>420)R.push({p:run.p,hw});run=null};
   for(let i=1;i<P.length;i++){const ax=P[i-1][0]*T,ay=P[i-1][1]*T,bx=P[i][0]*T,by=P[i][1]*T,L=Math.hypot(bx-ax,by-ay);if(L<1)continue;const ux=(bx-ax)/L,uy=(by-ay)/L;
    for(let d=0;d<L;d+=30){const x=ax+ux*d,y=ay+uy*d;let s=0;for(const k of[-1,1]){let n=0;for(const q of[60,110,170,230])if(W(x-uy*k*(hw+q),y+ux*k*(hw+q)))n++;if(n>1)s++}if(s===2){if(!run)run={a:acc+d,p:[x,y,x,y]};run.b=acc+d;run.p[2]=x;run.p[3]=y;run.m=0}else if(run&&++run.m>4)end()}acc+=L}end()}return R},
 apply(){if(!window.USTI||this.L.length)return;const R=this.find(),C=GEO(50.6600,14.0500);
  while(R.length){const g=[R.shift()],a=g[0].p,l=Math.hypot(a[2]-a[0],a[3]-a[1]),ux=(a[2]-a[0])/l,uy=(a[3]-a[1])/l,o={x:a[0],y:a[1],ux,uy};
   for(let i=R.length-1;i>=0;i--){const q=R[i].p,m=this.at(o,(q[0]+q[2])/2,(q[1]+q[3])/2);if(Math.abs(m[1])<260&&m[0]>0&&m[0]<l)g.push(R.splice(i,1)[0])}
   let t0=1e9,t1=-1e9,s0=1e9,s1=-1e9;for(const q of g)for(const k of[0,2]){const[t,s]=this.at(o,q.p[k],q.p[k+1]);t0=Math.min(t0,t);t1=Math.max(t1,t);s0=Math.min(s0,s-q.hw);s1=Math.max(s1,s+q.hw)}
   const m=(s0+s1)/2,b={x:o.x+ux*t0-uy*m,y:o.y+uy*t0+ux*m,ux,uy,l:t1-t0,w:(s1-s0)/2,gap:0};const cx=b.x+ux*b.l/2,cy=b.y+uy*b.l/2,c=Math.hypot(cx-C.x,cy-C.y)<4500;b.n=c?(g.length>1?'MARIÁNSKÝ MOST':'BENEŠŮV MOST'):'MOST';b.pyl=c&&g.length>1;b.cx=cx;b.cy=cy;this.L.push(b)}
  /* ostrůvky trávy vedle mostu -> voda, okraj řeší přesně oříznutá hladina */
  for(const b of this.L){b.wq=[];const r=Math.ceil((b.l/2+b.w+300)/T),X=Math.floor(b.cx/T),Y=Math.floor(b.cy/T);for(let ty=Y-r;ty<=Y+r;ty++)for(let tx=X-r;tx<=X+r;tx++){const[t,s]=this.at(b,(tx+.5)*T,(ty+.5)*T),k=tileAt(tx,ty),as=Math.abs(s);if(t<-10||t>b.l+10||as>b.w+260)continue;
     if(as>b.w+62){if(k!==ROAD&&k!==BRIDGE&&k!==WATER&&k!==BUILD)tiles[ty*MAPW+tx]=WATER}else if(as>b.w-42){tiles[ty*MAPW+tx]=BRIDGE;b.wq.push(tx,ty,s>0?1:-1)}}}
  const cut=(a,f)=>{let n=0;for(const q of a)if(!f(q))a[n++]=q;a.length=n},on=q=>{if(!q||q.x===undefined)return false;for(const b of this.L){const[t,s]=this.at(b,q.x,q.y);if(t>-20&&t<b.l+20&&Math.abs(s)<b.w+240)return Math.abs(s)>b.w-30}return false};
  for(const k in DECO)if(Array.isArray(DECO[k])&&k!=='zebra')cut(DECO[k],on);cut(trees,on);cut(lamps,on);cut(parked,on);
  for(const b of this.L)for(let t=70;t<b.l-30;t+=130)for(const k of[-1,1])lamps.push({x:b.x+b.ux*t-b.uy*k*(b.w+9),y:b.y+b.uy*t+b.ux*k*(b.w+9)})},
 /* zábradlí drží auta i chodce na mostě */
 push(x,y,r){for(const b of this.L){const[t,s]=this.at(b,x,y);if(t<0||t>b.l||Math.abs(s)>b.w+75)continue;const p=Math.abs(s)+r-(b.w+15);if(p>0){const k=s>0?-1:1;return[-b.uy*k,b.ux*k,p]}}return null},
 solid(x,y){for(const b of this.L){const[t,s]=this.at(b,x,y),a=Math.abs(s);if(t>=0&&t<=b.l&&a>b.w+15&&a<b.w+75)return true}return false},
 build(R,grp,x0,y0,x1,y1){for(const b of this.L)if(b.cx>=x0&&b.cx<x1+1&&b.cy>=y0&&b.cy<y1+1)this.one(R,grp,b)},
 one(R,grp,b){const T3=THREE,pos=[],col=[],nor=[],sn=window.ADV&&ADV.snowOn,P=(t,s,y)=>[b.x+b.ux*t-b.uy*s,y,b.y+b.uy*t+b.ux*s],V=(p,q)=>[q[0]-p[0],q[1]-p[1],q[2]-p[2]];
  /* hranol mezi dvěma body, průřez w×h */
  const quad=(A,B,C,D,c)=>{const u=V(A,B),v=V(A,D);let n=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]];const l=Math.hypot(...n)||1;n=n.map(q=>q/l);pos.push(...A,...B,...C,...A,...C,...D);for(let i=0;i<6;i++){nor.push(...n);col.push(...c)}},
  beam=(A,B,w,h,c)=>{const d=V(A,B),l=Math.hypot(...d);let sx=-d[2],sz=d[0],q=Math.hypot(sx,sz);if(q<.01){sx=-b.uy;sz=b.ux;q=1}sx=sx/q*w/2;sz=sz/q*w/2;const e=d.map(v=>v/l);let up=[e[1]*sz*2/w,e[2]*sx*2/w-e[0]*sz*2/w,-e[1]*sx*2/w];up=up.map(v=>v*h/2);const K=(p,i,j)=>[p[0]+sx*i+up[0]*j,p[1]+up[1]*j,p[2]+sz*i+up[2]*j],o=[[-1,-1],[1,-1],[1,1],[-1,1]],a=o.map(q=>K(A,...q)),z=o.map(q=>K(B,...q));for(let i=0;i<4;i++){const j=(i+1)%4;quad(a[i],a[j],z[j],z[i],c)}quad(a[3],a[2],a[1],a[0],c);quad(z[0],z[1],z[2],z[3],c)},
  hx=h=>{const c=new T3.Color(h);return[c.r,c.g,c.b]},con=sn?hx(0xdfe6ee):hx(0x9a9a96),fas=hx(0x77797a),rl=b.pyl?hx(0xd5dade):hx(0x2f5a4a),st=hx(0xeef1f3),N=Math.max(4,Math.ceil(b.l/90));
  for(const k of[-1,1]){const a=b.w-1,z=b.w+17;for(let i=0;i<N;i++){const t=b.l*i/N,u=b.l*(i+1)/N;beam(P(t,k*(a+z)/2,1),P(u,k*(a+z)/2,1),z-a,2.6,con);for(const y of[6,10,14.5])beam(P(t,k*(z-1),y),P(u,k*(z-1),y),y>14?1.5:.8,y>14?1.3:.8,rl)}for(let t=0;t<=b.l;t+=15)beam(P(t,k*(z-1),2),P(t,k*(z-1),14.5),1.2,1.2,rl)}
  /* nosná konstrukce: komorový nosník s náběhy nad pilíři, mostní opěry a pilíře až do řeky */
  {const S=b.w+18,W=(t,s)=>{const p=P(t,s,0);return this.wy(p[0],p[2])},PR=b.pyl?[.3,.64,.86]:b.l>600?[.2,.4,.6,.8]:[.25,.5,.75],PT=PR.map(f=>f*b.l),dk=hx(0x5d5e5f),pc=hx(sn?0xa9adb0:0xa39f96),pd=hx(0x6f6c65),NN=N*3,
   dp=t=>{let m=1e9;for(const p of[0,...PT,b.l])m=Math.min(m,Math.abs(t-p));const u=Math.max(0,1-m/75);return-11-13*u*u};
   for(let i=0;i<NN;i++){const t=b.l*i/NN,u=b.l*(i+1)/NN,a=dp(t),c=dp(u),I=S-26;for(const k of[-1,1]){quad(P(t,k*S,2),P(u,k*S,2),P(u,k*S,-7),P(t,k*S,-7),fas);quad(P(t,k*S,-7),P(u,k*S,-7),P(u,k*I,-9),P(t,k*I,-9),dk);quad(P(t,k*I,-9),P(u,k*I,-9),P(u,k*I,c),P(t,k*I,a),pc)}quad(P(t,-I,a),P(u,-I,c),P(u,I,c),P(t,I,a),dk)}
   for(const e of[0,b.l]){const n=8;for(let i=0;i<n;i++){const s=-S-40+(2*S+80)*i/n,q=-S-40+(2*S+80)*(i+1)/n;quad(P(e,s,-1.5),P(e,q,-1.5),P(e,q,W(e,q)-3),P(e,s,W(e,s)-3),pc)}}
   /* pilíř: hlavice, dřík se zaobleným čelem, patka u hladiny */
   const ring=(t,L,w)=>{const o=[];for(let i=0;i<=6;i++){const a=-Math.PI/2+Math.PI*i/6;o.push([t+Math.sin(a)*w,L+Math.cos(a)*w*1.5])}for(let i=0;i<=6;i++){const a=Math.PI/2+Math.PI*i/6;o.push([t+Math.sin(a)*w,-L+Math.cos(a)*w*1.5])}return o},
    prism=(t,L0,w0,y0,L1,w1,y1,c,top)=>{const A=ring(t,L0,w0),B=ring(t,L1,w1),n=A.length;for(let i=0;i<n;i++){const j=(i+1)%n;quad(P(...A[i],y0),P(...A[j],y0),P(...B[j],y1),P(...B[i],y1),c)}if(top)for(let i=1;i<n-1;i++)quad(P(...A[0],y0),P(...A[i],y0),P(...A[i+1],y0),P(...A[i+1],y0),c)};
   PT.forEach((t,i)=>{const w=W(t,0),big=b.pyl&&!i,L=big?S-10:S-52,q=big?17:10;prism(t,L+4,q+4,-20,L+4,q+4,-29,pc);prism(t,L,q,-29,L+3,q+2,w+7,pc);prism(t,L+12,q+9,w+7,L+12,q+9,w-4,pd,1)});
   /* voda pod mostem */const wp=[],wu=[],M=14,K=6,X0=-60,XL=b.l+120,E2=b.w+15;for(let i=0;i<M;i++)for(let j=0;j<K;j++){const t=X0+XL*i/M,u=X0+XL*(i+1)/M,s=-E2+2*E2*j/K,r=-E2+2*E2*(j+1)/K;for(const[a,c]of[[t,s],[t,r],[u,s],[t,r],[u,r],[u,s]]){const p=P(a,c,0);wp.push(p[0],this.wy(p[0],p[2]),p[2]);wu.push(p[0]/T,p[2]/T)}}
   const wg=new T3.BufferGeometry();wg.setAttribute('position',new T3.Float32BufferAttribute(wp,3));wg.setAttribute('uv',new T3.Float32BufferAttribute(wu,2));wg.setAttribute('normal',new T3.Float32BufferAttribute(wp.map((v,i)=>i%3===1?1:0),3));const wm=new T3.Mesh(wg,R.waterMat());wm.userData.brg=1;grp.add(wm)}
  if(b.pyl){/* šikmý pylon a dvě roviny lan */const H=430,tb=b.l*.3,tt=tb-105,S=b.w+17,top=k=>P(tt,k*13,H),leg=(k,f)=>{const A=P(tb,k*S,-30),B=top(k);return[A[0]+(B[0]-A[0])*f,A[1]+(B[1]-A[1])*f,A[2]+(B[2]-A[2])*f]};
   for(const k of[-1,1]){for(let i=0;i<8;i++)beam(leg(k,i/8),leg(k,(i+1)/8),19-i*.9,24-i*1.1,st);for(let i=0;i<13;i++)beam(leg(k,.99-i*.026),P(tb+(b.l-tb-14)*(1-i/14),k*(b.w+14),2),1.5,1.5,st);for(let i=0;i<5;i++)beam(leg(k,.98-i*.05),P(8+i*tb*.13,k*(b.w+14),2),1.7,1.7,st)}
   for(const f of[.34,.62,.86,1])beam(leg(-1,f),leg(1,f),9,11,st)}
  const g=new T3.BufferGeometry();g.setAttribute('position',new T3.Float32BufferAttribute(pos,3));g.setAttribute('normal',new T3.Float32BufferAttribute(nor,3));g.setAttribute('color',new T3.Float32BufferAttribute(col,3));const m=new T3.Mesh(g,this.mat());m.userData.brg=1;grp.add(m);
  /* hladina přesně k okraji mostu */{const p=[],uv=[];for(let i=0;i<b.wq.length;i+=3){const O=this.clip(b,i);for(let j=1;j+1<O.length;j++)for(const q of[O[0],O[j],O[j+1]]){p.push(q[0],this.wy(q[0],q[1]),q[1]);uv.push(q[0]/T,q[1]/T)}}
   if(p.length){const w=new T3.BufferGeometry();w.setAttribute('position',new T3.Float32BufferAttribute(p,3));w.setAttribute('uv',new T3.Float32BufferAttribute(uv,2));w.computeVertexNormals();const q=new T3.Mesh(w,R.waterMat());q.userData.brg=1;grp.add(q)}}
  /* tabule se jménem mostu na obou koncích */if(b.n!=='MOST'){const c=document.createElement('canvas');c.width=512;c.height=128;const x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,512,128);x.strokeStyle='#1b1b1b';x.lineWidth=8;x.strokeRect(8,8,496,112);x.fillStyle='#111';x.textAlign='center';x.textBaseline='middle';x.font='700 54px Oswald, sans-serif';x.fillText(b.n,256,46);x.font='600 34px Oswald, sans-serif';x.fillText('Labe',256,94);const tx=new T3.CanvasTexture(c);tx.colorSpace=T3.SRGBColorSpace;const M=new T3.MeshLambertMaterial({map:tx,side:T3.DoubleSide});for(const e of[0,1]){const q=new T3.Mesh(new T3.PlaneGeometry(46,11.5),M),k=e?1:-1,p=P(e?b.l-6:6,k*(b.w+15),24);q.position.set(...p);q.rotation.y=Math.atan2(b.ux,b.uy)+(e?0:Math.PI);q.userData.brg=1;grp.add(q)}}}};
window.BRG=BRG;
