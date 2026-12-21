// Úvodní tutoriál „Prvních 2 minuty“: krátké kroky s detekcí splnění (plyn → zatáčka → nitro → smyk → mise).
// Spustí se po zavření nápovědy, jen jednou (SAVE.tutV1). Lze přeskočit křížkem.
const TUT={i:-1,t:0,ang:0,la:null,done:false,el:null,
S(){const t=typeof isTouch!=='undefined'&&isTouch;return[
 {ic:'🚗',h:'Rozjeď se',p:t?'Ťukni na <b>▲</b> nebo táhni prstem — auto pojede.':'Drž <b>↑</b> (nebo W) — auto pojede.',ok:(p,sp)=>sp>70},
 {ic:'↔️',h:'Zatoč',p:t?'Táhni doleva a doprava, nebo použij <b>◀ ▶</b>.':'Zatáčej šipkami <b>← →</b> (nebo A D).',ok:()=>this.ang>1.1},
 {ic:'🔥',h:'Nitro',p:t?'Ťukni na tlačítko <b>NITRO</b> při jízdě rovně.':'Stiskni <b>MEZERNÍK</b> při jízdě rovně.',ok:p=>!!p.boost},
 {ic:'🌀',h:'Smyk (drift)',p:t?'Ve vyšší rychlosti zatoč a krátce přibrzdi <b>▼</b> — auto se rozkluzne.':'Ve vyšší rychlosti zatoč a stiskni <b>SHIFT</b> — auto se rozkluzne.',ok:()=>typeof DR!=='undefined'&&(DR.score>0||DR.time>0),skip:28},
 {ic:'⭐',h:'Mise a zakázky',p:'<b>Žlutý kruh</b> = příběhová mise (jeď podle žluté navigace). <b>Modrý kruh</b> = zakázka navíc: taxi, kurýr, radar, drift.',ok:()=>false,skip:12}]},
mk(){if(this.el)return;const d=document.createElement('div');d.id='coach';d.style.cssText='position:fixed;left:50%;top:calc(max(10px,env(safe-area-inset-top)) + 100px);transform:translateX(-50%);z-index:30;max-width:min(88vw,420px);background:rgba(12,16,28,.88);border:1px solid rgba(255,204,26,.6);border-radius:12px;padding:10px 34px 10px 12px;color:#fff;font:600 13px/1.35 Oswald,sans-serif;box-shadow:0 4px 18px #0008;display:none;pointer-events:auto';d.innerHTML='<div id="coachT"></div><div id="coachB" style="position:absolute;left:12px;right:12px;bottom:4px;height:3px;background:#ffffff22;border-radius:2px"><i style="display:block;height:100%;width:0;background:#ffcc1a;border-radius:2px"></i></div><span id="coachX" style="position:absolute;right:8px;top:4px;font-size:18px;cursor:pointer;opacity:.7">✕</span>';document.body.appendChild(d);this.el=d;d.querySelector('#coachX').onclick=()=>this.finish(false)},
show(){const s=this.S()[this.i];this.mk();this.el.querySelector('#coachT').innerHTML='<span style="font-size:18px">'+s.ic+'</span> <b style="color:#ffcc1a">'+(this.i+1)+'/5 '+s.h+'</b><br><span style="font-weight:500">'+s.p+'</span>';this.el.style.display='block';this.t=0},
finish(ok){this.done=true;SAVE.tutV1=1;if(ok){SAVE.cash+=3000;floatMsg('Hotovo! +3 000 Kč 🎉',2.4)}save();if(this.el)this.el.style.display='none'},
next(){if(Snd.ctx&&Snd.tone)Snd.tone(700,1000,.12,'sine',.1);this.i++;if(this.i>=5){this.finish(true);return}this.show()},
update(w,dt){if(this.done||SAVE.tutV1)return;if(typeof isTouch!=='undefined'&&isTouch){SAVE.tutV1=1;save();return}const p=w&&w.player;if(!p||G.mode!=='roam'||G.zombie||G.vs||G.online||p.air||!SAVE.helpV1){if(this.el&&this.i>=0)this.el.style.display=(G.mode==='roam'&&!(p&&p.air))?this.el.style.display:'none';return}
 if(this.i<0){this.i=0;this.la=p.a;this.show();return}
 if(this.el.style.display==='none')this.el.style.display='block';
 const sp=Math.hypot(p.vx||0,p.vy||0);if(this.la!=null){let d=p.a-this.la;d=Math.atan2(Math.sin(d),Math.cos(d));if(sp>30)this.ang+=Math.abs(d)}this.la=p.a;
 this.t+=dt;const s=this.S()[this.i];if(s.ok(p,sp)){if(this.i===1)this.ang=0;this.next();return}
 const lim=s.skip||40;this.el.querySelector('#coachB i').style.width=Math.min(100,this.t/lim*100)+'%';if(this.t>lim){if(this.i===1)this.ang=0;this.next()}}};
