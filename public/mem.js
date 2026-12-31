/* Paměť na telefonu (31.12.2026): hra brala přes 2,5 GB, iPhone ji po HRÁT / ZOMBIE zabil a hráč skončil zpátky na úvodní obrazovce.
   1) textury modelů se na dotykových zařízeních hned po načtení zmenší (na malém displeji to není vidět)
   2) když hra přesto spadne, příští spuštění jede v úsporném režimu */
const MEM={touch:(('ontouchstart' in window)||matchMedia('(pointer:coarse)').matches)&&!/[?&]rec/.test(location.search),safe:false,n:0,
 get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{v===null?localStorage.removeItem(k):localStorage.setItem(k,v)}catch(e){}},
 mark(){this.set('memSafe',String(Date.now()))},
 init(){if(!this.touch)return;if(this.get('memRun')){this.mark();this.crash=true}
  this.safe=Date.now()-(+this.get('memSafe')||0)<14*864e5;
  /* značka platí, jen dokud je hra vidět: když ji systém zabije, zůstane; při odchodu z hry se smaže */
  const on=()=>this.set('memRun',document.hidden?null:'1');on();document.addEventListener('visibilitychange',on);addEventListener('pagehide',()=>this.set('memRun',null));addEventListener('pageshow',on);
  if(this.crash)setTimeout(()=>{try{AN.ev('mem_crash')}catch(e){}},4000)},
 /* strana textury v px: [barva, ostatní mapy] */
 cap(u){const own=/cars\/ai\/(?!traffic_)|koncept\/|planes\/|\/lm\//.test(u);const c=own?[1024,512]:[512,256];return this.safe?[c[0]/2,c[1]/2]:c},
 async one(im,m){const w=im.width,h=im.height,k=m/Math.max(w,h);if(!(k<1))return im;const W=Math.max(1,Math.round(w*k)),H=Math.max(1,Math.round(h*k));let o=null;
  try{o=await createImageBitmap(im,{resizeWidth:W,resizeHeight:H,resizeQuality:'medium',premultiplyAlpha:'none',colorSpaceConversion:'none'});if(o.width!==W||o.height!==H){o.close();o=null}}catch(e){o=null}
  if(!o){o=document.createElement('canvas');o.width=W;o.height=H;o.getContext('2d').drawImage(im,0,0,W,H)}
  if(im.close)im.close();this.n++;return o},
 async shrink(g,u){const S=new Map(),C=this.cap(u);for(const sc of g.scenes||[g.scene])sc.traverse(o=>{for(const m of[].concat(o.material||[]))for(const k in m){const t=m[k];if(!t||!t.isTexture||t.isCompressedTexture||t.isDataTexture||!t.source||!t.source.data)continue;const col=k==='map'||k==='emissiveMap',e=S.get(t.source);if(!e)S.set(t.source,{col});else e.col=e.col||col}});
  await Promise.all([...S].map(async([s,e])=>{try{s.data=await this.one(s.data,C[e.col?0:1])}catch(x){console.warn('mem',x)}}))},
 patch(L){if(!this.touch)return;const me=this,o=L.prototype.load;L.prototype.load=function(u,ok,pr,er){return o.call(this,u,g=>{me.shrink(g,String(u)).catch(()=>{}).then(()=>{try{ok&&ok(g)}catch(e){console.error(e);er&&er(e)}})},pr,er)}}};
/* Návrat do hry: iPhone skryté hře bere grafickou paměť, nebo ji celou ukončí. Pak se načte znovu a vrátí hráče do zombie, ne do menu */
Object.assign(MEM,{fr:0,back:false,rl:0,
 /* nové načtení až ve chvíli, kdy je hra vidět (na pozadí by zůstala viset) */
 again(){if(this.rl)return;this.rl=1;const go=()=>setTimeout(()=>location.reload(),300);if(!document.hidden)return go();const f=()=>{if(!document.hidden){document.removeEventListener('visibilitychange',f);go()}};document.addEventListener('visibilitychange',f)},
 /* po návratu: ztracená grafika nebo stojící smyčka hry = načíst znovu */
 wake(){if(document.hidden||this.rl)return;const f0=this.fr;let n=0;const t=setInterval(()=>{if(document.hidden||this.fr!==f0&&!this.gone())return clearInterval(t);if(++n>=3){clearInterval(t);this.mark();this.again()}},1500)},
 gone(){try{return R3.renderer.getContext().isContextLost()}catch(e){return false}},
 keep(){if(this.rl||typeof G==='undefined')return;if(G.zombie&&!G.zombie.dead)this.set('zRun',String(Date.now()));else if(G.mode)this.set('zRun',null)},
 resume(){if(!this.touch)return;this.back=Date.now()-(+this.get('zRun')||0)<9e5;this.set('zRun',null);
  document.addEventListener('visibilitychange',()=>{this.keep();this.wake()});setInterval(()=>this.keep(),2000);addEventListener('pagehide',()=>{if(!this.rl)this.set('zRun',null)});
  if(this.back&&!/[?&]/.test(location.search))addEventListener('load',()=>setTimeout(()=>{try{if(G.mode==='ambient'&&!G.zIntro&&!G.zombie){zombieIntro();toast('Hra se obnovila. Pokračuj tam, kde jsi skončil.')}}catch(e){console.warn('back',e)}},300))}});
MEM.init();MEM.resume();
