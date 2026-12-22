// Offline přehrávání rádia: ukládá pouze /music/* a stránku /radio. Hru (/) vůbec nezasahuje.
const C='usti-offline-v1';
self.addEventListener('install',e=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
async function ranged(req,res){const r=req.headers.get('range');if(!r||!res)return res;const m=/bytes=(\d+)-(\d*)/.exec(r);if(!m)return res;const b=await res.blob(),s=+m[1],e=m[2]?Math.min(+m[2],b.size-1):b.size-1;return new Response(b.slice(s,e+1),{status:206,headers:{'Content-Type':res.headers.get('Content-Type')||'audio/mpeg','Content-Range':`bytes ${s}-${e}/${b.size}`,'Content-Length':e-s+1,'Accept-Ranges':'bytes'}})}
self.addEventListener('fetch',e=>{const q=e.request,u=new URL(q.url);if(q.method!=='GET'||u.origin!==location.origin)return;
 if(/^\/music\//.test(u.pathname)){e.respondWith((async()=>{const c=await caches.open(C),h=await c.match(u.pathname);if(h)return ranged(q,h);return fetch(q)})());return}
 if(q.mode==='navigate'&&(u.pathname==='/radio'||u.pathname==='/soundtrack.html')){e.respondWith((async()=>{try{const r=await fetch(q);if(r.ok){const c=await caches.open(C);c.put('/radio',r.clone())}return r}catch(_){const c=await caches.open(C);return(await c.match('/radio'))||Response.error()}})())}});
