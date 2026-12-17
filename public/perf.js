/* F3 (or ?perf) = diagnostika výkonu: FPS, GPU, počet draw callů, čas renderu. Slouží k hledání lagů na PC. */
(()=>{let el=null,on=/[?&]perf/.test(location.search),last=performance.now(),ft=[],rt=[],gpu='?',wrapped=false,t0=0;
 function gpuName(){try{const g=R3.renderer.getContext(),e=g.getExtension('WEBGL_debug_renderer_info');return e?g.getParameter(e.UNMASKED_RENDERER_WEBGL):g.getParameter(g.RENDERER)}catch(e){return '?'}}
 function wrap(){if(wrapped||typeof R3==='undefined'||!R3.ok||!R3.render)return;wrapped=true;const o=R3.render.bind(R3);try{R3.renderer.info.autoReset=false}catch(e){}R3.render=function(){try{R3.renderer.info.reset()}catch(e){}const a=performance.now();const r=o.apply(null,arguments);rt.push(performance.now()-a);if(rt.length>90)rt.shift();return r};gpu=gpuName()}
 function tick(){const n=performance.now();ft.push(n-last);last=n;if(ft.length>90)ft.shift();wrap();
  if(on){if(!el){el=document.createElement('div');el.style.cssText='position:fixed;left:8px;bottom:8px;z-index:99;background:#000c;color:#9f9;font:12px/1.35 monospace;padding:6px 8px;border-radius:6px;pointer-events:none;white-space:pre;max-width:90vw';document.body.appendChild(el)}
   if(n-t0>500){t0=n;const avg=a=>a.length?a.reduce((x,y)=>x+y,0)/a.length:0,f=avg(ft),r=avg(rt),mx=Math.max(...ft),i=(typeof R3!=='undefined'&&R3.renderer&&R3.renderer.info)||{render:{},memory:{}},soft=/swiftshader|llvmpipe|software|basic render/i.test(gpu);
    el.style.color=soft?'#f66':'#9f9';
    el.textContent=`FPS ${(1000/f).toFixed(0)}  (snímek ${f.toFixed(1)} ms, max ${mx.toFixed(0)} ms)\nRender CPU ${r.toFixed(1)} ms | zbytek hry ${Math.max(0,f-r).toFixed(1)} ms\nGPU: ${gpu}${soft?'  ⚠ SOFTWARE – zapni HW akceleraci!':''}\nDraw ${i.render.calls||0}  Tris ${((i.render.triangles||0)/1000).toFixed(0)}k  Geom ${i.memory.geometries||0}  Tex ${i.memory.textures||0}\nGrafika ${typeof R3!=='undefined'?R3.q:'?'}  PR ${(window.devicePixelRatio||1).toFixed(2)}  ${innerWidth}x${innerHeight}  Reliéf ${typeof TERR!=='undefined'&&TERR.ready?'ZAP':'VYP'}\n[F3 = skrýt]`}}
  requestAnimationFrame(tick)}
 addEventListener('keydown',e=>{if(e.code==='F3'){on=!on;if(!on&&el){el.remove();el=null}e.preventDefault()}});
 requestAnimationFrame(tick)})();

/* Auto-update: when the tab/app becomes visible again (or every 10 min) compare the script versions (?v=) of the live index.html with the ones this page loaded; if different, reload so the newest version always runs. */
(()=>{let busy=false;
 async function chk(){if(busy)return;busy=true;try{const r=await fetch(location.pathname+(location.search||''),{cache:'no-store'});const t=await r.text();const live=[...t.matchAll(/<script[^>]+src="([^"]+)"/g)].map(m=>m[1]).filter(u=>!/^https?:/.test(u)),have=new Set([...document.querySelectorAll('script[src]')].map(e=>e.getAttribute('src')));
  let ok=true;try{const l=+sessionStorage.getItem('updT')||0;if(Date.now()-l<300000)ok=false;else sessionStorage.setItem('updT',Date.now())}catch(e){}
  if(ok&&live.length>5&&live.some(u=>!have.has(u))){try{if(typeof toast==='function')toast('⬆ Nová verze – obnovuji…')}catch(e){}setTimeout(()=>location.reload(),900)}}catch(e){}busy=false}
 setTimeout(chk,5000);document.addEventListener('visibilitychange',()=>{if(!document.hidden)chk()});setInterval(()=>{if(!document.hidden)chk()},600000)})();
