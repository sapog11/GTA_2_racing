/* Vyhlazení hran + lehký řetězec obrazu (místo EffectComposeru).
   - MSAA 4× jen pro samotnou scénu; bloom, tónování a SMAA běží v obyčejných bufferech (dřív se MSAA zbytečně dělalo i pro každý efekt)
   - bloom se přičte rovnou v závěrečném průchodu, SMAA pracuje v 8 bitech
   - stromy, ploty a zábradlí s průhlednou texturou se vyhlazují přes alpha-to-coverage */
window.AA={on:false,v:'',
 /* měkký okraj jen s MSAA, jinak původní tvrdý ořez; v = součást klíče programu (terrain.js) */
 set(ms){if(!this.C)return;this.C.alphatest_fragment=ms?this.soft:this.hard;this.v=ms?'#a2c':''},
 install(T3){const C=T3.ShaderChunk;
  this.C=C;this.hard=C.alphatest_fragment;this.soft='#ifdef USE_ALPHATEST\n#ifdef OPAQUE\nfloat aaA=clamp((diffuseColor.a-alphaTest)/max(fwidth(diffuseColor.a),.0001)+.5,0.,1.);\nif(aaA<=.02)discard;\ndiffuseColor.a=aaA;\n#else\nif(diffuseColor.a<alphaTest)discard;\n#endif\n#endif';
  C.opaque_fragment=C.opaque_fragment.replace('#ifdef OPAQUE','#if defined(OPAQUE)&&!defined(USE_ALPHATEST)');
  /* bodová světla: zhasnutá nebo mimo dosah (barva 0) se přeskočí, obraz je stejný a pixel mnohem levnější */
  {let n=0;C.lights_fragment_begin=C.lights_fragment_begin.replace(/RE_Direct\(\s*directLight,[^;]*;/g,s=>n++<2?'if(directLight.visible){'+s+'}':s)}
  /* čte se při každém kreslení: platí i pro materiály z GLB, které vzniknou později */
  Object.defineProperty(T3.Material.prototype,'alphaToCoverage',{configurable:true,get(){return this._a2c||(AA.on&&this.alphaTest>0&&!this.transparent)},set(v){this._a2c=v}})},
 make(R,o){const T3=THREE,A=window.TADD,r=R.renderer,HF=T3.HalfFloatType;
  const P={msaa:!!o.msaa,pr:r.getPixelRatio(),w:VW,h:VH,bloom:null,ao:null,smaa:null};
  const cam=new T3.OrthographicCamera(-1,1,1,-1,0,1),geo=new T3.BufferGeometry();geo.setAttribute('position',new T3.Float32BufferAttribute([-1,3,0,-1,-1,0,3,-1,0],3));geo.setAttribute('uv',new T3.Float32BufferAttribute([0,2,0,0,2,0],2));
  const quad=new T3.Mesh(geo,null);quad.frustumCulled=false;
  const draw=(m,rt)=>{quad.material=m;r.setRenderTarget(rt);r.render(quad,cam)};
  const VS='precision highp float;attribute vec3 position;attribute vec2 uv;varying vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy,0.,1.);}';
  const raw=(fs,u,d)=>new T3.RawShaderMaterial({uniforms:u,vertexShader:VS,fragmentShader:'precision highp float;varying vec2 vUv;\n'+fs,defines:d||{},depthTest:false,depthWrite:false,blending:T3.NoBlending});
  const fin=bl=>raw(`uniform float uSat;uniform sampler2D tDiffuse;uniform sampler2D tBloom;
#include <tonemapping_pars_fragment>
#include <colorspace_pars_fragment>
void main(){vec3 c=texture2D(tDiffuse,vUv).rgb;
#ifdef BLOOM
c+=texture2D(tBloom,vUv).rgb;
#endif
c=sRGBTransferOETF(vec4(ACESFilmicToneMapping(c),1.)).rgb;
c=mix(vec3(dot(c,vec3(.3,.59,.11)))*vec3(.96,1.,1.05),c,uSat);
c+=(fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))-.5)/255.;
gl_FragColor=vec4(c,1.);}`,{uSat:{value:1},tDiffuse:{value:null},tBloom:{value:null},toneMappingExposure:{value:1}},bl?{BLOOM:1}:{});
  const mF=fin(false),mFB=fin(true),mBr=raw(`uniform sampler2D tDiffuse;uniform vec2 px;uniform float th;
void main(){vec3 c=.25*(texture2D(tDiffuse,vUv+px*vec2(.5,.5)).rgb+texture2D(tDiffuse,vUv+px*vec2(-.5,.5)).rgb+texture2D(tDiffuse,vUv+px*vec2(.5,-.5)).rgb+texture2D(tDiffuse,vUv+px*vec2(-.5,-.5)).rgb);
float v=dot(c,vec3(.299,.587,.114));gl_FragColor=vec4(c*smoothstep(th,th+.01,v),1.);}`,{tDiffuse:{value:null},px:{value:new T3.Vector2()},th:{value:.92}});
  const W=()=>Math.max(1,Math.floor(P.w*P.pr)),H=()=>Math.max(1,Math.floor(P.h*P.pr)),plain=t=>new T3.WebGLRenderTarget(W(),H(),{type:t,depthBuffer:false});
  const sc=new T3.WebGLRenderTarget(W(),H(),{type:HF,samples:o.msaa?4:0});let mid=null,ldr=null,mir=null;
  if(o.bloom)P.bloom=new A.UnrealBloomPass(new T3.Vector2(P.w,P.h),.7,.45,.92);
  if(o.ao){P.ao=o.ao;mid=plain(HF)}
  if(o.smaa){P.smaa=new A.SMAAPass(W(),H());P.smaa.edgesRT.texture.type=P.smaa.weightsRT.texture.type=T3.UnsignedByteType;P.smaa.renderToScreen=true;ldr=plain(T3.UnsignedByteType)}
  const size=()=>{const w=W(),h=H();sc.setSize(w,h);if(mid)mid.setSize(w,h);if(ldr)ldr.setSize(w,h);if(P.smaa)P.smaa.setSize(w,h);if(P.ao)P.ao.setSize(w,h);
   /* záře má stálou velikost v bodech displeje: vypadá stejně při každém rozlišení */if(P.bloom)P.bloom.setSize(Math.round(P.w*1.2),Math.round(P.h*1.2))};
  P.sc=sc;P.setPixelRatio=p=>{P.pr=p;size()};P.setSize=(w,h)=>{P.w=w;P.h=h;size()};size();
  const glow=src=>{const b=P.bloom,H0=b.renderTargetsHorizontal,V0=b.renderTargetsVertical,B=A.UnrealBloomPass;mBr.uniforms.tDiffuse.value=src;/* ve dne nesmí zářit každá zasněžená plocha (bílý závoj, hlavně z letadla) */mBr.uniforms.th.value=!R.lampOn&&window.ADV&&ADV.snowOn?1.7:b.threshold;mBr.uniforms.px.value.set(.5/b.renderTargetBright.width,.5/b.renderTargetBright.height);draw(mBr,b.renderTargetBright);let q=b.renderTargetBright;
   for(let i=0;i<b.nMips;i++){const m=b.separableBlurMaterials[i],u=m.uniforms;u.colorTexture.value=q.texture;u.direction.value=B.BlurDirectionX;draw(m,H0[i]);u.colorTexture.value=H0[i].texture;u.direction.value=B.BlurDirectionY;draw(m,V0[i]);q=V0[i]}
   const u=b.compositeMaterial.uniforms;u.bloomStrength.value=b.strength;u.bloomRadius.value=b.radius;u.bloomTintColors.value=b.bloomTintColors;draw(b.compositeMaterial,H0[0]);return H0[0].texture};
  const last=(src,bl,rt)=>{const m=bl?mFB:mF,u=m.uniforms;u.tDiffuse.value=src;u.tBloom.value=bl;/* noc je tlumenější, v zombie režimu ještě víc */u.uSat.value=R.tod==='night'?(G.zombie?.68:.8):1;{const p=G.world&&G.world.player;u.toneMappingExposure.value=r.toneMappingExposure*(p&&p.air&&!R.lampOn&&window.ADV&&ADV.snowOn?.8:1)}draw(m,rt)};
  /* hloubka se po MSAA nikde nečte, tak se ani nepřevádí */
  const scene=(rt,c)=>{r.properties.get(rt).__ignoreDepthValues=true;AA.on=rt.samples>0;r.setRenderTarget(rt);r.render(R.scene,c);AA.on=false};
  P.render=()=>{const au=r.shadowMap.autoUpdate;scene(sc,R.cam);let src=sc;if(P.ao&&P.ao.enabled){P.ao.render(r,mid,sc);src=mid}
   r.shadowMap.autoUpdate=false;const bl=P.bloom&&P.bloom.enabled&&P.bloom.strength>0?glow(src.texture):null;
   if(P.smaa&&P.smaa.enabled){last(src.texture,bl,ldr);P.smaa.render(r,null,ldr)}else last(src.texture,bl,null);
   r.setRenderTarget(null);r.shadowMap.autoUpdate=au};
  /* zpětné zrcátko: malá scéna s vlastním MSAA do výřezu plátna */
  P.mirror=(c,x,y,w,h)=>{const pw=Math.max(2,Math.round(w*P.pr)),ph=Math.max(2,Math.round(h*P.pr));if(!mir)mir=new T3.WebGLRenderTarget(pw,ph,{type:HF,samples:o.msaa?4:0});else mir.setSize(pw,ph);scene(mir,c);r.setRenderTarget(null);r.setScissorTest(true);r.setViewport(x,y,w,h);r.setScissor(x,y,w,h);last(mir.texture,null,null)};
  P.dispose=()=>{for(const t of[sc,mid,ldr,mir])t&&t.dispose();for(const m of[mF,mFB,mBr])m.dispose();geo.dispose();try{P.bloom&&P.bloom.dispose();P.smaa&&P.smaa.dispose();P.ao&&P.ao.dispose&&P.ao.dispose()}catch(e){}};
  return P}};
