/* Zombie mód na pomalém internetu: nejdřív jen to, bez čeho se nedá hrát (auto, tři zombíci), zbytek se dotáhne za jízdy po pár souborech. */
const LQ={on:false,free:false,q:[],n:0,done:new Set(),b:{},t0:0,
 NEED:{'cars/ai/z1z.glb':1589e3,'zombie3/runner.glb':565e3,'zombie3/woman.glb':531e3,'zombie3/skinny.glb':625e3},
 PRI:[[/fx\/(minigun|rockets|launcher)/,1],[/fx\/pk_/,2],[/city\/(lamp|limew|sprucew|bins|busstop)\.glb/,2],[/zombie3\/(tank|crawler|boomer|spitter)/,3],[/zombie3\//,4],[/ai\/traffic_z/,4],[/koncept\//,4],[/city\//,5],[/xmas\//,6],[/lm\//,6],[/ai\/(civka|traffic_)/,7]],
 key(u){for(const k in this.NEED)if(u.includes(k))return k},
 pri(u){for(const[r,p]of this.PRI)if(r.test(u))return p;return 9},
 start(){if(this.on)return;this.on=true;this.t0=performance.now();setTimeout(()=>this.open(),45000)},
 L:[],later(f){if(this.on&&!this.free)this.L.push(f);else f()},
 open(){if(!this.free){this.free=true;this.pump();this.L.splice(0).forEach((f,i)=>setTimeout(f,2500+i*400))}},
 fin(k){this.done.add(k);this.b[k]=1;if(Object.keys(this.NEED).every(x=>this.done.has(x)))this.open()},
 pump(){while(this.free&&this.n<4&&this.q.length){let i=0;for(let j=1;j<this.q.length;j++)if(this.q[j].p<this.q[i].p)i=j;const e=this.q.splice(i,1)[0];this.n++;e.run()}},
 prog(){let s=0,a=0;for(const k in this.NEED){a+=this.NEED[k];s+=this.NEED[k]*(this.b[k]||0)}return s/a},
 patch(L){const me=this,o=L.prototype.load;L.prototype.load=function(u,ok,pr,er){
   if(!me.on)return o.call(this,u,ok,pr,er);const k=me.key(u);
   if(k){if(!me.b[k])me.b[k]=.001;return o.call(this,u,g=>{try{ok&&ok(g)}finally{me.fin(k)}},e=>{if(!me.done.has(k))me.b[k]=Math.min(.97,Math.max(me.b[k],e.loaded/(e.lengthComputable&&e.total||me.NEED[k]*1.9)));pr&&pr(e)},e=>{me.fin(k);er&&er(e)})}
   let d=0;const nx=()=>{if(d)return;d=1;me.n--;me.pump()};me.q.push({p:me.pri(u),run:()=>{setTimeout(nx,30000);o.call(this,u,g=>{try{ok&&ok(g)}finally{nx()}},pr,e=>{try{er&&er(e)}finally{nx()}})}});me.pump()}}};
if(/[?&]zombie/.test(location.search))LQ.start();
