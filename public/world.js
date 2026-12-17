/* ---------- Otevřený svět: krajina Ústeckého kraje kolem detailního města ---------- */
const WLD={init:false,kp:null,bb:null,ck:'',houses:[],lastIn:null,msgT:0,town:'',cs:2000};
function wldKP(){if(WLD.kp||typeof GEO!=='function'||typeof KRAJ==='undefined')return WLD.kp;WLD.kp=KRAJ.map(([la,lo])=>GEO(la,lo));let a=1e18,b=1e18,c=-1e18,d=-1e18;for(const q of WLD.kp){a=Math.min(a,q.x);b=Math.min(b,q.y);c=Math.max(c,q.x);d=Math.max(d,q.y)}WLD.bb=[a,b,c,d];
 WLD.towns=KTOWNS.map(([n,la,lo,s])=>{const q=GEO(la,lo);return{n,x:q.x,y:q.y,s,r:s>=3?0:s===2?16000:7500,city:q.x>0&&q.y>0&&q.x<MAPPX&&q.y<MAPPY}});return WLD.kp}
function inKraj(x,y){const P=wldKP();if(!P)return true;const b=WLD.bb;if(x<b[0]||x>b[2]||y<b[1]||y>b[3])return false;let ins=false;for(let i=0,j=P.length-1;i<P.length;j=i++){const A=P[i],B=P[j];if((A.y>y)!==(B.y>y)&&x<(B.x-A.x)*(y-A.y)/(B.y-A.y)+A.x)ins=!ins}return ins}
function inCity(x,y,m){m=m||0;return x>-m&&y>-m&&x<MAPPX+m&&y<MAPPY+m}
function wldRng(a,b){let s=(a*374761393+b*668265263)>>>0;return()=>{s=(s+0x6D2B79F5)>>>0;let t=s;t=Math.imul(t^t>>>15,t|1);t^=t+Math.imul(t^t>>>7,t|61);return((t^t>>>14)>>>0)/4294967296}}
function wldNoise(x,y){const h=(a,b)=>wldRng(a,b)(),xi=Math.floor(x),yi=Math.floor(y),fx=x-xi,fy=y-yi,s=t=>t*t*(3-2*t),u=s(fx),v=s(fy);return(h(xi,yi)*(1-u)+h(xi+1,yi)*u)*(1-v)+(h(xi,yi+1)*(1-u)+h(xi+1,yi+1)*u)*v}

function wldFieldTex(){const N=1024,c=document.createElement('canvas');c.width=c.height=N;const g=c.getContext('2d'),r=wldRng(7,11);g.fillStyle='#3d5a2a';g.fillRect(0,0,N,N);
 const C=['#4d6b2e','#5b7a33','#6e7f3a','#8a8a45','#7a6a3a','#3f6030','#56742f','#9a8f4f','#4a5f2c','#665a34'];
 const cut=(x,y,w,h,d)=>{if(d>5||w*h<9000&&d>2){g.fillStyle=C[r()*C.length|0];g.fillRect(x+2,y+2,w-4,h-4);g.globalAlpha=.18;g.strokeStyle='#2a3a1c';g.lineWidth=1;const hz=r()<.5;for(let k=6;k<(hz?h:w);k+=7){g.beginPath();if(hz){g.moveTo(x+3,y+k);g.lineTo(x+w-3,y+k)}else{g.moveTo(x+k,y+3);g.lineTo(x+k,y+h-3)}g.stroke()}g.globalAlpha=1;return}
  if(w>h){const s=w*(.35+r()*.3);cut(x,y,s,h,d+1);cut(x+s,y,w-s,h,d+1)}else{const s=h*(.35+r()*.3);cut(x,y,w,s,d+1);cut(x,y+s,w,h-s,d+1)}};cut(0,0,N,N,0);
 g.strokeStyle='#6b6450';g.lineWidth=5;g.beginPath();g.moveTo(0,N*.37);g.bezierCurveTo(N*.3,N*.3,N*.6,N*.5,N,N*.42);g.moveTo(N*.62,0);g.bezierCurveTo(N*.55,N*.4,N*.7,N*.7,N*.66,N);g.stroke();
 const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=4;return t}

function wldInit(){if(WLD.init||typeof R3==='undefined'||!R3.ok||!R3.scene||!wldKP())return;WLD.init=true;const T3=THREE,S=R3.scene;
 // ground
 WLD.P=4800;const n=8,gs=WLD.P*n,tx=wldFieldTex();tx.repeat.set(n,n);const gm=new T3.MeshLambertMaterial({map:tx,color:0xb8c4a8});
 gm.userData.noTerr=true;WLD.gnd=new T3.Mesh(new T3.PlaneGeometry(gs,gs),gm);WLD.gnd.rotation.x=-Math.PI/2;WLD.gnd.position.y=-2;WLD.gnd.renderOrder=-5;S.add(WLD.gnd);
 // instanced trees / houses
 const IM=(g,m,c)=>{const q=new T3.InstancedMesh(g,m,c);q.count=0;q.frustumCulled=false;S.add(q);return q};
 WLD.cr=IM(new T3.ConeGeometry(1,1,7).translate(0,.5,0),new T3.MeshLambertMaterial({color:0xffffff}),3200);
 WLD.tr=IM(new T3.CylinderGeometry(.12,.16,1,5).translate(0,.5,0),new T3.MeshLambertMaterial({color:0x4a3626}),3200);
 WLD.hb=IM(new T3.BoxGeometry(1,1,1).translate(0,.5,0),new T3.MeshLambertMaterial({color:0xffffff}),1800);
 WLD.hr=IM(new T3.ConeGeometry(.75,1,4).rotateY(Math.PI/4).translate(0,.5,0),new T3.MeshLambertMaterial({color:0xffffff}),1800);
 WLD.hw=IM(new T3.BoxGeometry(1,1,1).translate(0,.5,0),new T3.MeshBasicMaterial({color:0xffd27a}),1800);
 // kraj border wall
 {const P=WLD.kp,pos=[],uv=[],H=900;let L=0;for(let i=0;i<P.length;i++){const A=P[i],B=P[(i+1)%P.length],l=Math.hypot(B.x-A.x,B.y-A.y);pos.push(A.x,0,A.y,B.x,0,B.y,B.x,H,B.y,A.x,0,A.y,B.x,H,B.y,A.x,H,A.y);const u0=L/600,u1=(L+l)/600;uv.push(u0,0,u1,0,u1,1,u0,0,u1,1,u0,1);L+=l}
  const g=new T3.BufferGeometry();g.setAttribute('position',new T3.Float32BufferAttribute(pos,3));g.setAttribute('uv',new T3.Float32BufferAttribute(uv,2));
  const c=document.createElement('canvas');c.width=64;c.height=128;const x=c.getContext('2d');const gr=x.createLinearGradient(0,128,0,0);gr.addColorStop(0,'rgba(255,204,26,.75)');gr.addColorStop(.25,'rgba(255,170,30,.35)');gr.addColorStop(1,'rgba(255,120,40,0)');x.fillStyle=gr;x.fillRect(0,0,64,128);x.globalCompositeOperation='destination-out';x.fillStyle='rgba(0,0,0,.45)';for(let k=-128;k<128;k+=32){x.beginPath();x.moveTo(k,128);x.lineTo(k+16,128);x.lineTo(k+16+128,0);x.lineTo(k+128,0);x.fill()}
  const t=new T3.CanvasTexture(c);t.wrapS=T3.RepeatWrapping;WLD.wall=new T3.Mesh(g,new T3.MeshBasicMaterial({map:t,transparent:true,depthWrite:false,side:T3.DoubleSide,fog:false,blending:T3.AdditiveBlending}));WLD.wall.frustumCulled=false;S.add(WLD.wall)}
 // town labels
 WLD.lab=[];for(const tw of WLD.towns){if(tw.city)continue;const c=document.createElement('canvas');c.width=512;c.height=128;const x=c.getContext('2d');x.font='64px Bangers, Impact, sans-serif';x.textAlign='center';x.lineWidth=10;x.strokeStyle='#000';x.fillStyle='#ffcc1a';x.strokeText(tw.n.toUpperCase(),256,84);x.fillText(tw.n.toUpperCase(),256,84);
  const sp=new T3.Sprite(new T3.SpriteMaterial({map:new T3.CanvasTexture(c),transparent:true,depthWrite:false,fog:false}));const k=tw.s>=2?1.6:1;sp.scale.set(2400*k,600*k,1);sp.position.set(tw.x,1500,tw.y);sp.visible=false;S.add(sp);WLD.lab.push({sp,tw})}}

function wldCells(px,py){const cs=WLD.cs,R=3,cx0=Math.floor(px/cs),cy0=Math.floor(py/cs),key=cx0+','+cy0;if(key===WLD.ck)return;WLD.ck=key;
 const M=new THREE.Matrix4(),Q=new THREE.Quaternion(),V=new THREE.Vector3(),SC=new THREE.Vector3(),C=new THREE.Color(),Y=new THREE.Vector3(0,1,0);
 let nt=0,nh=0,nw=0;const H=[];const tree=(x,y,s,r)=>{if(nt>=3200)return;Q.identity();M.compose(V.set(x,0,y),Q,SC.set(14*s,46*s,14*s));WLD.tr.setMatrixAt(nt,M);M.compose(V.set(x,10*s,y),Q,SC.set(17*s,52*s,17*s));WLD.cr.setMatrixAt(nt,M);WLD.cr.setColorAt(nt,C.setHSL(.26+r()*.08,.45,.16+r()*.08));nt++};
 const house=(x,y,a,w,d,h,col,roof,r)=>{if(nh>=1800)return;Q.setFromAxisAngle(Y,a);M.compose(V.set(x,0,y),Q,SC.set(w,h,d));WLD.hb.setMatrixAt(nh,M);WLD.hb.setColorAt(nh,C.set(col));if(roof){M.compose(V.set(x,h,y),Q,SC.set(w*1.05,h*.6,d*1.05));WLD.hr.setMatrixAt(nh,M);WLD.hr.setColorAt(nh,C.set(roof))}else{M.compose(V.set(x,h,y),Q,SC.set(0,0,0));WLD.hr.setMatrixAt(nh,M)}
  if(nw<1800&&r()<.55){M.compose(V.set(x+Math.cos(a)*(w/2+.6),h*.35,y-Math.sin(a)*(w/2+.6)),Q,SC.set(1,h*.22,Math.min(d*.5,14)));WLD.hw.setMatrixAt(nw++,M)}H.push({x,y,r:Math.max(w,d)*.6});nh++};
 for(let gy=cy0-R;gy<=cy0+R;gy++)for(let gx=cx0-R;gx<=cx0+R;gx++){const x0=gx*cs,y0=gy*cs,mx=x0+cs/2,my=y0+cs/2;if(inCity(mx,my,cs*.5)||!inKraj(mx,my))continue;const r=wldRng(gx*7+3,gy*13+5);
  let tn=null,td=1e9;for(const tw of WLD.towns){if(tw.city)continue;const d=Math.hypot(tw.x-mx,tw.y-my);if(d<tw.r&&d/tw.r<td){td=d/tw.r;tn=tw}}
  if(tn){const k=1-td,nh2=Math.round(8+k*34);const big=tn.s>=2&&k>.45;for(let i=0;i<nh2;i++){const x=x0+r()*cs,y=y0+r()*cs;if(big&&r()<.35)house(x,y,(r()*4|0)*Math.PI/2,90+r()*60,34,70+r()*90,['#8a8f99','#9a8f86','#7b7f86','#a3a08f'][r()*4|0],null,r);else house(x,y,(r()*4|0)*Math.PI/2+r()*.2,34+r()*20,28+r()*14,22+r()*16,['#d9cdb4','#e8dfc8','#c9b79a','#ddd2c0','#b8a890'][r()*5|0],['#8a3d2c','#6b2f24','#4a4a52','#7a4a30'][r()*4|0],r)}for(let i=0;i<6;i++)tree(x0+r()*cs,y0+r()*cs,.8+r()*.5,r);continue}
  const f=wldNoise(gx*.33,gy*.33);const nt2=f>.58?Math.round(30+(f-.58)*220):Math.round(r()*6);for(let i=0;i<nt2;i++)tree(x0+r()*cs,y0+r()*cs,.8+r()*.7,r);
  if(f<.5&&r()<.1){const vx=x0+cs*(.25+r()*.5),vy=y0+cs*(.25+r()*.5),n=6+r()*10|0;for(let i=0;i<n;i++)house(vx+(r()-.5)*700,vy+(r()-.5)*700,(r()*4|0)*Math.PI/2,32+r()*16,26+r()*12,20+r()*12,['#d9cdb4','#e8dfc8','#c9b79a'][r()*3|0],['#8a3d2c','#6b2f24','#7a4a30'][r()*3|0],r)}}
 for(const[m,c]of[[WLD.tr,nt],[WLD.cr,nt],[WLD.hb,nh],[WLD.hr,nh],[WLD.hw,nw]]){m.count=c;m.instanceMatrix.needsUpdate=true;if(m.instanceColor)m.instanceColor.needsUpdate=true}WLD.houses=H}

function wldTick(w,dt){if(!WLD.init){wldInit();if(!WLD.init)return}const p=w.player||w.cam;if(!p)return;
 WLD.gnd.position.x=Math.round(p.x/WLD.P)*WLD.P;WLD.gnd.position.z=Math.round(p.y/WLD.P)*WLD.P;
 const out=!inCity(p.x,p.y,-200);wldCells(p.x,p.y);
 for(const L of WLD.lab){const d=Math.hypot(L.tw.x-p.x,L.tw.y-p.y);L.sp.visible=d<26000;if(L.sp.visible)L.sp.material.opacity=Math.min(1,(26000-d)/6000)}
 WLD.msgT-=dt;
 if(p&&w.player===p){// kraj border
  if(!inKraj(p.x,p.y)){if(p.air){const P=WLD.bb,cx=(P[0]+P[2])/2,cy=(P[1]+P[3])/2,ta=Math.atan2(cy-p.y,cx-p.x);p.a+=clamp(wrapA(ta-p.a),-1,1)*dt*1.8}else if(WLD.lastIn){p.x=WLD.lastIn.x;p.y=WLD.lastIn.y;p.vx=-(p.vx||0)*.3;p.vy=-(p.vy||0)*.3;p.v=0}
   if(WLD.msgT<=0){WLD.msgT=4;floatMsg('🚧 HRANICE ÚSTECKÉHO KRAJE — DÁL TO NEJDE',2)}}else WLD.lastIn={x:p.x,y:p.y};
  // houses collision for cars outside the city
  if(out&&!p.air){for(const h of WLD.houses){const dx=p.x-h.x,dy=p.y-h.y,d=Math.hypot(dx,dy),m=h.r+16;if(d<m&&d>.01){p.x=h.x+dx/d*m;p.y=h.y+dy/d*m;const vn=((p.vx||0)*dx+(p.vy||0)*dy)/d;if(vn<0){p.vx-=vn*dx/d*1.5;p.vy-=vn*dy/d*1.5;if(Math.abs(vn)>120&&typeof shake==='function')shake(4)}}}}
  // town greeting
  let tn='';for(const tw of WLD.towns){if(Math.hypot(tw.x-p.x,tw.y-p.y)<(tw.r||9000)*.7){tn=tw.n;break}}if(tn&&tn!==WLD.town&&out&&typeof toast==='function')toast('🏘 '+tn.toUpperCase());if(out||!tn)WLD.town=tn}}

/* minimap overlay (screen space after restore) */
function wldMini(g,p,k,W){const P=wldKP();if(!P)return;const cx=W/2-p.x*MS*k,cy=W/2-p.y*MS*k;g.save();g.beginPath();g.rect(0,0,W,W);g.clip();g.strokeStyle='#ffcc1a';g.lineWidth=2.5;g.setLineDash([6,4]);g.beginPath();P.forEach((q,i)=>{const x=cx+q.x*MS*k,y=cy+q.y*MS*k;i?g.lineTo(x,y):g.moveTo(x,y)});g.closePath();g.stroke();g.setLineDash([]);
 g.font='700 11px Oswald, sans-serif';g.textAlign='center';for(const tw of WLD.towns||[]){if(tw.city)continue;const x=cx+tw.x*MS*k,y=cy+tw.y*MS*k;if(x<-40||y<-20||x>W+40||y>W+20)continue;g.fillStyle='#ffcc1a';g.beginPath();g.arc(x,y,4,0,7);g.fill();g.lineWidth=3;g.strokeStyle='#000';g.strokeText(tw.n,x,y-7);g.fillStyle='#fff';g.fillText(tw.n,x,y-7)}g.restore()}
