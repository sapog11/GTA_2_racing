// Úspěchy + denní cíle + série dní. Vše lokálně v SAVE (SAVE.st, SAVE.ach, SAVE.dl, SAVE.streak).
// Statistiky: km (ujeto), drift (body), gigs (zakázky), miss (splněné mise), zk (zombie), cars (auta v garáži).
const ACH={last:null,lastZ:0,dirty:0,tSave:0,
LIST:[
 {id:'km1',ic:'🛣',n:'První kilometr',s:'km',t:1,r:2000},{id:'km2',ic:'🛣',n:'Maraton po Ústí',s:'km',t:42,r:10000},{id:'km3',ic:'🛣',n:'Kolem Česka',s:'km',t:200,r:30000},
 {id:'dr1',ic:'🌀',n:'Začátečník driftu',s:'drift',t:1500,r:2000},{id:'dr2',ic:'🌀',n:'Driftař z Klíše',s:'drift',t:15000,r:10000},{id:'dr3',ic:'🌀',n:'Král smyku',s:'drift',t:80000,r:30000},
 {id:'gg1',ic:'🚕',n:'První zakázka',s:'gigs',t:1,r:2000},{id:'gg2',ic:'🚕',n:'Taxikář a kurýr',s:'gigs',t:12,r:10000},{id:'gg3',ic:'🚕',n:'Šéf zakázek',s:'gigs',t:50,r:30000},
 {id:'ms1',ic:'⭐',n:'První mise',s:'miss',t:1,r:3000},{id:'ms2',ic:'⭐',n:'Příběh pokračuje',s:'miss',t:6,r:12000},{id:'ms3',ic:'⭐',n:'Pán města',s:'miss',t:15,r:40000},
 {id:'zk1',ic:'🧟',n:'Zombie lovec',s:'zk',t:15,r:3000},{id:'zk2',ic:'🧟',n:'Apokalypsa',s:'zk',t:150,r:15000},{id:'zk3',ic:'🧟',n:'Poslední naděje',s:'zk',t:600,r:40000},
 {id:'ca1',ic:'🚗',n:'Sběratel',s:'cars',t:3,r:4000},{id:'ca2',ic:'🚗',n:'Plná garáž',s:'cars',t:8,r:15000}],
POOL:[{s:'km',t:3,l:'Ujeď 3 km',u:'km'},{s:'km',t:6,l:'Ujeď 6 km',u:'km'},{s:'drift',t:1500,l:'Nadriftuj 1 500 bodů',u:'b'},{s:'gigs',t:2,l:'Splň 2 zakázky (taxi, kurýr, radar, drift)',u:''},{s:'miss',t:1,l:'Dokonči misi',u:''},{s:'zk',t:25,l:'Znič 25 zombie',u:''}],
get st(){return SAVE.st||(SAVE.st={km:0,drift:0,gigs:0,miss:0,zk:0,cars:1})},
val(k){const s=this.st;if(k==='gigs')return Math.max(s.gigs,SAVE.gigN||0);if(k==='miss')return Math.max(s.miss,Object.keys(SAVE.done||{}).length);if(k==='cars')return Math.max(s.cars,(SAVE.owned||[]).length);return s[k]||0},
day(){const d=new Date();return d.getFullYear()+'-'+(d.getMonth()+1)+'-'+d.getDate()},
snap(){return{km:this.val('km'),drift:this.val('drift'),gigs:this.val('gigs'),miss:this.val('miss'),zk:this.val('zk')}},
daily(){const k=this.day();let D=SAVE.dl;if(D&&D.d===k)return D;const y=new Date(Date.now()-864e5),yk=y.getFullYear()+'-'+(y.getMonth()+1)+'-'+y.getDate();SAVE.streak=(D&&D.d===yk)?(SAVE.streak||0)+1:1;
 let h=0;for(const c of k)h=(h*31+c.charCodeAt(0))>>>0;const pool=this.POOL.slice(),pick=[];for(let i=0;i<3;i++){const j=(h+i*7)%pool.length;pick.push(pool.splice(j,1)[0])}
 SAVE.dl=D={d:k,base:this.snap(),goals:pick,claimed:[0,0,0],bonus:0};save();return D},
prog(g,D){return Math.min(g.t,Math.max(0,this.val(g.s)-D.base[g.s]))},
cong(t,sub,big){this._q=this._q||[];this._q.push([t,sub,big]);if(!this._qb)this._qn()},
_qn(){const it=this._q.shift();if(!it){this._qb=0;return}this._qb=1;let e=document.getElementById('achC');if(!e){e=document.createElement('div');e.id='achC';e.style.cssText='position:fixed;left:50%;top:calc(max(70px,env(safe-area-inset-top)) + 40px);transform:translate(-50%,-20px) scale(.9);z-index:70;background:linear-gradient(135deg,#7a2bd6,#c8102e 60%,#ff9a1a);color:#fff;font:700 20px Oswald,sans-serif;padding:14px 26px 12px;border-radius:16px;box-shadow:0 8px 40px #000c,0 0 0 2px #ffcc1a;text-align:center;opacity:0;transition:opacity .35s,transform .35s;pointer-events:none;max-width:88vw;letter-spacing:.4px';document.body.appendChild(e)}
 e.innerHTML='<div style="font-size:13px;letter-spacing:3px;color:#ffe08a">🎉 GRATULUJEME! 🎉</div>'+it[0]+(it[1]?'<div style="font-weight:600;font-size:16px;color:#ffe08a;margin-top:2px">'+it[1]+'</div>':'');
 requestAnimationFrame(()=>{e.style.opacity=1;e.style.transform='translate(-50%,0) scale(1)'});
 try{if(Snd.ctx&&Snd.tone){[523,659,784,1047].forEach((f,i)=>setTimeout(()=>Snd.tone(f,f*1.01,.22,'triangle',.12),i*110))}}catch(_){}
 setTimeout(()=>{e.style.opacity=0;e.style.transform='translate(-50%,-20px) scale(.9)'},4300);setTimeout(()=>this._qn(),4800)},
toast(t,sub){let e=document.getElementById('achT');if(!e){e=document.createElement('div');e.id='achT';e.style.cssText='position:fixed;left:50%;top:calc(max(10px,env(safe-area-inset-top)) + 8px);transform:translateX(-50%);z-index:60;background:linear-gradient(135deg,#7a2bd6,#c8102e);color:#fff;font:700 14px Oswald,sans-serif;padding:8px 16px;border-radius:12px;box-shadow:0 4px 20px #000a;text-align:center;display:none;pointer-events:none';document.body.appendChild(e)}
 e.innerHTML=t+(sub?'<br><span style="font-weight:500;opacity:.85">'+sub+'</span>':'');e.style.display='block';clearTimeout(this._tt);this._tt=setTimeout(()=>e.style.display='none',3800);if(Snd.ctx&&Snd.tone){Snd.tone(660,990,.2,'sine',.12);setTimeout(()=>Snd.tone(990,1320,.2,'sine',.1),160)}},
check(){SAVE.ach=SAVE.ach||{};for(const a of this.LIST){if(SAVE.ach[a.id])continue;if(this.val(a.s)>=a.t){SAVE.ach[a.id]=1;SAVE.cash+=a.r;this.dirty=1;this.cong(a.ic+' Úspěch: '+a.n,'+'+a.r.toLocaleString('cs-CZ')+' Kč')}}
 const D=this.daily();D.goals.forEach((g,i)=>{if(!D.claimed[i]&&this.prog(g,D)>=g.t){D.claimed[i]=1;SAVE.cash+=4000;this.dirty=1;this.cong('📅 Denní cíl splněn','+4 000 Kč')}});
 if(!D.bonus&&D.claimed.every(Boolean)){D.bonus=1;const b=2000*Math.min(SAVE.streak||1,7);SAVE.cash+=b;this.dirty=1;this.cong('🔥 Všechny cíle! Série '+(SAVE.streak||1)+' dní','+'+b.toLocaleString('cs-CZ')+' Kč')}},
update(w,dt){const p=w&&w.player;if(!p||p.air&&false)return;const s=this.st;
 if(this.last){const d=Math.hypot(p.x-this.last.x,p.y-this.last.y);if(d<400&&!p.air)s.km+=d/9/1000}this.last={x:p.x,y:p.y};
 if(G.zombie&&G.zombie.kills!=null){const k=G.zombie.kills;if(k>this.lastZ)s.zk+=k-this.lastZ;this.lastZ=k}else this.lastZ=0;
 this.tc=(this.tc||0)-dt;if(this.tc<=0){this.tc=1.5;this.check()}
 this.tSave-=dt;if(this.tSave<=0){this.tSave=30;if(this.dirty){this.dirty=0;save()}}},
open(){let el=document.getElementById('achOv');if(!el){el=document.createElement('div');el.id='achOv';el.style.cssText='position:fixed;inset:0;z-index:70;background:rgba(6,8,16,.98);overflow:auto;padding:max(14px,env(safe-area-inset-top)) 14px 24px;color:#fff;font-family:Oswald,sans-serif;display:none';document.body.appendChild(el)}
 this.check();const D=this.daily();const bar=(v,t,c)=>'<div style="height:6px;background:#ffffff22;border-radius:3px;margin-top:4px"><i style="display:block;height:100%;width:'+Math.min(100,v/t*100)+'%;background:'+c+';border-radius:3px"></i></div>';
 let h='<div style="max-width:520px;margin:0 auto"><div style="display:flex;justify-content:space-between;align-items:center"><b style="font-size:24px">🏆 ÚSPĚCHY A CÍLE</b><button class="btn sm dark" id="achX">✖</button></div>';
 h+='<div style="margin:12px 0 6px;font-size:16px;color:#ffcc1a">📅 Denní cíle • 🔥 série '+(SAVE.streak||1)+' dní</div>';
 D.goals.forEach((g,i)=>{const v=this.prog(g,D),dn=D.claimed[i];h+='<div style="background:#ffffff10;border-radius:10px;padding:8px 12px;margin:6px 0">'+(dn?'✅ ':'')+g.l+' <span style="float:right;opacity:.8">'+(g.u==='km'?v.toFixed(1):Math.floor(v))+' / '+g.t+'</span>'+bar(v,g.t,dn?'#3ad06a':'#ffcc1a')+'<div style="font-size:12px;opacity:.7;margin-top:2px">odměna 4 000 Kč</div></div>'});
 h+='<div style="font-size:12px;opacity:.75">Splň všechny tři → bonus '+(2000*Math.min(SAVE.streak||1,7)).toLocaleString('cs-CZ')+' Kč (roste s sérií, max 7 dní). Cíle se mění každý den.</div>';
 {const R=SAVE.rec||{},ids=Object.keys(R.t||{});h+='<div style="margin:16px 0 6px;font-size:16px;color:#ffcc1a">🏁 Osobní rekordy</div><div style="background:#ffffff10;border-radius:10px;padding:8px 12px;margin:6px 0">🌀 Nejlepší drift: <b>'+Math.floor(R.drift||0)+'</b> b</div>';for(const id of ids){const L=typeof LEVELS!=='undefined'&&LEVELS.find(l=>l.id===id);h+='<div style="background:#ffffff10;border-radius:10px;padding:8px 12px;margin:6px 0">⏱ '+(L?L.name:id)+': <b>'+R.t[id]+' s</b></div>'}if(!ids.length)h+='<div style="font-size:12px;opacity:.7">Dokonči misi a uvidíš nejlepší čas.</div>'}
 const done=this.LIST.filter(a=>SAVE.ach&&SAVE.ach[a.id]).length;h+='<div style="margin:16px 0 6px;font-size:16px;color:#ffcc1a">🏅 Úspěchy '+done+' / '+this.LIST.length+'</div>';
 for(const a of this.LIST){const ok=SAVE.ach&&SAVE.ach[a.id],v=Math.min(a.t,this.val(a.s));h+='<div style="background:#ffffff10;border-radius:10px;padding:8px 12px;margin:6px 0;'+(ok?'':'opacity:.85')+'">'+a.ic+' <b>'+a.n+'</b>'+(ok?' ✅':'')+'<span style="float:right;opacity:.8">'+(a.s==='km'?v.toFixed(1):Math.floor(v))+' / '+a.t+'</span>'+bar(v,a.t,ok?'#3ad06a':'#9b5cff')+'<div style="font-size:12px;opacity:.7;margin-top:2px">odměna '+a.r.toLocaleString('cs-CZ')+' Kč</div></div>'}
 h+='</div>';el.innerHTML=h;el.style.display='block';document.getElementById('achX').onclick=()=>{el.style.display='none'}}};
if(typeof AN!=='undefined'){const _e=AN.ev;AN.ev=function(n,d){try{if(n==='drift'&&d&&d.points){ACH.st.drift+=d.points;const R=SAVE.rec||(SAVE.rec={t:{}});if(d.points>(R.drift||0)){R.drift=d.points;ACH.dirty=1}}if(n==='mission_end'&&d&&d.result==='win'&&d.mission){const R=SAVE.rec||(SAVE.rec={t:{}});R.t=R.t||{};if(!R.t[d.mission]||d.seconds<R.t[d.mission]){const nw=!!R.t[d.mission];R.t[d.mission]=d.seconds;ACH.dirty=1;if(nw)setTimeout(()=>ACH.toast('🏁 Nový rekord!',d.seconds+' s'),1800)}}}catch(e){}return _e.apply(this,arguments)}}
