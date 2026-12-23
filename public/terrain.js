/* Terrain: real elevation of Ústí (Terrarium tiles -> map/height.png; PNG stores elev-100 m over 700 m; base=25 means ground zero is 125 m a.s.l.) applied to the whole 3D scene in the vertex shader.
   Everything is lifted by H(x,z) (walls stay vertical, cars/people tilt with the slope). On by default; off with SAVE.terrain===false, ?terrain=0, (the glLost check was removed: it could silently disable terrain on phones).
   CPU side: TERR.h(x,y) height in px, TERR.grade(car) slope along heading (for physics). */
const TERR={on:false,ready:false,k:7,base:25,range:700,cell:192,nx:1,ny:1,d:null,cam:0,U:null,
 want(){try{if(/[?&]terrain=0/.test(location.search))return false;if(/[?&]terrain=1/.test(location.search))return true;return !(typeof SAVE!=='undefined'&&SAVE.terrain===false)}catch(e){return false}},
 h(x,y){const d=this.d;if(!d||!this.on)return 0;const c=this.cell;let gx=x/c-.5,gy=y/c-.5;gx=gx<0?0:gx>this.nx-1.001?this.nx-1.001:gx;gy=gy<0?0:gy>this.ny-1.001?this.ny-1.001:gy;
  const ix=gx|0,iy=gy|0,fx=gx-ix,fy=gy-iy,n=this.nx,a=d[iy*n+ix],b=d[iy*n+ix+1],cc=d[(iy+1)*n+ix],e=d[(iy+1)*n+ix+1];return(a*(1-fx)+b*fx)*(1-fy)+(cc*(1-fx)+e*fx)*fy},
 grade(c){if(!this.d||!this.on)return 0;const ca=Math.cos(c.a),sa=Math.sin(c.a),g=(this.h(c.x+ca*14,c.y+sa*14)-this.h(c.x-ca*14,c.y-sa*14))/28;return g>.22?.22:g<-.22?-.22:g},
 G:30,
 gar(on){this.off=!!on;if(this.U)this.U.uTD.value.w=on||!this.ready?0:1},

 /* far hills: a coarse static terrain mesh (CPU heights, vertex colours) under the streamed ground chunks, so distant hills/mountains are visible */
 buildFar(scene){if(this.farG||!this.d)return;const T3=THREE,STEP=384,W=this.cell*this.nx,H=this.cell*this.ny,NX=Math.ceil(W/STEP),NY=Math.ceil(H/STEP),BL=48,g=new T3.Group();this.farG=g;
  const col=(h,sl)=>{if(h<6)return[.16,.27,.36];const t=Math.min(1,h/1600),rock=Math.min(1,Math.max(0,(sl-.25)/.35)+Math.max(0,(h-1500)/900));let r=.17-.05*t,gg=.3-.1*t,b=.13-.04*t;r+=(.42-r)*rock;gg+=(.4-gg)*rock;b+=(.36-b)*rock;return[r,gg,b]};
  for(let by=0;by<NY;by+=BL)for(let bx=0;bx<NX;bx+=BL){const cx=Math.min(BL,NX-bx),cy=Math.min(BL,NY-by);if(cx<1||cy<1)continue;const pos=[],cl=[],idx=[];
   for(let j=0;j<=cy;j++)for(let i=0;i<=cx;i++){const x=(bx+i)*STEP,z=(by+j)*STEP,h=this.h(x,z),sl=Math.hypot(this.h(x+STEP*.5,z)-this.h(x-STEP*.5,z),this.h(x,z+STEP*.5)-this.h(x,z-STEP*.5))/STEP;let hm=h;for(let a=-1;a<=1;a++)for(let b3=-1;b3<=1;b3++){if(a||b3){const hh=this.h(x+a*STEP*.5,z+b3*STEP*.5);if(hh<hm)hm=hh}}pos.push(x,hm-60,z);{const c0=col(h,sl);let c1=c0;try{if(h>=6&&typeof tileAt==='function'){let R=0,G2=0,B=0,N=0;const q=3,hs=STEP*.5;for(let a=-q;a<=q;a++)for(let b2=-q;b2<=q;b2++){const t=tileAt(Math.floor((x+a*hs/q)/60),Math.floor((z+b2*hs/q)/60));let k;if(t===2)k=[.34,.28,.25];else if(t===0||t===5)k=[.13,.13,.15];else if(t===1||t===6||t===7)k=[.27,.26,.25];else if(t===8)k=[.09,.19,.09];else if(t===4)k=[.16,.27,.36];else if(t===9)k=[.42,.40,.36];else k=[.17,.30,.13];R+=k[0];G2+=k[1];B+=k[2];N++}const rk=Math.min(1,Math.max(0,(sl-.25)/.35));c1=[R/N+(.42-R/N)*rk,G2/N+(.4-G2/N)*rk,B/N+(.36-B/N)*rk]}}catch(e){}cl.push(...c1)}}
   for(let j=0;j<cy;j++)for(let i=0;i<cx;i++){const a=j*(cx+1)+i,b=a+1,c=a+cx+1,d=c+1;idx.push(a,c,b,b,c,d)}
   const geo=new T3.BufferGeometry();geo.setAttribute('position',new T3.Float32BufferAttribute(pos,3));geo.setAttribute('color',new T3.Float32BufferAttribute(cl,3));geo.setIndex(idx);geo.computeVertexNormals();geo.computeBoundingSphere();
   const m=new T3.Mesh(geo,this.farMat||(this.farMat=(()=>{const mm=new T3.MeshLambertMaterial({vertexColors:true,polygonOffset:true,polygonOffsetFactor:6,polygonOffsetUnits:6});mm.userData.noTerr=true;return mm})()));m.frustumCulled=true;g.add(m)}
  scene.add(g)},
 install(T3){if(this.U||!this.want())return;this.on=true;const tex=new T3.DataTexture(new Uint8Array([0,0,0,255]),1,1,T3.RGBAFormat);tex.needsUpdate=true;tex.magFilter=tex.minFilter=T3.NearestFilter;
  this.tex=tex;this.U={uTH:{value:tex},uTD:{value:new T3.Vector4(1,1,192,0)},uTB:{value:new T3.Vector3(this.range,this.base,this.k)}};
  const U=this.U,PV='#include <project_vertex>',WV='#include <worldpos_vertex>',DN='#include <defaultnormal_vertex>';
  const HELP=`uniform highp sampler2D uTH;uniform vec4 uTD;uniform vec3 uTB;
float tF(ivec2 i){vec4 t=texelFetch(uTH,i,0);return max(0.,((t.r*65280.+t.g*255.)/65535.*uTB.x-uTB.y)*uTB.z);}
vec3 tHG(vec2 p){vec2 g=clamp(p/uTD.z-.5,vec2(0.),uTD.xy-1.001);ivec2 i=ivec2(floor(g));vec2 f=g-vec2(i);float a=tF(i),b=tF(i+ivec2(1,0)),c=tF(i+ivec2(0,1)),d=tF(i+ivec2(1,1));
 return vec3(mix(mix(a,b,f.x),mix(c,d,f.x),f.y),mix(b-a,d-c,f.y)/uTD.z,mix(c-a,d-b,f.x)/uTD.z);}
`;
  const SPR='vec4 mvPosition = modelViewMatrix * vec4( 0.0, 0.0, 0.0, 1.0 );';
  const patch=(sh,m)=>{let v=sh.vertexShader;if(v.indexOf('tHG(')>=0)return;
   if(v.indexOf(PV)<0){if(v.indexOf(SPR)>=0){Object.assign(sh.uniforms,U);v=v.replace('void main()',HELP+'void main()');v=v.replace(SPR,SPR+'\nmvPosition.xyz+=(viewMatrix*vec4(0.,tHG(modelMatrix[3].xz).x*uTD.w,0.,0.)).xyz;');sh.vertexShader=v}return}
Object.assign(sh.uniforms,U);
   v=v.replace('void main()',HELP+'varying float vTS;\nvoid main()');
   v=v.replace(PV,`vec4 mvPosition=vec4(transformed,1.0);
#ifdef USE_BATCHING
mvPosition=batchingMatrix*mvPosition;
#endif
#ifdef USE_INSTANCING
mvPosition=instanceMatrix*mvPosition;
#endif
vec4 tWp=modelMatrix*mvPosition;vec3 tg0=tHG(tWp.xz);tWp.y+=tg0.x*uTD.w;vTS=length(tg0.yz)*uTD.w;mvPosition=viewMatrix*tWp;gl_Position=projectionMatrix*mvPosition;`);
   v=v.replace(WV,`#if defined(USE_ENVMAP)||defined(DISTANCE)||defined(USE_SHADOWMAP)||defined(USE_TRANSMISSION)||NUM_SPOT_LIGHT_COORDS>0
vec4 worldPosition=vec4(transformed,1.0);
#ifdef USE_BATCHING
worldPosition=batchingMatrix*worldPosition;
#endif
#ifdef USE_INSTANCING
worldPosition=instanceMatrix*worldPosition;
#endif
worldPosition=modelMatrix*worldPosition;worldPosition.y+=tHG(worldPosition.xz).x*uTD.w;
#endif`);
   v=v.replace(DN,DN+`
{vec4 tNp=vec4(position,1.);
#ifdef USE_INSTANCING
tNp=instanceMatrix*tNp;
#endif
tNp=modelMatrix*tNp;vec3 tg=tHG(tNp.xz);vec3 tWn=transpose(mat3(viewMatrix))*transformedNormal;tWn=normalize(vec3(tWn.x-tg.y*uTD.w*tWn.y,tWn.y,tWn.z-tg.z*uTD.w*tWn.y));transformedNormal=mat3(viewMatrix)*tWn;}`);
   sh.vertexShader=v;
   if(m&&m.userData&&m.userData.terrSlope&&sh.fragmentShader.indexOf('#include <dithering_fragment>')>=0&&sh.fragmentShader.indexOf('#include <common>')>=0){let f=sh.fragmentShader;f=f.replace('#include <common>','#include <common>\nvarying float vTS;');f=f.replace('#include <dithering_fragment>','{float tsl=smoothstep(.1,.4,vTS);gl_FragColor.rgb=mix(gl_FragColor.rgb,gl_FragColor.rgb*vec3(.6,.55,.5)+vec3(.07,.06,.045),tsl*.85);}\n#include <dithering_fragment>');sh.fragmentShader=f}};
  // frustum culling must see the terrain-lifted position (geometry still lives at y=0 on the CPU)
  {const SP=new T3.Sphere(),self=this;T3.Frustum.prototype.intersectsObject=function(o){if(o.boundingSphere!==undefined){if(o.boundingSphere===null)o.computeBoundingSphere();SP.copy(o.boundingSphere).applyMatrix4(o.matrixWorld)}else{const g=o.geometry;if(g.boundingSphere===null)g.computeBoundingSphere();SP.copy(g.boundingSphere).applyMatrix4(o.matrixWorld)}
    if(self.on&&!self.off&&self.d&&o.parent&&!(o.material&&o.material.userData&&o.material.userData.noTerr)){const r=SP.radius;const cx=SP.center.x,cz=SP.center.z;let th;if(o._tx===cx&&o._tz===cz)th=o._th;else{th=self.h(cx,cz);o._tx=cx;o._tz=cz;o._th=th}SP.center.y+=th;SP.radius=r+12+r*.5}return this.intersectsSphere(SP)}}
  const MP=T3.Material.prototype;
  Object.defineProperty(MP,'onBeforeCompile',{configurable:true,get(){const f=this._obc,o=function(sh,r){if(f)f.call(this,sh,r);if(!this.userData||!this.userData.noTerr)patch(sh,this)};o.toString=()=>(f?f.toString():'')+'#terr';return o},set(f){this._obc=f}});
  // own PNG decoder (RGBA8, non-interlaced): browsers with canvas fingerprint protection return noise from getImageData
  const pngDec=async buf=>{const u=new Uint8Array(buf),dv=new DataView(buf);let p=8,w=0,h=0,ct=0;const idat=[];while(p<u.length){const len=dv.getUint32(p),ty=String.fromCharCode(u[p+4],u[p+5],u[p+6],u[p+7]);if(ty==='IHDR'){w=dv.getUint32(p+8);h=dv.getUint32(p+12);ct=u[p+17]}else if(ty==='IDAT')idat.push(u.subarray(p+8,p+8+len));p+=12+len}
   if(ct!==6)throw new Error('png type');const raw=new Uint8Array(await new Response(new Blob(idat).stream().pipeThrough(new DecompressionStream('deflate'))).arrayBuffer()),st=w*4,out=new Uint8Array(w*h*4);
   for(let y=0;y<h;y++){const f=raw[y*(st+1)],r0=y*(st+1)+1,o=y*st;for(let x=0;x<st;x++){const a=x>=4?out[o+x-4]:0,b=y?out[o-st+x]:0,c=(x>=4&&y)?out[o-st+x-4]:0;let v=raw[r0+x];
     if(f===1)v+=a;else if(f===2)v+=b;else if(f===3)v+=(a+b)>>1;else if(f===4){const pp=a+b-c,pa=Math.abs(pp-a),pb=Math.abs(pp-b),pc=Math.abs(pp-c);v+=(pa<=pb&&pa<=pc)?a:(pb<=pc?b:c)}out[o+x]=v&255}}
   return{w,h,px:out}};
  fetch('map/height.json').then(r=>r.json()).then(async j=>{try{const r=await fetch('map/height.png?v=2');if(!r.ok)throw 0;const d=await pngDec(await r.arrayBuffer());return[j,null,d]}catch(e){console.warn('png decode fallback',e);return new Promise((res,rej)=>{const im=new Image();im.onload=()=>res([j,im,null]);im.onerror=rej;im.src='map/height.png?v=2'})}}).then(([j,im,dd])=>{
   let cv,px;if(dd){cv={width:dd.w,height:dd.h};px=dd.px}else{cv=document.createElement('canvas');cv.width=im.width;cv.height=im.height;const g=cv.getContext('2d',{willReadFrequently:true});g.drawImage(im,0,0);px=g.getImageData(0,0,cv.width,cv.height).data}
   const n=cv.width*cv.height,d=new Float32Array(n);for(let i=0;i<n;i++){const m=((px[i*4]*256+px[i*4+1])/65535*this.range-this.base)*this.k;d[i]=m>0?m:0}
   const t2=new T3.DataTexture(new Uint8Array(px.buffer.slice(0)),cv.width,cv.height,T3.RGBAFormat);t2.magFilter=t2.minFilter=T3.NearestFilter;t2.generateMipmaps=false;t2.needsUpdate=true;
   this.d=d;this.nx=cv.width;this.ny=cv.height;this.cell=j.cell;U.uTH.value=t2;U.uTD.value.set(cv.width,cv.height,j.cell,1);this.ready=true;console.log('terrain ready',cv.width,cv.height)}).catch(e=>{console.warn('terrain off',e);this.on=false});
 }};
try{const m=/[?&]tk=([0-9.]+)/.exec(location.search);if(m)TERR.k=+m[1]}catch(e){}
window.TERR=TERR;
