/* Významné stavby Ústí podle skutečnosti. Obrysy: map/landmarks.js (tools/landmarks.py, © OpenStreetMap contributors).
   LM.house() přidá domu věž, hrázdění a další detaily, LM.tick() jezdí lanovkou na Větruši. */
const LM={
 LOOK:{vet:{fk:'plaster',tc:[1.12,.66,.16],slate:1,rt:[.8,.8,.84],shop:0,yd:0},vethotel:{fk:'plaster2',tc:[1.2,1,.68],slate:1,rt:[.9,.9,.94],shop:0,yd:0},lanovka:{fk:'modern',tc:[.8,.84,.88],shop:0,yd:0}},
 /* příjezd k Větruši je úzká ulička */
 init(u){for(const e of u.edges)if(e[2].some(q=>Math.hypot(q[0]*60-26037,q[1]*60-100848)<5))e[3]=1},
 /* kvádr nebo komolý jehlan natočený o úhel; o=výstup s barvami ve vrcholech */
 fr(o,x,z,a,w0,d0,y0,w1,d1,y1,c,top){const ca=Math.cos(a),sa=Math.sin(a),P=(u,v,y)=>[x+u*ca-v*sa,y,z+u*sa+v*ca],A=[P(-w0,-d0,y0),P(w0,-d0,y0),P(w0,d0,y0),P(-w0,d0,y0)],B=[P(-w1,-d1,y1),P(w1,-d1,y1),P(w1,d1,y1),P(-w1,d1,y1)],f=(p,q,r,s)=>{const U=[q[0]-p[0],q[1]-p[1],q[2]-p[2]],V=[s[0]-p[0],s[1]-p[1],s[2]-p[2]];let n=[U[1]*V[2]-U[2]*V[1],U[2]*V[0]-U[0]*V[2],U[0]*V[1]-U[1]*V[0]],l=Math.hypot(...n)||1;n=n.map(k=>k/l);o.pos.push(...p,...q,...r,...p,...r,...s);for(let k=0;k<6;k++){o.nor.push(...n);o.col.push(...c)}o.uv.push(0,0,1,0,1,1,0,0,1,1,0,1)};
  for(let i=0;i<4;i++){const j=(i+1)%4;f(A[j],A[i],B[i],B[j])}if(top!==0)f(B[3],B[2],B[1],B[0]);if(y0>2&&(w0>w1+.01||top===2))f(A[0],A[1],A[2],A[3])},
 C:{or:[.95,.4,.035],wh:[.86,.84,.78],dk:[.075,.08,.1],ro:[.12,.125,.145],gn:[.2,.32,.29],wd:[.17,.095,.055]},
 house(h,o){const q=o.PB('plain');if(h.lm==='vet'){this.timber(h,q,o.H);if(!window.LMK)this.tower(q)}else if(h.lm==='lanovka'){const f=(...a)=>this.fr(q,...a);/* střecha a otevřené čelo k městu */f(26200,100655,.135,82,24,o.H,84,26,o.H+4,[.3,.33,.37]);f(26192,100624,.135,30,2.4,6,30,2.4,o.H-4,this.C.dk)}},
 /* horní patro: tmavé hrázdění; nároží s bílou bosáží, bílá římsa nad přízemím */
 timber(h,q,H){const C=this.C;for(const e of h.e){if(e[4]==='p')continue;const L=Math.hypot(e[2]-e[0],e[3]-e[1]);if(L<13)continue;const ux=(e[2]-e[0])/L,uz=(e[3]-e[1])/L,nx=uz,nz=-ux,a=Math.atan2(uz,ux),b=(s,w,y0,y1,d,c)=>this.fr(q,e[0]+ux*s+nx*d/2,e[1]+uz*s+nz*d/2,a,w,d/2+.2,y0,w,d/2+.2,y1,c,2);
   const F=H/3,y=2*F,n=Math.max(1,Math.round(L/(F*.78)));b(L/2,L/2+1.5,F-1.5,F+1.5,1.8,C.wh);b(L/2,L/2+1.6,y-2.2,y+1.6,2.6,C.wd);b(L/2,L/2+1.6,H-4,H+.5,2.8,C.wd);b(L/2,L/2,y+7,y+8.6,1.5,C.wd);
   for(let i=0;i<=n;i++)b(Math.min(L-1.2,Math.max(1.2,i*L/n)),1.3,y,H,1.9,C.wd);
   /* vzpěry pod okny */for(let i=0;i<n;i++){const s=(i+.5)*L/n,w=L/n*.42;for(const k of[-1,1]){const m=5;for(let t=0;t<m;t++){const u=-w+2*w*(t+.5)/m;b(s+u*k,w/m+.5,y+1.6+5.6*t/m,y+1.6+5.6*(t+1)/m+.8,1.4,C.wd)}}}
   if(L>28)for(let k=0;k<9;k++){const w=k%2?3.2:5;b(w,w,3+k*7,8+k*7,1.3,C.wh);b(L-w,w,3+k*7,8+k*7,1.3,C.wh)}}},
 tower(q){const C=this.C,X=26284,Z=100754,A=-.105,W=17,f=(...a)=>this.fr(q,...a),ca=Math.cos(A),sa=Math.sin(A);
  const face=(k,u,w,y0,y1,d,c,t)=>{/* deska na stěně k: u podél, d vysazení */const a=A+k*Math.PI/2,R=(t||W)+d/2-.3;f(X+Math.cos(a)*u+Math.sin(a)*R,Z+Math.sin(a)*u-Math.cos(a)*R,a,w,d/2+.3,y0,w,d/2+.3,y1,c,2)};
  f(X,Z,A,W,W,0,W,W,184,C.or,0);f(X,Z,A,W+1.2,W+1.2,0,W+1.2,W+1.2,9,[.32,.29,.27]);
  for(let k=0;k<4;k++){face(k,0,W+1,50,53,1.6,C.wh);face(k,0,W+1,170,172.5,1.4,C.wh);
   for(const s of[-1,1])for(let i=0;i<9;i++)face(k,s*(W-(i%2?2.4:3.6)),i%2?2.4:3.6,60+i*12,63.6+i*12,1,C.wh);
   /* okno se štítem, úzké okno, kulaté okno, střílny */
   face(k,0,6.4,60,83,1,C.wh);face(k,0,4.7,62,81,1.5,C.dk);face(k,0,.5,62,81,2,C.wh);face(k,0,4.7,74,75,2,C.wh);for(let i=0;i<5;i++)face(k,0,7.6-i*1.5,83+i*1.5,84.6+i*1.5,2,i>2?C.or:C.wh);
   face(k,0,4,100,119,1,C.wh);face(k,0,2.3,102,117,1.5,C.dk);
   for(const[r,d,c]of[[6,1,C.wh],[3.8,1.5,C.dk]])for(let i=0;i<8;i++){const y=-r+2*r*(i+.5)/8;face(k,0,Math.sqrt(r*r-y*y),137+y-r/8,137+y+r/8,d,c)}
   for(const s of[-6,6])face(k,s,1.3,155,164,.8,C.dk);
   /* ochoz: krakorce, velké obloukové okno */for(let i=-2;i<=2;i++)face(k,i*7,1.6,178,186,3,C.or);
   const G=W+4.5;face(k,0,G+1,190,192.4,1.6,C.wh,G);face(k,0,8.2,196,214.6,.9,C.wh,G);for(let i=0;i<5;i++)face(k,0,i<3?6.8:i===3?5.8:3.8,197+i*3.3,200.4+i*3.3,1.4,C.dk,G);for(const s of[-3.4,0,3.4])face(k,s,.45,197,212,1.9,C.wh,G);
   /* nárožní věžičky se zelenou kupolkou */const t=A+k*Math.PI/2+Math.PI/4,R=G*1.414-1,x=X+Math.cos(t)*R,z=Z+Math.sin(t)*R;
   for(const r of[0,Math.PI/4]){f(x,z,A+r,1.5,1.5,176,6.2,6.2,188,C.or);f(x,z,A+r,6.2,6.2,188,6.2,6.2,217,C.or);f(x,z,A+r,6.9,6.9,190,6.9,6.9,192.4,C.wh);f(x,z,A+r,7.2,7.2,215.5,7.2,7.2,218.5,C.wh);f(x,z,A+r,6.4,6.4,218.5,4.8,4.8,223,C.gn);f(x,z,A+r,4.8,4.8,223,.5,.5,227,C.gn);f(x,z,A+r,6.4,2.2,199,6.4,2.2,211,C.dk)}
  }
  f(X,Z,A,W,W,182,W+4.5,W+4.5,189,C.or);f(X,Z,A,W+4.5,W+4.5,189,W+4.5,W+4.5,217,C.or);f(X,Z,A,W+6.6,W+6.6,217,W+6.6,W+6.6,220,C.wh);
  /* prohnutá břidlicová střecha, lucerna, cibulka */
  let p=[W+5.4,220];for(const r of[[15,236],[10.5,252],[7.4,268],[6,276]]){f(X,Z,A,p[0],p[0],p[1],r[0],r[0],r[1],C.ro);p=r}
  f(X,Z,A,6.8,6.8,276,6.8,6.8,278,C.ro);f(X,Z,A,5,5,278,5,5,290,C.ro);for(let k=0;k<4;k++)face(k,0,2,280,288,.5,[.45,.5,.55],5);f(X,Z,A,7,7,290,6.2,6.2,293,C.ro);f(X,Z,A,6.2,6.2,293,4.4,4.4,302,C.ro);f(X,Z,A,4.4,4.4,302,1,1,307,C.gn);f(X,Z,A,.5,.5,307,.4,.4,318,C.ro);f(X,Z,A,1.6,1.6,309,1.6,1.6,312,C.gn);
  /* opěráky u paty */for(const s of[-1,1])f(X+sa*(W+4)+ca*s*11,Z-ca*(W+4)+sa*s*11,A,3,8,0,3,1.5,44,C.or)},
 /* --- kabinová lanovka: skutečná trasa OC Forum -> Větruše, dvě kabiny proti sobě --- */
 A:[26426,98556],B:[26192,100640],
 pt(t,s){const A=this.A,B=this.B,dx=B[0]-A[0],dy=B[1]-A[1],L=Math.hypot(dx,dy);return[A[0]+dx*t-dy/L*s,this.ya+(this.yb-this.ya)*t-26*4*t*(1-t),A[1]+dy*t+dx/L*s]},
 make(R){const T3=THREE,g=new T3.Group(),mat=(M,o)=>{const m=new M(o);m.userData.noTerr=true;return m};/* podlaha dolní stanice leží na střeše obchodního centra */const fb=BLK.L.flatMap(b=>b.h).find(h=>h.o==='4'&&h.s==='Bílinská'&&h.x+h.w>26426&&h.x<26426&&h.y+h.h>98480),fl=fb?TERR.h(fb.x+fb.w/2,fb.y+fb.h/2)+fb.H+5:TERR.h(...this.A)+123;this.ya=fl+40;this.yb=TERR.h(...this.B)+42;
  const v=[];for(const s of[-15,15])for(const[d,w]of[[-1.6,0],[1.6,0],[0,-5]])for(let i=0;i<40;i++){const a=this.pt(i/40,s+d),b=this.pt((i+1)/40,s+d);v.push(a[0],a[1]+w,a[2],b[0],b[1]+w,b[2])}
  const lg=new T3.BufferGeometry();lg.setAttribute('position',new T3.Float32BufferAttribute(v,3));g.add(new T3.LineSegments(lg,mat(T3.LineBasicMaterial,{color:0x23262b})));
  const M=mat(T3.MeshLambertMaterial,{vertexColors:true}),mesh=f=>{const q={pos:[],nor:[],uv:[],col:[]};f(q);const b=new T3.BufferGeometry();for(const[k,a,n]of[['position',q.pos,3],['normal',q.nor,3],['color',q.col,3]])b.setAttribute(k,new T3.Float32BufferAttribute(a,n));return new T3.Mesh(b,M)};
  const an=Math.atan2(this.B[1]-this.A[1],this.B[0]-this.A[0]);this.cab=[-15,15].map(s=>{const m=mesh(q=>{const f=(...a)=>this.fr(q,...a),k=[.72,.1,.08],gl=[.1,.14,.18];f(0,0,0,12,8,-34,13,8.6,-26,k);f(0,0,0,13,8.6,-26,12.4,8,-17,gl);f(0,0,0,12.6,8.2,-17,11,7,-14,[.8,.8,.8]);for(const x of[-12.6,-4,4,12.6])for(const z of[-8.4,8.4])f(x,z,0,.6,.5,-26,.6,.5,-17,k);f(0,0,0,.9,.9,-14,.9,.9,-1,[.2,.21,.23]);f(0,0,0,8,1.6,-1.5,8,1.6,1,[.25,.26,.29],2)});m.rotation.y=-an;m.userData.s=s;g.add(m);return m});
  /* dolní stanice: prosklená krabice na střeše obchodního centra */g.add(mesh(q=>{const f=(...a)=>this.fr(q,...a),x=26428,z=98518,gr=[.5,.52,.55],gl=[.16,.22,.27],wh=[.75,.77,.8];f(x,z,0,42,42,fl-5,42,42,fl,gr,2);f(x,z-38,0,38,1,fl,38,1,fl+50,gl);for(const u of[-39,39]){f(x+u,z,0,1,38,fl,1,38,fl+50,gl);for(let i=0;i<5;i++)f(x+u*1.02,z-37+i*18.5,0,1,1,fl,1,1,fl+50,wh)}f(x,z+38,0,40,1.2,fl,40,1.2,fl+4,wh,2);f(x,z,0,45,46,fl+50,45,46,fl+55,[.3,.33,.37],2);f(x,z+45.5,0,45,.8,fl+49,45,.8,fl+56,[.72,.1,.08],2)}));
  g.traverse(o=>{o.frustumCulled=false});this.g=g;this.ver=TERR.d;R.scene.add(g)},
 tick(R,w,dt){const P=w.player;if(!P||!window.TERR||TERR.on&&!TERR.ready)return;const D=Math.hypot(P.x-26310,P.y-99600)<4200;if(this.g&&this.ver!==TERR.d){R.scene.remove(this.g);this.g.traverse(o=>{if(o.geometry)o.geometry.dispose()});this.g=null}if(!D){if(this.g)this.g.visible=false;return}if(!this.g)this.make(R);this.g.visible=true;
  /* 50 s jízda, 12 s ve stanici */const c=(performance.now()/1000)%124,u=c<50?c/50:c<62?1:c<112?1-(c-62)/50:0,t=u*u*(3-2*u);this.cab.forEach((m,i)=>{const k=i?1-t:t,p=this.pt(.012+k*.976,m.userData.s);m.position.set(...p)})}};
window.LM=LM;
