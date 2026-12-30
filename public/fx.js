/* Efekty: výbuchy (oheň + kouř + trosky + sežehlá zem), záblesk hlavně, stopa rakety. Jeden instancovaný billboard = jedno vykreslovací volání.
   Atlas 4×4: 0–9 ohnivá koule v čase, 10–13 kouř, 14 hvězda (hlaveň), 15 měkká záře. Kreslí se výpočtem, žádné soubory. */
(()=>{const T=()=>window.THREE,CELL=128,MAX=(typeof isTouch!=='undefined'&&isTouch)?110:240,touch=typeof isTouch!=='undefined'&&isTouch;
const P=[],D=[],SC=[];let mesh=null,deb=null,sco=null,tex=null,data=null,cell=0,seen=new WeakSet(),lt=0,cv=null;
const rr=(a,b)=>a+Math.random()*(b-a),h3=(x,y,z)=>{let n=Math.imul(x,374761393)+Math.imul(y,668265263)+Math.imul(z,1274126177)|0;n=Math.imul(n^n>>>13,1103515245);return((n^n>>>16)>>>0)/4294967295};
const sm=t=>t*t*(3-2*t),ns=(x,y,z)=>{const i=Math.floor(x),j=Math.floor(y),k=Math.floor(z),u=sm(x-i),v=sm(y-j),w=sm(z-k),L=(a,b,t)=>a+(b-a)*t;return L(L(L(h3(i,j,k),h3(i+1,j,k),u),L(h3(i,j+1,k),h3(i+1,j+1,k),u),v),L(L(h3(i,j,k+1),h3(i+1,j,k+1),u),L(h3(i,j+1,k+1),h3(i+1,j+1,k+1),u),v),w)},
 fb=(x,y,z)=>ns(x,y,z)*.52+ns(x*2.1,y*2.1,z*1.6)*.27+ns(x*4.3,y*4.3,z*2.2)*.14+ns(x*8.6,y*8.6,z*3)*.07,ss=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)};
const ramp=h=>h>.78?[1,.95,.72+.28*Math.min(1,(h-.78)*4)]:h>.5?[1,.52+.43*(h-.5)/.28,.12+.6*(h-.5)/.28]:h>.24?[.62+.38*(h-.24)/.26,.13+.39*(h-.24)/.26,.03+.09*(h-.24)/.26]:[.07+.55*Math.max(0,h)/.24,.06+.07*Math.max(0,h)/.24,.06-.03*Math.max(0,h)/.24];
function paint(c){const S=CELL*4,ox=(c%4)*CELL,oy=(c>>2)*CELL;for(let y=0;y<CELL;y++)for(let x=0;x<CELL;x++){const u=(x+.5)/CELL*2-1,v=(y+.5)/CELL*2-1,r=Math.hypot(u,v),o=((oy+y)*S+ox+x)*4;let C=[0,0,0],A=0;
  if(c<10){const f=c/9,n=fb(u*2.3+7,v*2.3+3-f*1.2,f*2.2+1),R=.5+.36*Math.sqrt(f),d=(1-r/R)*1.05+(n-.47)*1.9,heat=d*.95+.36-f*.95+(n-.5)*1.25;A=ss(0,.3,d)*(1-ss(.6,1,f)*.75);C=ramp(heat)}
  else if(c<14){const s=c*13.7,n=fb(u*2+s,v*2+s,s),n2=fb(u*4+s,v*4-s,s+5),d=(1-r/.8)*1.1+(n-.5)*1.7;A=ss(0,.55,d)*.85;const k=.34+(n2-.5)*.5+(-v)*.13;C=[k,k*.97,k*.95]}
  else if(c===14){const a=Math.atan2(v,u),sp=Math.pow(Math.abs(Math.cos(a*2.5+.4)),7)*.75+Math.pow(Math.abs(Math.cos(a*3.5+1.3)),12)*.4+.2,d=1-r/(sp+.05);A=ss(0,.45,d);C=ramp(.34+d*.6)}
  else{A=Math.pow(Math.max(0,1-r),2.2);C=[1,.86,.6]}
  A*=1-ss(.86,1,r);data[o]=Math.min(255,Math.max(0,C[0]*255));data[o+1]=Math.min(255,Math.max(0,C[1]*255));data[o+2]=Math.min(255,Math.max(0,C[2]*255));data[o+3]=Math.min(255,A*255)}}
function init(R){const T3=T();data=new Uint8Array(CELL*CELL*16*4);tex=new T3.DataTexture(data,CELL*4,CELL*4,T3.RGBAFormat);tex.magFilter=T3.LinearFilter;tex.minFilter=T3.LinearFilter;tex.colorSpace=T3.NoColorSpace;
 const step=()=>{const t=performance.now();while(cell<16&&performance.now()-t<9)paint(cell++);if(cell<16)setTimeout(step,45);else{tex.needsUpdate=true;FX3.ok=true}};setTimeout(step,1500);
 const g=new T3.InstancedBufferGeometry();g.setAttribute('position',new T3.BufferAttribute(new Float32Array([-.5,-.5,0,.5,-.5,0,.5,.5,0,-.5,.5,0]),3));g.setIndex([0,1,2,0,2,3]);const at=(n,k)=>{const a=new T3.InstancedBufferAttribute(new Float32Array(MAX*k),k);a.setUsage(T3.DynamicDrawUsage);g.setAttribute(n,a)};at('iP',4);at('iF',4);at('iC',4);g.instanceCount=0;
 const m=new T3.ShaderMaterial({uniforms:{t:{value:tex},uDead:typeof ZD!=="undefined"?ZD.u:{value:0}},transparent:true,depthWrite:false,blending:T3.CustomBlending,blendSrc:T3.OneFactor,blendDst:T3.OneMinusSrcAlphaFactor,
  vertexShader:'attribute vec4 iP,iF,iC;varying vec2 v0,v1;varying float vK;varying vec4 vC;varying float vG;vec2 cl(float f,vec2 u){return (vec2(mod(f,4.),floor(f/4.))+vec2(u.x,1.-u.y))*.25;}void main(){vec2 q=position.xy;vec2 u=clamp(q+.5,.01,.99);float c=cos(iF.x),s=sin(iF.x);vec4 mv=viewMatrix*vec4(iP.xyz,1.);mv.xy+=mat2(c,s,-s,c)*q*iP.w;mv.z+=iP.w*.18;float f=floor(iF.y);v0=cl(f,u);v1=cl(iF.z>.5?min(f+1.,9.):f,u);vK=fract(iF.y);vG=iF.w;vC=iC;vC.a*=mix(.1,1.,smoothstep(.5,2.,-mv.z/max(iP.w,1.)));gl_Position=projectionMatrix*mv;}',
  fragmentShader:'uniform float uDead;uniform sampler2D t;varying vec2 v0,v1;varying float vK;varying vec4 vC;varying float vG;void main(){vec4 x=mix(texture2D(t,v0),texture2D(t,v1),vK);float A=x.a*vC.a;if(A<.004)discard;vec3 c=pow(x.rgb,vec3(2.2))*vC.rgb;float gl=smoothstep(.25,.9,x.r)*vG;c*=mix(1.,.3+.7*min(1.,vG*2.),uDead);gl_FragColor=vec4(c*(1.+gl*.75),1.);\n#include <tonemapping_fragment>\n#include <colorspace_fragment>\ngl_FragColor=vec4(gl_FragColor.rgb*A,A*(1.-gl*.45));}'});
 m.userData.noTerr=true;mesh=new T3.Mesh(g,m);mesh.frustumCulled=false;mesh.renderOrder=6;R.scene.add(mesh);
 const dm=new T3.MeshLambertMaterial({color:0x2a2624});dm.userData.noTerr=true;deb=new T3.InstancedMesh(new T3.BoxGeometry(1,1,1),dm,60);deb.frustumCulled=false;deb.count=0;R.scene.add(deb);
 const c=document.createElement('canvas');c.width=c.height=128;const x=c.getContext('2d'),I=x.createImageData(128,128);for(let j=0;j<128;j++)for(let i=0;i<128;i++){const u=i/64-1,v=j/64-1,r=Math.hypot(u,v),n=fb(u*3+20,v*3+20,4),d=(1-r/.85)+(n-.5)*.9,o=(j*128+i)*4;I.data[o]=14;I.data[o+1]=11;I.data[o+2]=10;I.data[o+3]=225*ss(0,.5,d)*(1-ss(.85,1,r))}x.putImageData(I,0,0);cv=new T3.CanvasTexture(c);sco=[];const pg=new T3.PlaneGeometry(1,1).rotateX(-Math.PI/2);
 for(let i=0;i<8;i++){const q=new T3.Mesh(pg,new T3.MeshBasicMaterial({map:cv,transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-4,polygonOffsetUnits:-4}));q.visible=false;q.frustumCulled=false;q.renderOrder=2;R.scene.add(q);sco.push({q,t:0})}}
const gh=(x,y)=>{try{return TERR.on&&TERR.ready?TERR.h(x,y):0}catch(e){return 0}};
const add=o=>{if(P.length>=MAX)P.shift();P.push(o);return o};
function boom(b){const B=Math.min(2.4,Math.max(.8,b.big||1)),x=b.x,z=b.y,g=gh(x,z),y=g+(b.z||0),n=touch?4:7,air=(b.z||0)>60;
 add({k:3,x,y:y+20,z,s:170*B,e:110*B,t:0,l:.12,f:15,a:.8});
 for(let i=0;i<n;i++){const a=Math.random()*6.28,d=i?rr(8,26)*B:0;add({k:1,g,x:x+Math.cos(a)*d,y:y+rr(12,34)*B,z:z+Math.sin(a)*d,vx:Math.cos(a)*rr(10,45),vy:rr(22,60),vz:Math.sin(a)*rr(10,45),s:rr(34,50)*B,e:rr(80,120)*B,t:-i*.035,l:rr(.7,1.05),r:rr(0,6.28),w:rr(-.8,.8),a:1})}
 /* shora by černý mrak zakryl auto i zombíky */const top=typeof R3!=='undefined'&&R3.camMode==='top';for(let i=0;i<(top?3:touch?4:8);i++){const a=Math.random()*6.28;add({k:2,g,x:x+Math.cos(a)*rr(0,18)*B,y:y+rr(20,45)*B,z:z+Math.sin(a)*rr(0,18)*B,vx:Math.cos(a)*rr(4,16)+8,vy:rr(26,52),vz:Math.sin(a)*rr(4,16),s:rr(40,60)*B,e:rr(120,175)*B*(top?.7:1),t:-rr(.18,.5),l:top?rr(.9,1.3):rr(1.8,3),r:rr(0,6.28),w:rr(-.35,.35),f:10+(i&3),a:top?.26:.62,c:.55})}
 for(let i=0;i<(touch?7:13)&&D.length<60;i++){const a=Math.random()*6.28,s=rr(50,190)*B;D.push({x,y:y+12,z,vx:Math.cos(a)*s,vy:rr(90,230),vz:Math.sin(a)*s,s:[rr(2,6),rr(.8,2),rr(2,5)],r:[rr(0,6),rr(0,6),rr(0,6)],w:[rr(-9,9),rr(-9,9),rr(-9,9)],t:0,l:rr(1.2,2.2),hot:i%2===0,tr:0})}
 if(!air&&sco){let o=sco[0];for(const q of sco)if(q.t<o.t)o=q;o.t=14;o.q.position.set(x,1.1,z);o.q.rotation.y=Math.random()*6;o.q.scale.set(95*B,1,95*B)}}
let mzT=0;
const FX3=window.FX3={ok:false,P,D,add,render(R,w,dt){if(!mesh)init(R);if(!this.ok)return;dt=Math.min(dt||.016,.05);const T3=T();
  if(w!==this.w){this.w=w;P.length=0;D.length=0;for(const s of sco)s.t=0}
  if(w.booms)for(const b of w.booms)if(!seen.has(b)){seen.add(b);boom(b)}
  /* stopa rakety a granátu */const ck=R.camMode==='cockpit'&&(G.mode==='roam'||G.mode==='race');
  for(const b of w.bullets){if(!b.ex)continue;b.fxT=(b.fxT||0)-dt;if(b.fxT>0)continue;b.fxT=b.rk?.022:.06;const l=Math.hypot(b.vx,b.vy)||1,g=gh(b.x,b.y)+(b.z||0)+14;
   if(b.rk){add({k:1,x:b.x-b.vx/l*12,y:g,z:b.y-b.vy/l*12,s:15,e:9,t:0,l:.16,r:rr(0,6),a:1});add({k:2,x:b.x-b.vx/l*18,y:g,z:b.y-b.vy/l*18,vx:rr(-6,6),vy:rr(4,12),vz:rr(-6,6),s:9,e:rr(26,38),t:0,l:rr(.7,1.2),r:rr(0,6),w:rr(-1,1),f:10+(Math.random()*4|0),a:.5,c:1.1})}
   else add({k:2,x:b.x,y:g,z:b.y,s:5,e:13,t:0,l:.4,r:rr(0,6),f:11,a:.35,c:1})}
  /* záblesk hlavně */mzT-=dt;const p=w.player;if(w.muzzle>0&&p&&!ck&&mzT<=0){mzT=.045;const ca=Math.cos(p.a),sa=Math.sin(p.a),x=p.x+ca*p.L*.56-sa*6,z=p.y+sa*p.L*.56+ca*6,y=gh(x,z)+13+(p.air?(p.z||0)-gh(x,z):0);
   add({k:3,x,y,z,s:rr(20,30),e:rr(26,36),t:0,l:.05,r:rr(0,6),f:14,a:1,m:1});add({k:3,x:x+ca*8,y,z:z+sa*8,s:rr(11,17),e:20,t:0,l:.05,r:rr(0,6),f:14,a:1,m:1});add({k:3,x,y,z,s:46,e:40,t:0,l:.05,f:15,a:.55,m:1});if(Math.random()<.4)add({k:2,x,y:y+2,z,vx:p.vx*.7+ca*20,vy:rr(8,16),vz:p.vy*.7+sa*20,s:5,e:rr(15,24),t:0,l:rr(.35,.6),r:rr(0,6),f:10+(Math.random()*4|0),a:.3,c:1.2})}
  const g=mesh.geometry,A=g.attributes.iP.array,F=g.attributes.iF.array,C=g.attributes.iC.array,cp=R.cam.position;let n=0;
  for(let i=P.length-1;i>=0;i--){const q=P[i];q.t+=dt;if(q.t>=q.l){P.splice(i,1);continue}if(q.t<0)continue;if(q.vx!==undefined){const dr=Math.exp(-dt*1.4);q.x+=q.vx*dt;q.y+=q.vy*dt;q.z+=q.vz*dt;q.vx*=dr;q.vz*=dr;q.vy*=Math.exp(-dt*.5)}if(q.w)q.r+=q.w*dt;q.d=(q.x-cp.x)**2+(q.y-cp.y)**2+(q.z-cp.z)**2}
  P.sort((a,b)=>(b.d||0)-(a.d||0));
  for(const q of P){if(q.t<0||n>=MAX)continue;const k=q.t/q.l,e=1-(1-k)*(1-k),S=q.s+(q.e-q.s)*e;A.set([q.x,q.g===undefined?q.y:Math.max(q.y,q.g+S*.4)/* oheň nezajíždí pod silnici, jinak ho uřízne rovná čára */,q.z,S],n*4);
   if(q.k===1){F.set([q.r||0,Math.min(8.99,k*9),1,1],n*4);C.set([1,1,1,q.a*(1-ss(.75,1,k))],n*4)}
   else if(q.k===2){const c=q.c||.6,w0=k<.25&&c<.8?(1-k*4)*.9:0;F.set([q.r||0,q.f,0,0],n*4);C.set([c+w0,c+w0*.45,c+w0*.12,q.a*ss(0,.12,k)*(1-ss(.35,1,k))],n*4)}
   else{F.set([q.r||0,q.f,0,1],n*4);C.set([1,1,1,q.a*(1-k*k)],n*4)}n++}
  g.instanceCount=n;mesh.visible=n>0;if(n)for(const a of['iP','iF','iC']){const t=g.attributes[a];t.clearUpdateRanges();t.addUpdateRange(0,n*4);t.needsUpdate=true}
  if(D.length||deb.count){const M=this.M||(this.M=new T3.Matrix4()),Q=this.Q||(this.Q=new T3.Quaternion()),E=this.E||(this.E=new T3.Euler()),V=this.V||(this.V=new T3.Vector3()),S=this.S||(this.S=new T3.Vector3());let c=0;
   for(let i=D.length-1;i>=0;i--){const q=D[i];q.t+=dt;if(q.t>q.l){D.splice(i,1);continue}q.vy-=330*dt;q.x+=q.vx*dt;q.y+=q.vy*dt;q.z+=q.vz*dt;const h=gh(q.x,q.z)+1;if(q.y<h){q.y=h;if(q.vy<0)q.vy*=-.35;q.vx*=.55;q.vz*=.55;q.w[0]*=.5;q.w[2]*=.5}for(let j=0;j<3;j++)q.r[j]+=q.w[j]*dt;
    if(q.hot&&q.t<.8&&(q.tr-=dt)<0){q.tr=touch?.07:.04;add({k:1,x:q.x,y:q.y,z:q.z,s:7,e:15,t:0,l:.38,r:rr(0,6),a:.8})}
    const f=Math.min(1,(q.l-q.t)*4);M.compose(V.set(q.x,q.y,q.z),Q.setFromEuler(E.set(q.r[0],q.r[1],q.r[2])),S.set(q.s[0]*f,q.s[1]*f,q.s[2]*f));deb.setMatrixAt(c++,M)}deb.count=c;deb.instanceMatrix.needsUpdate=true}
  for(const s of sco){if(s.t>0){s.t-=dt;s.q.visible=s.t>0;s.q.material.opacity=Math.min(1,s.t/4)}else s.q.visible=false}}};
})();
