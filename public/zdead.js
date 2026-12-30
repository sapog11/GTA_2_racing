/* Mrtvé město: v zombie módu jsou stejné domy, silnice a chodníky popraskané, zatlučené a tmavé (jako v PC verzi).
   Vše jen v shaderu přes přepínač uDead, takže žádné nové sítě ani překlad shaderů při vstupu do módu. */
const ZD={u:{value:0},t:{value:0},
 tex(){if(this.T)return this.T;const t=this.T=new THREE.TextureLoader().load('art/tex/dead.webp?v=1');t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=4;return t},
 cob(){if(this.C)return this.C;const t=this.C=new THREE.TextureLoader().load('art/tex/deadcob.webp?v=1');t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=isTouch?2:6;return t},
 uni(sh){sh.uniforms.uDead=this.u;sh.uniforms.uDT=this.t;sh.uniforms.uKr={value:this.tex()}},
 HEAD:'uniform float uDead,uDT;uniform sampler2D uKr;float dH(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x*7.13);}',
 /* omítka: stékající špína, praskliny, opadaná místa */
 WALL:`vec3 k1=texture2D(uKr,vMapUv*vec2(1.3,1.)).rgb,k2=texture2D(uKr,vMapUv*vec2(1.9,.23)+.4).rgb;float l0=dot(diffuseColor.rgb,vec3(.3,.59,.11));
  vec3 c=mix(diffuseColor.rgb,vec3(l0),.6)*vec3(.74,.68,.6);c*=1.-.72*smoothstep(.42,.75,k2.g);c*=.72+.28*smoothstep(0.,.5,fract(vMapUv.y));
  float fall=smoothstep(.60,.64,k1.g);vec2 bq=vMapUv*vec2(30.,60.);bq.x+=step(1.,mod(bq.y,2.))*.5;vec2 bf=abs(fract(bq)-.5);vec3 br=vec3(.24,.13,.09)*(.65+.6*dH(floor(bq)+3.))*(1.-.6*step(.42,max(bf.x*.94,bf.y)));c=mix(c,br,fall*.9);c*=1.-.55*smoothstep(.55,.60,k1.g)*(1.-fall);c*=1.-.8*k1.r;`,
 fac(f){return f.replace('#include <map_fragment>',`#include <map_fragment>
 if(uDead>.5){${this.WALL}
  vec2 wq=vMapUv*vec2(4.,3.),wc=floor(wq),wf=fract(wq);float a=wH(wc),b=wH(wc+27.7),wm=smoothstep(.10,.24,texture2D(emissiveMap,vMapUv,3.2).g),far=smoothstep(.45,1.1,max(fwidth(wq.x),fwidth(wq.y)));
  if(b<.2)c*=1.-.85*smoothstep(.25,.6,wf.y)*(1.-smoothstep(.12,.46,abs(wf.x-.5)))*(1.-far);
  vec3 w=diffuseColor.rgb*.16;if(b<.2)w=vec3(.008);
  if(a>.34&&a<.68){float sy=wf.y*8.+(wf.x-.5)*(b-.5)*3.,r=floor(sy),bd=step(.2,fract(sy))*step(.16,dH(wc+r*7.3));w=mix(vec3(.006),vec3(.21,.15,.1)*(.55+.7*dH(wc+r))*(.8+.4*texture2D(uKr,vMapUv*vec2(1.,14.)).b),bd);}
  c=mix(c,mix(w,vec3(.03),far),wm);diffuseColor.rgb=c;}`)},
 LIT:`if(uDead>.5){float fl=c>.8?.55+.45*step(.35,fract(sin(floor(uDT*9.)*12.9+c*90.)*43.7)):1.;totalEmissiveRadiance*=mix(mix(vec3(1.,.42,.12),vec3(.5,.75,1.),step(.72,c))*(a<.085?.75*fl:0.),vec3(.03,.015,.007),fw);}else `,
 shop(f){return f.replace('#include <emissivemap_fragment>',`float dL=1.;if(uDead>.5){vec2 sc=vec2(floor(vMapUv.x*5.),3.);float a=dH(sc);${this.WALL}c*=.75;
  if(sIn>0.){float sy=vMapUv.y*13.+(fract(vMapUv.x*5.)-.5)*(a-.5)*2.,r=floor(sy),bd=step(.16,fract(sy))*step(.2,dH(sc+r*5.1));c=a<.14?diffuseColor.rgb*.5:mix(vec3(.01),vec3(.2,.145,.1)*(.5+.7*dH(sc+r)),a<.7?bd:0.);}
  dL=a<.14?.5*(.6+.4*step(.3,fract(sin(floor(uDT*7.)*7.7+a*50.)*43.7))):0.;diffuseColor.rgb=c;}
#include <emissivemap_fragment>`)},
 /* silnice: záplaty, díry a praskliny; chodník: stará mozaika s hlínou; tráva: suchá a zablácená */
 GROUND:`
 if(uDead>.5){vec3 mw=uHasMk>.5?texture2D(uMk,vMapUv).rgb:vec3(0.,0.,1.);float rd=smoothstep(.3,.7,mw.r),wk=smoothstep(.3,.7,mw.g)*(1.-rd);
  vec2 q=vGW/210.;vec3 k1=texture2D(uKr,q).rgb,k2=texture2D(uKr,vGW.yx/560.+.37).rgb;float kb=texture2D(uKr,q+vec2(.004,.003)).r,l0=dot(diffuseColor.rgb,vec3(.3,.59,.11));
  float mk2=smoothstep(.34,.6,l0)*rd;
  vec3 as=vec3(.105,.102,.104)*(.75+.5*k1.b);float pt=smoothstep(.555,.565,k2.g);as=mix(as,vec3(.055,.055,.06)*(.8+.4*k1.b),pt);as*=1.-.75*smoothstep(.535,.557,k2.g)*(1.-pt);
  as=mix(as,vec3(.36,.34,.3),mk2*(1.-smoothstep(.38,.5,k1.g)));as=mix(as,vec3(.075,.055,.038),smoothstep(.52,.6,k1.g)*.75);
  as*=1.+(kb-k1.r)*1.2;as*=1.-.92*k1.r;as=mix(as,vec3(.07,.052,.036),(1.-smoothstep(.5,.97,mw.r))*.8);
  vec3 cb=texture2D(uCb,vGW/46.).rgb;float cl=dot(cb,vec3(.3,.59,.11));vec3 wl=vec3(cl)*vec3(.40,.37,.34);wl=mix(wl,vec3(.075,.056,.04)*(.7+.6*k1.b),smoothstep(.47,.56,k1.g*.6+k2.g*.4)*.92);wl*=1.-.7*k1.r;wl*=.75+.5*k2.b;
  vec3 gr=mix(vec3(.052,.046,.03),vec3(.095,.082,.05),k1.b)*(.6+.9*k2.g);gr=mix(gr,vec3(.05,.036,.026),smoothstep(.5,.62,k1.g));gr=mix(gr,vec3(.17,.165,.16),smoothstep(.62,.7,k2.g)*.5);
  diffuseColor.rgb=mix(mix(gr,wl,wk),as,rd);}
 #include <alphatest_fragment>`,
 /* noc v mrtvém městě: tmavě rudé nebe, hnědá mlha */
 TOD:{sky:[[.014,.008,.012],[.05,.024,.022],[.052,.04,.035],[.012,.007,.005]],fog:0x2b2521,fd:7.5,hemi:[0xa98f88,0x2a1e1a,.62],sun:[0xc09a90,.42,-400,900,-300],em:1.5,neon:.5,pool:1,exp:1.1,bloom:.75,lamp:1},
 /* neony a reklamy: většina zhasla, pár jich bliká */
 S:new Map(),see:new WeakSet(),
 signs(R){const S=this.S;if(!this.on){for(const[m,e]of S)if(e.c)m.color.copy(e.c);else m.emissiveIntensity=e.i;S.clear();this.see=new WeakSet();return}
  if((this.sn=(this.sn||0)+1)%12===1){for(const k in R.signCache){const e=R.signCache[k];if(e&&e.mat&&!S.has(e.mat))S.set(e.mat,{c:e.mat.color.clone(),h:Math.random(),hl:e.halo})}
   const A=typeof ADV!=='undefined'?ADV:{},ad=(m,h,d)=>{if(m&&m.color&&!S.has(m))S.set(m,{c:m.color.clone(),h,d})};
   ad(R.xmasM,.5,.12);ad(R.xmasT,.5,.12);if(A.dk){ad(A.dk[0].material,.5,.1);ad(A.dk[1].material,.5,.07)}ad(A.blM,.5,.1);const sn=A.snow&&(A.snow.material||A.snow);ad(sn,0,.42);if(R.stM)ad(R.stM.b,0,.5);
   if(R.chunks)for(const c of R.chunks.values())if(c&&c.grp&&!this.see.has(c.grp)){this.see.add(c.grp);c.grp.traverse(o=>{const m=o.material;if(!m||Array.isArray(m)||S.has(m)||m.transparent)return;const im=m.map&&m.map.image;if(m.isMeshBasicMaterial&&im&&!im.src)S.set(m,{c:m.color.clone(),h:Math.random()});else if(m.emissiveMap&&m.emissiveIntensity>=1&&/Sign|Ad|Time|Light/.test(o.name||m.name))S.set(m,{i:m.emissiveIntensity,h:Math.random()})})}}
  const t=this.t.value;for(const[m,e]of S){const v=e.h>.84?(Math.sin(t*(3+e.h*9)+e.h*99)+Math.sin(t*23.7+e.h*40)>.2?.75:.1):e.d||.045;if(e.c)m.color.copy(e.c).multiplyScalar(v);else m.emissiveIntensity=e.i*v;if(e.hl)e.hl.opacity=v*.45}},
 /* žlutá záře lamp a světla rozlitá v mlze, jeden bod na lampu + pár cárů mlhy u země */
 halos(R){const T3=THREE,N=isTouch?26:48,F=isTouch?9:30;if(!this.hP){const c=document.createElement('canvas');c.width=c.height=128;const x=c.getContext('2d'),g=x.createRadialGradient(64,64,0,64,64,64);/* jen tlumený opar kolem lampy, žádná svatozář: plynulý spád bez ostrého okraje */for(let i=0;i<=16;i++){const q=i/16,e=Math.pow(1-q,3.2);g.addColorStop(q,`rgba(${255-25*q|0},${214-40*q|0},${150-50*q|0},${(e*.34).toFixed(4)})`)};x.fillStyle=g;x.fillRect(0,0,128,128);const t=new T3.CanvasTexture(c);t.colorSpace=T3.SRGBColorSpace;
   const geo=new T3.BufferGeometry();geo.setAttribute('position',new T3.BufferAttribute(new Float32Array(N*3),3));const m=new T3.PointsMaterial({size:isTouch?120:140,map:t,transparent:true,depthWrite:false,blending:T3.AdditiveBlending,fog:false,opacity:.8});m.userData.noTerr=true;this.hP=new T3.Points(geo,m);this.hP.frustumCulled=false;this.hP.renderOrder=6;R.scene.add(this.hP);
   const c2=document.createElement('canvas');c2.width=256;c2.height=128;const y=c2.getContext('2d');for(let i=0;i<46;i++){const a=Math.random()*6.28,q=Math.random()**.6,X=128+Math.cos(a)*q*78,Y=64+Math.sin(a)*q*30,r=20+Math.random()*26,k=y.createRadialGradient(X,Y,0,X,Y,r);k.addColorStop(0,'rgba(255,255,255,.12)');k.addColorStop(1,'rgba(255,255,255,0)');y.fillStyle=k;y.fillRect(0,0,256,128)}
   const m2=new T3.MeshBasicMaterial({map:new T3.CanvasTexture(c2),color:0x6b635a,transparent:true,depthWrite:false,opacity:.55,fog:false,side:T3.DoubleSide});m2.userData.noTerr=true;const im=this.mI=new T3.InstancedMesh(new T3.PlaneGeometry(1,.42),m2,F);im.frustumCulled=false;im.renderOrder=5;R.scene.add(im);this.mS=[];for(let i=0;i<F;i++)this.mS.push({x:0,z:0,s:0,p:Math.random()*9});this.mD=new T3.Object3D()}
  this.hP.visible=this.mI.visible=true;const f=R.focus,n=this.n|0,cam=R.cam.position;
  if(n%15===2){const L=[];for(const l of lamps){if(!this.lampOk(l))continue;const d=(l.x-f.x)**2+(l.y-f.y)**2;if(d<1100*1100)L.push([d,l])}L.sort((a,b)=>a[0]-b[0]);const P=this.hP.geometry.attributes.position,k=Math.min(N,L.length);for(let i=0;i<k;i++){const l=L[i][1];P.setXYZ(i,l.x,TERR.h(l.x,l.y)+(l.y2||46),l.y)}P.needsUpdate=true;this.hP.geometry.setDrawRange(0,k)}
  const D=this.mD,t=this.t.value;this.mS.forEach((s,i)=>{let d=Math.hypot(s.x-f.x,s.z-f.y);if(!s.s||d>620){const a=Math.random()*6.28,r=s.s?380+Math.random()*200:120+Math.random()*460;s.x=f.x+Math.cos(a)*r;s.z=f.y+Math.sin(a)*r;s.s=150+Math.random()*210;s.y=TERR.h(s.x,s.z);s.a=0;d=r}const cd=Math.hypot(s.x-cam.x,s.z-cam.z);s.a=Math.min(1,(s.a||0)+.01);const k=s.a*Math.min(1,Math.max(0,(cd-90)/120));D.position.set(s.x+Math.sin(t*.13+s.p)*30,s.y+s.s*.1,s.z+Math.cos(t*.11+s.p)*24);D.rotation.set(0,Math.atan2(cam.x-s.x,cam.z-s.z),0);D.scale.setScalar(Math.max(.01,s.s*k));D.updateMatrix();this.mI.setMatrixAt(i,D.matrix)});this.mI.instanceMatrix.needsUpdate=true},
 /* světlomet na střeše: dva kužely prohledávají mlhu nad ulicemi */
 beams(R){const T3=THREE;if(!this.bm){const g=new T3.CylinderGeometry(105,5,1000,20,1,true);g.translate(0,500,0);const m=new T3.ShaderMaterial({transparent:true,depthWrite:false,fog:false,side:T3.DoubleSide,blending:T3.AdditiveBlending,uniforms:{uT:this.t},vertexShader:'varying vec2 vU;varying vec3 vN,vV;void main(){vU=uv;vec4 p=modelViewMatrix*vec4(position,1.);vN=normalize(normalMatrix*normal);vV=normalize(-p.xyz);gl_Position=projectionMatrix*p;}',fragmentShader:'varying vec2 vU;varying vec3 vN,vV;uniform float uT;void main(){float e=pow(abs(dot(normalize(vN),normalize(vV))),1.6),l=vU.y,n=.8+.2*sin(l*26.-uT*.9+vU.x*6.28);gl_FragColor=vec4(vec3(.86,.93,.88)*e*n*pow(1.-l,1.5)*smoothstep(0.,.01,l)*.34,1.);}'});m.userData.noTerr=true;
   const h=new T3.CylinderGeometry(6.5,5,9,14),hm=new T3.MeshBasicMaterial({color:0xf4fff2});hm.userData.noTerr=true;this.bm=[0,1].map(i=>{const G=new T3.Group(),c=new T3.Mesh(g,m),k=new T3.Mesh(h,hm);c.frustumCulled=false;c.renderOrder=7;G.add(c,k);G.visible=false;R.scene.add(G);return{G,b:null,p:i*2.4}})}
  const f=R.focus,t=this.t.value,n=this.n|0;this.bm.forEach((B,i)=>{const d=B.b?Math.hypot(B.b.x+B.b.w/2-f.x,B.b.y+B.b.h/2-f.y):1e9;
   if((d>1300||d<90)&&n%30===i*15){let best=null,bs=-1;const o=this.bm[1-i].b;const BL=window.BLK&&BLK.on?[...BLK.near(f.x-950,f.y-950,f.x+950,f.y+950)].filter(q=>q.ht):[];for(const b of BL.concat(buildings)){const e=Math.hypot(b.x+b.w/2-f.x,b.y+b.h/2-f.y);if(e<300||e>950||b===o||!(b.w>50&&b.h>50))continue;if(b.church||b.chimney||b.pylon||b.castle)continue;const s=Math.min(b.ht*R.HK,260)*1.6+((b.x*7+b.y*13)%97)*.6-Math.abs(e-520)*.08;if(s>bs){bs=s;best=b}}B.b=best;if(best)B.H=Math.min(best.ht*R.HK,900)}
   B.G.visible=!!B.b;if(!B.b)return;const x=B.b.x+B.b.w/2,z=B.b.y+B.b.h/2;
   B.G.position.set(x,TERR.h(x,z)+B.H+7,z);const a=t*.17+B.p,el=.95+.3*Math.sin(t*.23+B.p*2);B.G.rotation.set(0,a,0);B.G.children[0].rotation.z=B.G.children[1].rotation.z=el})},
 lampOk(l){return Math.abs(Math.sin(l.x*.731+l.y*1.137)*43758.5)%1<.34},
 tick(R){const on=!!G.zombie;if(typeof ADV!=='undefined'&&ADV.mats&&ADV.mats.beam)ADV.mats.beam.opacity=R3.camMode==='top'?.04:.18;/* sloup nad dárkem shora vypadal jako žlutý pruh *//* daleké kopce, nábřeží a mosty: tmavá hlína místo sněhu */if((this.fm=(this.fm||0)+1)%30===1)for(const[m,k]of[[TERR.farMat,.13],[window.BRG&&BRG.M,.42],[typeof ADV!=='undefined'&&ADV.drM,.4]])if(m&&m.userData.zk!==on){m.userData.zk=on;on?m.color.setRGB(k,k*.88,k*.76):m.color.setRGB(1,1,1)}this.t.value=performance.now()/1000%1000;if(on!==!!this.on){this.on=on;this.u.value=on?1:0;if(typeof ADV!=='undefined'&&ADV.zs)ADV.zs[0]=on?1:0;if(on){this.was=R.tod;R.setTOD('night')}else R.setTOD(this.was||R.tod);if(typeof ADV!=='undefined'&&ADV.mL)ADV.mL.color.setScalar(on?.12:1);if(R.lpIM)R.lpIM.material.color.set(on?0x6a4a34:0xffffff);if(typeof ADV!=='undefined'&&ADV.trM)ADV.trM.material.color.set(on?0x33241a:0xffffff);if(!on)this.signs(R)}
  if(on&&(this.n=(this.n||0)+1)%6===1)this.signs(R);if(on&&R.lpIM&&this.n<9)R.lpIM.material.color.set(0x6a4a34);if(on&&this.n%60===2&&typeof ADV!=='undefined'&&ADV.trM)ADV.trM.material.color.set(0x33241a)
  if(on){if(R.focus&&(!TERR.on||TERR.ready)){this.halos(R);this.beams(R)}}else if(this.hP){this.hP.visible=this.mI.visible=false;if(this.bm)for(const B of this.bm)B.G.visible=false}
  if(on&&typeof ADV!=='undefined'&&ADV.mL)ADV.mL.color.setScalar(Math.sin(this.t.value*1.3)+Math.sin(this.t.value*7.1)>1.35?.55:.07)}};
