/* Boti ve městě – volná jízda: auta-boti jezdí po ulicích, každý sám za sebe (střílí po sobě i po hráči).
   Hráč za sestřel dostává peníze, série ×2…×4. Mise fungují dál. Vypnutí: PAUZA → Boti ve městě. */
const BW={kills:0,deaths:0,streak:0,lastK:-99,spawnT:0,grace:0,hudT:0,feed:[],had:0};
const BOT_N=['Kája','Pepa Turbo','Denis','Žanetka','Bóďa','Míra Nitro','Šnek','Tonda','Radek V8','Lenka','Vašek','Jarda Drift','Ťapka','Bobr','Zdena','Kuba'];
const BOT_C=['#ff3d6e','#ffcc1a','#3ddc84','#4db8ff','#c04dff','#ff8a1e','#00e5ff','#ff2ec8'];
const BOT_OUR=['civka','dzip','krosik','felda','golfik','bavorak','imprezka','supka']; // only the detailed garage models (not the simple Kenney ones), never Koncept Z
// bot level = weapon level (0–3) + car class (price) -> more HP, stronger/faster guns and a bigger reward
const BOT_WL=[{spd:900,dmg:5,cnt:1,fi:.12,rk:.04},{spd:1000,dmg:6.5,cnt:1,fi:.1,rk:.06},{spd:1150,dmg:8,cnt:2,fi:.1,rk:.08},{spd:1350,dmg:10,cnt:2,fi:.08,rk:.12}];
const BOT_TUNE=()=>({wing:1,armor:1,low:1,tint:1,fin:'metal',rims:['five','te','multi','split'][Math.random()*4|0],hl:'slim',tl:'bar',trim:'chrome',glow:['#19ffd0','#ff2e9a','#ffd21a','#3aa0ff','#8cff3a'][Math.random()*5|0],p1:BOT_C[Math.random()*BOT_C.length|0]});
const BOT_FAST=['supka','imprezka','bavorak','golfik','felda','civka'],BOT_OFF=['dzip','krosik'];
const BOT_T=['traffic_sedan','traffic_jeep','traffic_taxi','traffic_kombi','traffic_mpv','traffic_mini'];
function botOn(){return G.mode==='roam'&&!G.zombie&&!G.vs&&!G.online&&SAVE.bots!==false&&typeof RG!=='undefined'&&RG&&RG.edges&&RG.edges.length}
function botMax(){return isTouch?5:8}
function botLOS(a,b){for(let k=1;k<5;k++){const x=a.x+(b.x-a.x)*k/5,y=a.y+(b.y-a.y)*k/5;if(isSolid(tileAt(Math.floor(x/T),Math.floor(y/T))))return false}return true}
function botReroute(c){const n=rgNear(c.x,c.y);if(n==null){c.path=null;return}c.rgEnd=n;c.rgE=null;c.path=[{x:c.x,y:c.y}];c.pi=0;civExtend(c);if(c.path.length>1)c.pi=1}
// a group of bots around one spot on the road, 750–1400 px from the player (so fights happen ahead of you)
function botSpawnGroup(w,n){const p=w.player;if(!p)return;const far=[];
  for(const E of RG.edges){if(E.w<1||E.pts.length<2)continue;const m=E.pts[E.pts.length>>1],d=Math.hypot(m.x-p.x,m.y-p.y);if(d>700&&d<1500)far.push(m)}
  if(!far.length)return;const C=pick(far),near=RG.edges.filter(E=>{if(E.w<1||E.pts.length<2)return false;const m=E.pts[E.pts.length>>1];return Math.hypot(m.x-C.x,m.y-C.y)<520});
  const used=new Set(w.cars.filter(c=>c.bot&&!c.wreck).map(c=>c.name));let made=0,runner=null,runFast=Math.random()<.5;
  for(let t=0;t<n*6&&made<n&&near.length;t++){const E=pick(near),dir=Math.random()<.5?1:-1,pts=lanePts(E,dir);if(pts.length<2)continue;const j=1+((Math.random()*(pts.length-1))|0),p0=pts[j-1],p1=pts[j];
    if(Math.hypot(p1.x-p.x,p1.y-p.y)<600||w.cars.some(o=>Math.hypot(o.x-p1.x,o.y-p1.y)<70))continue;
    const nm=BOT_N.filter(x=>!used.has(x)),name=nm.length?pick(nm):pick(BOT_N);used.add(name);const col=pick(BOT_C),tid=pick(made===0?(runFast?BOT_FAST:BOT_OFF):(Math.random()<.65?(runFast?BOT_OFF:BOT_FAST):BOT_OUR)),CS=CARS.find(x=>x.id===tid)||{};
    const c=makeCar({tid,col,max:Math.max(rr(170,195),(CS.max||160)*1.05),acc:Math.max(190,(CS.acc||175)*1.15),turn:Math.max(2.8,CS.turn||2.8),grip:Math.max(6.8,CS.grip||6.8),hp:Math.max(420,(CS.hp||100)*4),L:CS.L||42,Wd:CS.Wd||20},p1.x,p1.y,Math.atan2(p1.y-p0.y,p1.x-p0.x),'rival');
    const wl=Math.random()*4|0,cls=Math.min(3,Math.round((CS.price||0)/100000));Object.assign(c,{bot:1,gang:1,name,col,aiId:tid,tune:BOT_TUNE(),tT:rr(0,.5),fT:rr(.5,1.5),burst:0,kills:0,wl,lvl:1+wl+cls});c.hp=c.maxhp=Math.round(c.hp*1.4*(1+.3*wl));c.name=name+' '+'★'.repeat(Math.min(5,c.lvl>5?5:c.lvl));c.v=70;c.vx=Math.cos(c.a)*70;c.vy=Math.sin(c.a)*70;
    c.path=pts.slice(j);c.pi=0;c.rgE=E;c.rgEnd=dir>0?E.b:E.a;
    if(made===0){c.role='run';runner=c}else{c.role='chase';c.prey=runner;c.name='🚨 '+c.name}
    if(made>0&&runner){/* chasers start 110–260 px behind the runner on the same lane */const back=110+made*70,ux=Math.cos(runner.a),uy=Math.sin(runner.a),lx=-uy*(made%2?18:-18),ly=ux*(made%2?18:-18);c.x=runner.x-ux*back+lx;c.y=runner.y-uy*back+ly;c.a=runner.a;c.path=runner.path.slice();c.pi=runner.pi;c.rgE=runner.rgE;c.rgEnd=runner.rgEnd;if(w.cars.some(o=>o!==c&&Math.hypot(o.x-c.x,o.y-c.y)<45)||isSolid(tileAt(Math.floor(c.x/T),Math.floor(c.y/T))))continue}
    w.cars.push(c);made++}}
function botFire(w,c,a,d){const ca=Math.cos(c.a),sa=Math.sin(c.a),L=BOT_WL[c.wl|0]||BOT_WL[0];a+=rr(-.07,.07);
  if(d>220&&Math.random()<L.rk){w.bullets.push({x:c.x+ca*c.L*.6,y:c.y+sa*c.L*.6,vx:Math.cos(a)*720+c.vx*.5,vy:Math.sin(a)*720+c.vy*.5,life:1.2,dmg:0,ex:1,rad:85,edmg:60+c.wl*15,rk:1,own:c});c.fT=rr(1.2,2);return}
  for(let k=0;k<L.cnt;k++){const aa=a+(L.cnt>1?(k?.04:-.04):0);w.bullets.push({x:c.x+ca*c.L*.55,y:c.y+sa*c.L*.55,vx:Math.cos(aa)*L.spd+c.vx,vy:Math.sin(aa)*L.spd+c.vy,life:.6,dmg:L.dmg,own:c})}
  c.burst++;if(c.burst>=8){c.burst=0;c.fT=rr(.7,1.4)}else c.fT=L.fi;
  const p=w.player;if(p&&Math.hypot(c.x-p.x,c.y-p.y)<650&&Math.random()<.35&&Snd.ping)Snd.ping(.015)}
function botAI(w,c,dt){
  if(c.wreck)return{thr:0,steer:0};
  if(c.rev>0){c.rev-=dt;return{thr:-1,steer:-(c.revSteer||1)}}
  const p=w.player;c.tT-=dt;
  if(c.tT<=0){c.tT=rr(.6,1.1);let best=null,bd=700;
    for(const o of w.cars){if(o===c||o.wreck||o.air||!(o.bot||o===p))continue;if(o===p&&BW.grace>0)continue;const d=Math.hypot(o.x-c.x,o.y-c.y)*(o===p?(c.lastBy===p?.5:.7):1);if(d<bd){bd=d;best=o}}
    c.tgt=best}
  // runners flee at full speed along the lanes; chasers hunt their prey (or the player) and swerve around obstacles instead of ramming
  let tx,ty,want=c.st.max*(c.role==='run'?.97:1.02);const t=c.tgt;
  if(t&&!t.wreck&&!t.air&&!(t===p&&BW.grace>0)){const d=Math.hypot(t.x-c.x,t.y-c.y);c.fT-=dt;
    if(c.fT<=0&&d<560&&botLOS(c,t)){const lead=d/900;botFire(w,c,Math.atan2(t.y+(t.vy||0)*lead-c.y,t.x+(t.vx||0)*lead-c.x),d)}}
  if(c.lost||!c.path){c.lost=0;botReroute(c)}if(!c.path)return{thr:0,steer:0};
  if(c.pi>=c.path.length-3)civExtend(c);const P=c.path[c.pi];if(!P){c.path=null;return{thr:0,steer:0}}tx=P.x;ty=P.y;const dd=Math.hypot(tx-c.x,ty-c.y);if(dd<40+Math.abs(c.v)*.12)c.pi++;if(dd>450)c.lost=1;
  let chase=null;
  if(c.role==='chase'){const pr=(t===p&&BW.grace<=0)?p:c.prey;if(pr&&!pr.wreck&&!pr.air&&w.cars.includes(pr)||pr===p)chase=pr;else if(c.prey&&(c.prey.wreck||!w.cars.includes(c.prey))){c.role='free';c.prey=null}}
  let aimx=tx,aimy=ty,gap=1e9;
  if(chase){gap=Math.hypot(chase.x-c.x,chase.y-c.y);
    if(gap<520&&botLOS(c,chase)){const side=(c.id||c.tT>.85)?1:-1,off=gap<160?38*side:0,ux=Math.cos(chase.a),uy=Math.sin(chase.a);aimx=chase.x+(chase.vx||0)*.25-uy*off;aimy=chase.y+(chase.vy||0)*.25+ux*off}
    // rubber band: catch up when far, match speed when close (side by side for shooting)
    if(gap>220)want=c.st.max*1.08;else if(gap<130)want=Math.min(want,Math.max(60,(chase.v||0)*.95))}
  const diff=wrapA(Math.atan2(aimy-c.y,aimx-c.x)-c.a);let steer=clamp(diff*2.6,-1,1);
  want*=1-.3*clamp(Math.abs(diff)/1.1,0,1);const ca=Math.cos(c.a),sa=Math.sin(c.a);let brake=0;
  for(const o of w.cars){if(o===c||o.wreck||o.air)continue;const rx=o.x-c.x,ry=o.y-c.y,f=rx*ca+ry*sa;if(f<0||f>120+Math.abs(c.v)*.6)continue;const lat=-rx*sa+ry*ca,half=(o.Wd||22)*.5+(c.Wd||22)*.5+14;if(Math.abs(lat)<half){
      steer=clamp(steer-(lat>=0?1:-1)*(.9-.5*f/(120+Math.abs(c.v)*.6)),-1,1);   // swerve around it
      if(o!==chase||gap<110)want=Math.min(want,Math.max(c.st.max*.55,(o.v||0)+25));
      if(f<26+Math.abs(c.v)*.07&&Math.abs(lat)<half*.7){brake=1}}}
  let thr=brake?-.7:(c.v<want?1:(c.v>want+30?-.5:0));if(Math.abs(diff)>1.3&&c.v>150)thr=Math.min(thr,-.2);
  if(thr>0&&Math.abs(c.v)<14){c.stuck+=dt;if(c.stuck>1.1){c.rev=.8;c.revSteer=steer>=0?1:-1;c.stuck=0}}else c.stuck=Math.max(0,c.stuck-dt);
  return{thr,steer}}
function botFeed(t){BW.feed.unshift({t,l:4.5});BW.feed.length=Math.min(BW.feed.length,3)}
function botDead(w,c){const p=w.player,k=c.lastBy;
  if(k==='P'||(!k&&p&&p.air&&Math.hypot(c.x-p.x,c.y-p.y)<1600)){BW.kills++;BW.streak=w.t-BW.lastK<10?BW.streak+1:1;BW.lastK=w.t;const m=Math.round((600+400*(c.lvl||1))*Math.min(BW.streak,4));SAVE.cash+=m;window.SK&&SK.add(20+5*(c.lvl||1));save();
    floatMsg(`💀 ${c.name.toUpperCase()} ZNIČEN! +${m} Kč`+(BW.streak>1?` • SÉRIE ×${Math.min(BW.streak,4)}`:''),1.6);botFeed('TY ✖ '+c.name)}
  else if(k&&k.bot){k.kills++;botFeed(k.name+' ✖ '+c.name)}}
function botClear(w){for(let i=w.cars.length-1;i>=0;i--)if(w.cars[i].bot&&!w.cars[i].airM)w.cars.splice(i,1);const h=document.getElementById('botHud');if(h)h.style.display='none'}
function botTick(w,p,dt){
  if(!botOn()){if(BW.had){BW.had=0;botClear(w)}return}BW.had=1;
  let n=0;for(let i=w.cars.length-1;i>=0;i--){const c=w.cars[i];if(!c.bot||c.airM)continue;const d=Math.hypot(c.x-p.x,c.y-p.y);if(d>2300||(c.wreck&&(c.wreck>9||(c.wreck>4&&d>450)))){w.cars.splice(i,1);continue}if(!c.wreck)n++}
  BW.spawnT-=dt;if(n<botMax()&&BW.spawnT<=0){BW.spawnT=n<2?1.5:5;botSpawnGroup(w,Math.min(botMax()-n,Math.random()<.5?2:3))}
  if(BW.grace>0)BW.grace-=dt;
  // player wrecked by bots: boom, free repair, 4 s of peace
  if(!p.air&&p.hp<=0){const k=p.lastBy;p.lastBy=null;explode(w,p.x,p.y);p.hp=p.maxhp;BW.deaths++;BW.streak=0;BW.grace=4;if(k&&k.bot){k.kills++;botFeed(k.name+' ✖ TY')}floatMsg('💥 ZNIČILI TĚ'+(k&&k.name?' – '+k.name.toUpperCase():'')+' • oprava zdarma',2)}
  for(const f of BW.feed)f.l-=dt;BW.feed=BW.feed.filter(f=>f.l>0);
  BW.hudT-=dt;if(BW.hudT<=0){BW.hudT=.25;let h=document.getElementById('botHud');if(!h){h=document.createElement('div');h.id='botHud';document.body.appendChild(h)}
    h.style.display=(BW.kills||BW.deaths||BW.feed.length)?'block':'none';h.innerHTML=`<b>⚔ BOTI</b> • zničeno <b>${BW.kills}</b>`+(BW.deaths?` • tvoje ztráty ${BW.deaths}`:'')+BW.feed.map(f=>`<div style="opacity:${Math.min(1,f.l)}">${f.t}</div>`).join('')}}
{const st=document.createElement('style');st.textContent=`#botHud{position:fixed;left:50%;transform:translateX(-50%);top:calc(max(8px,env(safe-area-inset-top)) + 66px);z-index:20;pointer-events:none;text-align:center;font:600 13px Oswald,sans-serif;color:#fff;text-shadow:0 1px 3px #000,0 0 6px #000;letter-spacing:.3px;display:none}
@media (orientation:portrait){#botHud{left:12px;transform:none;text-align:left;top:calc(max(8px,env(safe-area-inset-top)) + 152px)}}
body.flying #botHud{display:none!important}
#botHud b{color:#ffcc1a}#botHud div{font-size:12px;color:#ffd6de}body:not(.gun) #botHud{display:none!important}`;document.head.appendChild(st)}
