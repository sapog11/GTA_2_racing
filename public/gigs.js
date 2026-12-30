// Paralelní zakázky ve volné jízdě: Taxi (vyzvedni a odvez) a Kurýr (vyzvedni balík a doruč na čas).
// Nabídne se sama každých ~40–70 s, když nejedeš misi. Modré kruhy na mapě/ve městě. Odměna v Kč.
const GIG={ph:'idle',k:null,t:35,from:null,to:null,left:0,ped:null,hp0:0,dist:0,hud:'',n:0,
markers(){if(this.ph==='wait'&&this.from)return[{L:{name:{taxi:'🚕 Zákazník',kuryr:'📦 Balík',drift:'🌀 Drift',radar:'📡 Radar '+this.tgt}[this.k]},x:this.from.x,y:this.from.y,open:true}];if(this.ph==='ride'&&this.to)return[{L:{name:this.k==='taxi'?'🏁 Cíl cesty':'📦 Doručit'},x:this.to.x,y:this.to.y,open:true,sel:true}];return[]},
reset(w){if(this.ped&&w){const i=w.peds.indexOf(this.ped);if(i>=0)w.peds.splice(i,1)}this.ph='idle';this.ped=null;this.hud='';this.t=rr(40,70)},
on(w){return G.mode==='roam'&&!G.zombie&&!G.vs&&!G.online&&SAVE.gigs!==false&&(typeof TUT==='undefined'||SAVE.tutV1)&&w&&w.player&&!w.player.air&&!(typeof RS!=='undefined'&&RS&&RS.target)},
update(w,dt){if(!this.on(w)){if(this.ph!=='idle')this.reset(w);this.hud='';return}
 const p=w.player,sp=Math.hypot(p.vx||0,p.vy||0);
 if(this.ph==='idle'){this.hud='';this.t-=dt;if(this.t>0)return;const q=randWalkTile(w,480,820);if(!q){this.t=8;return}
  {const r=R();this.k=r<.35?'taxi':r<.6?'kuryr':r<.8?'drift':'radar'}this.from={x:q.x,y:q.y};this.tgt=Math.round(clamp(.85*p.st.max*.42,60,200)/5)*5;this.cd=0;this.pts=0;
  if(this.k==='taxi'){const d=makePed('crew',q.x,q.y);d.gig=1;d.stand=true;w.peds.push(d);this.ped=d}
  this.ph='wait';this.left=90;toast({taxi:'🚕 Zákazník čeká — zastav u modrého kruhu',kuryr:'📦 Kurýrní zakázka — vyzvedni balík u modrého kruhu',drift:'🌀 Driftová výzva — jeď do kruhu',radar:'📡 RADAR: projeď modrým kruhem rychlostí aspoň '+this.tgt+' km/h a vyděláš peníze. Pomalejší průjezd se nepočítá.'}[this.k],4.5);return}
 if(this.ph==='wait'){this.left-=dt;const d=Math.hypot(p.x-this.from.x,p.y-this.from.y);this.hud={taxi:'🚕 Zákazník čeká: zajeď do modrého kruhu',kuryr:'📦 Vyzvedni balík v modrém kruhu',drift:'🌀 Jeď do kruhu a driftuj',radar:'📡 RADAR: projeď modrým kruhem min. '+this.tgt+' km/h (teď '+Math.round(sp*.42/zsp())+')'}[this.k]+' • '+Math.round(d/9)+' m • '+Math.max(0,Math.ceil(this.left))+' s';
  if(this.ped&&(w.peds.indexOf(this.ped)<0||this.ped.flee>0)||this.left<=0){toast('Zakázka propadla');this.reset(w);return}
  if(this.ped){this.ped.type='crew';this.ped.stand=true}
  if(this.k==='radar'){this.cd-=dt;if(d<80&&this.cd<=0){const kmh=Math.round(sp*.42/zsp());if(kmh>=this.tgt){const pay=Math.round(6000+this.tgt*60);SAVE.cash+=pay;window.SK&&SK.add(50);SAVE.gigN=(SAVE.gigN||0)+1;save();floatMsg('📡 '+kmh+' km/h! +'+pay.toLocaleString('cs-CZ')+' Kč',2.4);if(Snd.tone)Snd.tone(660,990,.25,'sine',.15);this.reset(w)}else{this.cd=2;floatMsg('📡 Jen '+kmh+' km/h — potřebuješ '+this.tgt,1.4)}}return}
  if(this.k==='drift'){if(d<85){this.ph='play';this.left=35;this.pts=0;this.need=400+Math.round(rr(0,10))*50;floatMsg('🌀 Driftuj! Cíl '+this.need+' bodů za 35 s',2)}return}
  if(d<85&&sp<70){let q=null;for(let i=0;i<20&&!q;i++){const c=randWalkTile(w,1100,2400);if(c&&Math.hypot(c.x-this.from.x,c.y-this.from.y)>900)q=c}
   if(!q){this.reset(w);return}
   this.to={x:q.x,y:q.y};this.dist=Math.hypot(q.x-this.from.x,q.y-this.from.y);this.left=this.dist/(this.k==='taxi'?109:129)+24;this.hp0=p.hp;
   if(this.ped){const i=w.peds.indexOf(this.ped);if(i>=0)w.peds.splice(i,1);this.ped=null}
   this.ph='ride';floatMsg(this.k==='taxi'?'Nastoupil! Jeď jemně 🚕':'Balík naložen! 📦',1.6);if(Snd.ctx)Snd.tone&&Snd.tone(880,1100,.15,'sine',.12)}return}
 if(this.ph==='play'){this.left-=dt;const lat=Math.abs(-Math.sin(p.a)*p.vx+Math.cos(p.a)*p.vy),ang=sp>1?Math.asin(clamp(lat/sp,0,1)):0;if(ang>.24&&sp>80)this.pts+=ang*sp*dt*1.4;if(p.crashT&&w.t-p.crashT<.05)this.pts=Math.max(0,this.pts-150);
  this.hud='🌀 Drift '+Math.floor(this.pts)+' / '+this.need+' • '+Math.max(0,Math.ceil(this.left))+' s';
  if(this.pts>=this.need){const pay=Math.round(7000+this.need*8);SAVE.cash+=pay;window.SK&&SK.add(50);SAVE.gigN=(SAVE.gigN||0)+1;save();floatMsg('🌀 Splněno! +'+pay.toLocaleString('cs-CZ')+' Kč',2.4);if(Snd.tone)Snd.tone(660,990,.25,'sine',.15);this.reset(w);return}
  if(this.left<=0){floatMsg('🌀 Nestihl jsi to ('+Math.floor(this.pts)+' / '+this.need+')',2);this.reset(w)}return}
 if(this.ph==='ride'){this.left-=dt;const d=Math.hypot(p.x-this.to.x,p.y-this.to.y);this.hud=(this.k==='taxi'?'🚕 Cíl':'📦 Doručit')+' • '+Math.round(d/9)+' m • '+Math.max(0,Math.ceil(this.left))+' s';
  if(this.left<=0){floatMsg(this.k==='taxi'?'Zákazník vystoupil naštvaný 😠':'Balík je pozdě 😕',2);this.reset(w);return}
  if(d<90&&sp<80){const hurt=this.hp0-p.hp>p.maxhp*.2,fast=this.left>this.dist/300;let pay=Math.round(2500+this.dist*(this.k==='taxi'?1.3:1.6));if(hurt&&this.k==='taxi')pay=Math.round(pay*.5);let tip=fast&&!hurt?Math.round(pay*.35):0;
   SAVE.cash+=pay+tip;window.SK&&SK.add(50);SAVE.gigN=(SAVE.gigN||0)+1;save();this.n++;floatMsg((this.k==='taxi'?(hurt?'Dojeli jsme… ':'Díky, jelo se skvěle! '):'Balík doručen! ')+'+'+(pay+tip).toLocaleString('cs-CZ')+' Kč'+(tip?' (dýško '+tip+')':''),2.4);if(Snd.ctx&&Snd.tone)Snd.tone(660,990,.25,'sine',.15);this.reset(w)}}}};
