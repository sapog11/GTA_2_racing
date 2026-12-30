/* STROM VYLEPŠENÍ: zkušenosti (XP), úroveň hráče, body a větve. Uzel jde vzít za body, nebo za koruny.
   Zbraně se ukládají do SAVE.wup (jako dřív), auto do SAVE.sk. Karty bossů jsou dole (BC). */
const SK={
 K3:[10000,30000,70000],
 /* větev: id, ikona, název, barva, stopy [druh, klíč, popis, texty úrovní, ceny v Kč] */
 B:[
  {id:'motor',ic:'🔥',n:'MOTOR',c:'#ff7a1a',t:'Rychlost a stabilita všech aut',r:[
   ['c','eng','Motor',['+8 % rychlost','+15 % rychlost','+24 % rychlost'],[15000,40000,90000]],
   ['c','turbo','Turbo',['+10 % rychlost','+18 % rychlost'],[20000,55000]],
   ['c','aero','Aerodynamika',['+12 % ovládání','+22 % ovládání'],[9000,28000]]]},
  {id:'nitro',ic:'⚡',n:'ZRYCHLENÍ',c:'#2ec8ff',t:'Převodovka a nitro',r:[
   ['c','gbx','Převodovka',['+12 % zrychlení','+22 % zrychlení'],[12000,35000]],
   ['c','nos','Síla nitra',['Silnější tah','+ vyšší rychlost','Raketa'],[12000,35000,80000]],
   ['c','nost','Zásoba nitra',['~4,5 sekundy','~6 sekund','~8 sekund'],[10000,30000,70000]]]},
  {id:'pancir',ic:'🛡',n:'PANCÍŘ',c:'#5b8cff',t:'Vydrž víc a rozraž všechno',r:[
   ['c','hp','Výztuhy',['+15 % zdraví','+30 % zdraví','+50 % zdraví'],[15000,45000,90000]],
   ['c','shd','Štít',['Štít 15 %','Štít 30 %','Štít 50 %'],[15000,45000,90000]],
   ['c','ram','Beranidlo',['Náraz ×1,25','Náraz ×1,5','Náraz ×1,8'],[12000,35000,80000]]]},
  {id:'mg',ic:'🔫',n:'KULOMET',c:'#ffcc1a',t:'Nekonečná munice, víc hlavní',w:'mg',r:[
   ['w','dmg','Poškození',['×1,3','×1,6','×2']],
   ['w','cnt','Hlavně',['2 kulky','3 kulky','4 kulky'],[20000,50000,110000]],
   ['w','spd','Rychlost kulek',['+21 %','+42 %','+68 %']],
   ['w','back','Zadní kulomet',['1 hlaveň','2 hlavně','3 hlavně'],[20000,50000,110000]]]},
  {id:'gren',ic:'💣',n:'GRANÁTY',c:'#7bd34a',t:'Vyčisti si kolem auta',w:'gren',own:[2,30000],r:[
   ['w','rad','Dosah výbuchu',['+25 %','+54 %','+92 %']],
   ['w','cnt','Granátů najednou',['2 granáty','3 granáty','4 granáty'],[20000,50000,110000]],
   ['w','spd','Rychlost hodu',['+21 %','+42 %','+64 %']]]},
  {id:'rpg',ic:'🚀',n:'RAKETOMET',c:'#ff2e63',t:'Na bosse a na auta',w:'rpg',own:[3,60000],r:[
   ['w','rad','Dosah výbuchu',['+37 %','+79 %','+132 %']],
   ['w','dmg','Síla výbuchu',['+17 %','+33 %','+122 %'],[20000,50000,110000]],
   ['w','spd','Rychlost rakety',['+16 %','+34 %','+52 %']]]},
  {id:'tesla',ic:'🌩',n:'BLESK',c:'#39a8ff',t:'Řetězový blesk skáče z jednoho na druhého',w:'tesla',own:[3,60000],r:[
   ['w','cnt','Skoky',['6 cílů','8 cílů','11 cílů'],[20000,50000,110000]],
   ['w','dmg','Síla',['+42 %','+100 %','+175 %']],
   ['w','rad','Dosah',['+20 %','+43 %','+73 %']]]},
  {id:'flame',ic:'🔥',n:'OHEŇ',c:'#ff5a1a',t:'Plameny zpod auta a hořící stopa',w:'flame',own:[3,50000],r:[
   ['w','dmg','Žár',['+40 %','+90 %','+160 %'],[20000,50000,110000]],
   ['w','rad','Dosah',['+22 %','+47 %','+75 %']],
   ['w','len','Hořící stopa',['2,5 s','4 s','6 s']]]},
  {id:'trik',ic:'🧨',n:'TRIKY',c:'#2fe0c8',t:'Fungují samy, k jakékoli zbrani',r:[
   ['c','mine','Miny za autem',['Každých 5 s','Každé 3,6 s','Každé 2,4 s'],[25000,60000,120000]],
   ['c','nfi','Ohnivé nitro',['Stopa hoří 2 s','Stopa 3,5 s','Stopa 5 s'],[20000,50000,100000]],
   ['c','vln','Zvuková vlna',['Nabití 5,8 s','4,8 s + dosah','3,8 s + omráčení'],[20000,50000,100000]]]},
  {id:'air',ic:'✈',n:'LETADLA',c:'#b25cff',t:'Zbraně všech letadel',r:[
   ['w','rate','Kadence kanónu',['×1,3','×1,6','×2'],0,'fgun'],
   ['w','dmg','Síla kanónu',['×1,4','×1,8','×2,4'],0,'fgun'],
   ['w','cnt','Rakety',['2 najednou','3 najednou','4 najednou'],[20000,50000,110000],'frk'],
   ['w','rad','Dosah raket',['+25 %','+54 %','+92 %'],0,'frk'],
   ['w','cnt','Koberec bomb',['9 bomb','12 bomb','16 bomb'],0,'fbomb'],
   ['w','rad','Dosah bomb',['+23 %','+46 %','+77 %'],0,'fbomb']]}],
 /* obrázky větví v art/skill/<id>.webp; dokud nejsou, kreslí se ikona */
 IMG:{motor:1,nitro:1,pancir:1,mg:1,gren:1,rpg:1,air:1,tesla:1,flame:1,trik:1},
 cur:'motor',
 need(l){return 80+40*(l-1)},
 /* jednorázově: staré zakoupené díly platí nově pro všechna auta, XP za hotové mise */
 init(){if(SAVE.sk){/* pily na kolech už ve hře nejsou: body zpátky */const l=SAVE.sk.saw|0;if('saw'in SAVE.sk){delete SAVE.sk.saw;SAVE.pts=(SAVE.pts|0)+l*(l+1)/2;save()}return}const s=SAVE.sk={};for(const id in SAVE.tune||{}){const t=SAVE.tune[id]||{};for(const k of['eng','gbx','turbo','aero','nos','nost'])if(+t[k]>(s[k]||0))s[k]=+t[k]}
  for(const id in SAVE.unl||{})for(const q of SAVE.unl[id]||[]){const m=/^(eng|gbx|turbo|aero|nos|nost):(\d)$/.exec(q);if(m&&+m[2]>(s[m[1]]||0))s[m[1]]=+m[2]}
  SAVE.lvl=1;SAVE.xp=0;SAVE.pts=0;let x=0;for(const L of LEVELS)if((SAVE.done||{})[L.id])x+=L.reward?L.reward.resp:0;if(x)this.add(x,1);save()},
 lv(k){return(SAVE.sk&&SAVE.sk[k])|0},
 hpM(){return[1,1.15,1.3,1.5][this.lv('hp')]},shM(){return[0,.15,.3,.5][this.lv('shd')]},ramM(){return[1,1.25,1.5,1.8][this.lv('ram')]},
 add(n,q){if(!SAVE.sk)return;SAVE.xp=(SAVE.xp||0)+Math.round(n);let up=0;while(SAVE.xp>=this.need(SAVE.lvl)){SAVE.xp-=this.need(SAVE.lvl);SAVE.lvl++;SAVE.pts+=SAVE.lvl%5?1:2;up=1}if(up){save();if(!q)this.lvlUp()}this.hud()},
 lvlUp(){let e=$('skUp');if(!e){e=document.createElement('div');e.id='skUp';for(const v of['pointerdown','touchstart'])e.addEventListener(v,q=>q.stopPropagation());e.onclick=q=>{q.stopPropagation();e.classList.remove('on');SK.open()};document.body.appendChild(e)}e.innerHTML=`<i>NOVÁ ÚROVEŇ</i><b>${SAVE.lvl}</b><span>⭐ Máš ${this.pn(SAVE.pts)}</span><u>VYLEPŠIT ▸</u>`;this.fly(e);Snd.pb&&Snd.pb('cash',.6);if(Snd.tone){Snd.tone(420,840,.25,'triangle',.18);setTimeout(()=>Snd.tone(630,1260,.35,'triangle',.16),140)}},
 /* karta nové úrovně: krátce se ukáže a odletí do tlačítka LV vlevo nahoře, ať je jasné, kam ťuknout */
 fly(e){if(this.fa)this.fa.cancel();e.classList.add('on');const B='translateX(-50%) ',done=()=>{e.classList.remove('on');const b=$('skB');if(b&&b.animate)b.animate([{transform:'scale(1)'},{transform:'scale(1.55)',boxShadow:'0 0 26px 8px #ffcc1a',offset:.3},{transform:'scale(.94)',offset:.6},{transform:'scale(1)'}],{duration:620,easing:'ease-out'})};
  if(!e.animate){setTimeout(()=>e.classList.remove('on'),2200);return}
  const a=this.fa=e.animate([{opacity:0,transform:B+'scale(.4)'},{opacity:1,transform:B+'scale(1.12)',offset:.12},{opacity:1,transform:B+'scale(1)',offset:.2},{opacity:1,transform:B+'scale(1)'}],{duration:1700,easing:'ease-out',fill:'forwards'});
  a.onfinish=()=>{const b=$('skB'),q=b&&b.getBoundingClientRect(),c=e.getBoundingClientRect();if(!q||!q.width){e.classList.remove('on');a.cancel();return}const dx=q.left+q.width/2-c.left-c.width/2,dy=q.top+q.height/2-c.top-c.height/2,t=k=>`translate(calc(-50% + ${dx*k}px),${dy*k}px) `;
   const f=this.fa=e.animate([{opacity:1,transform:t(0)+'scale(1)'},{opacity:1,transform:t(-.06)+'scale(1.06)',offset:.2},{opacity:.95,transform:t(1)+`scale(${(q.width/c.width).toFixed(2)})`}],{duration:560,easing:'ease-in',fill:'forwards'});a.cancel();f.onfinish=()=>{f.cancel();this.fa=null;done()}}},
 pn(n){return n+(n===1?' bod':n>1&&n<5?' body':' bodů')},
 hud(){const b=$('skB');if(!b||!SAVE.sk)return;const k=SAVE.lvl+'|'+SAVE.pts+'|'+Math.round(SAVE.xp/this.need(SAVE.lvl)*40);if(k===this.hk)return;this.hk=k;b.innerHTML=`<b>LV ${SAVE.lvl}</b><i><u style="width:${Math.min(100,SAVE.xp/this.need(SAVE.lvl)*100)}%"></u></i>${SAVE.pts?`<em>⭐ ${SAVE.pts}</em>`:''}`;b.classList.toggle('hot',SAVE.pts>0);this.fit()},
 /* řádek úkolu vždy až pod rámečkem AUTO, ať se nepřekrývají */
 fit(){const b=$('skB'),o=$('obj'),x=b&&b.closest('.hbox');if(!x||!o)return;const r=x.getBoundingClientRect();if(r.height)o.style.setProperty('top',Math.round(r.bottom+4)+'px','important')},
 /* úroveň, další cena */
 get(B,r){return r[0]==='c'?this.lv(r[1]):(((SAVE.wup||{})[r[5]||B.w]||{})[r[1]]|0)},
 price(r,i){return(r[4]||this.K3)[i]},
 owned(B){return!B.own||(SAVE.wpns||[]).includes(B.w)},
 cnt(B){let a=0,m=0;for(const r of B.r){a+=this.get(B,r);m+=r[3].length}if(B.own){m++;if(this.owned(B))a++}return[a,m]},
 /* hráč může vylepšovat i za jízdy: přepočítat zdraví a štít hned */
 live(){const p=G.world&&G.world.player;if(!p||p.skH===undefined)return;const f=this.hpM()/p.skH;p.skH=this.hpM();p.maxhp=Math.round(p.maxhp*f);p.hp*=f;const a=Math.round(p.arm0+p.armB*this.shM()),d=a-(p.maxArm||0);p.maxArm=a;p.arm=Math.max(0,(p.arm||0)+Math.max(0,d));p.ramMul=(p.ram0||1)*this.ramM()},
 open(id){if(this.on)return;this.init();wpnInit();this.on=1;this.was=null;if(G.mode==='roam'||G.mode==='race'){if(RS&&RS.end){this.on=0;return}this.was=G.mode;G.prevMode=G.mode;G.mode='paused';DJ.stop();Snd.engine(0,false);Snd.siren(0,0);ZG.mfire=false}
  if(id)this.cur=id;let e=$('skT');if(!e){e=document.createElement('div');e.id='skT';document.body.appendChild(e);e.addEventListener('click',ev=>this.click(ev))}e.classList.add('on');this.draw(1);AN.ev('skill_open')},
 close(){if(!this.on)return;this.on=0;$('skT').classList.remove('on');if(this.was){G.mode=this.was;G.keys={}}else if($('scr-garage').classList.contains('on'))renderGarage();else if(this.back){const f=this.back;f()}this.back=null;this.hk='';this.hud();{const m=$('menuMoney');if(m)m.innerHTML=moneyHTML()}},
 click(ev){const t=ev.target.closest('[data-sb],[data-sn],[data-sp],[data-sk],[data-sx]');if(!t)return;const d=t.dataset;if(d.sx!==undefined){Snd.click();this.close();return}
  if(d.sb){Snd.click();this.cur=d.sb;this.sel=null;this.draw(1);return}
  if(d.sn){Snd.click();this.sel=d.sn;this.draw();return}
  if(d.sp!==undefined)this.buy('p');else if(d.sk!==undefined)this.buy('k')},
 /* vybraný uzel: 'own' nebo 'stopa:úroveň' */
 info(){const B=this.B.find(b=>b.id===this.cur);let s=this.sel;if(!s){if(!this.owned(B))s='own';else{let b=0,m=99;B.r.forEach((r,i)=>{const L=this.get(B,r);if(L<r[3].length&&L<m){m=L;b=i}});s=b+':'+Math.min(this.get(B,B.r[b]),B.r[b][3].length-1)}this.sel=s}
  if(s==='own')return{B,s,n:'Odemknout: '+B.n.toLowerCase(),d:B.t,p:B.own[0],k:B.own[1],has:this.owned(B),ok:true};
  const[i,l]=s.split(':').map(Number),r=B.r[i],L=this.get(B,r);return{B,s,r,i,l,n:r[2]+' '+['I','II','III'][l],d:r[3][l],p:l+1,k:this.price(r,l),has:L>l,ok:L===l&&this.owned(B),why:!this.owned(B)?'Nejdřív odemkni zbraň':'Nejdřív vezmi předchozí stupeň'}},
 buy(how){const I=this.info(),B=I.B;if(I.has||!I.ok)return;if(how==='p'){if(SAVE.pts<I.p)return;SAVE.pts-=I.p}else{if(SAVE.cash<I.k)return;SAVE.cash-=I.k}
  const first=this.cnt(B)[0]===0;if(I.s==='own'){SAVE.wpns.push(B.w);SAVE.wpn=B.w}else if(I.r[0]==='c')SAVE.sk[I.r[1]]=I.l+1;else{const w=I.r[5]||B.w;SAVE.wup=SAVE.wup||{};(SAVE.wup[w]=SAVE.wup[w]||{})[I.r[1]]=I.l+1}
  save();wpnUI();this.live();AN.ev('skill_buy',{item:B.id+':'+I.s,how});
  if(I.s!=='own'&&I.l+1<I.r[3].length)this.sel=I.i+':'+(I.l+1);else this.sel=null;this.draw();this.fx(I,first||I.s==='own')},
 pic(B){return this.IMG[B.id]?`<img src="art/skill/${B.id}.webp?v=2" alt="">`:`<span>${B.ic}</span>`},
 draw(anim){const B=this.B.find(b=>b.id===this.cur),I=this.info(),f=n=>n.toLocaleString('cs-CZ'),own=this.owned(B),L=SAVE.lvl;
  const cols=B.r.map((r,i)=>{const v=this.get(B,r);return`<div class="sc"><h5>${r[2]}</h5>${r[3].map((t,l)=>{const st=v>l?'on':v===l&&own?'av':'lk';return`<s class="${v>l?'on':''}"></s><button class="sn ${st}${I.s===i+':'+l?' sel':''}" data-sn="${i}:${l}"><b>${v>l?'✔':st==='lk'?'🔒':['I','II','III'][l]}</b></button><small>${t}</small>`}).join('')}</div>`}).join('');
  const sx=$('skT').querySelector('.sbs'),keep=sx?sx.scrollLeft:0;
  $('skT').innerHTML=`<div class="stop"><div class="slv"><b>${L}</b><div><small>ÚROVEŇ</small><i><u style="width:${SAVE.xp/this.need(L)*100}%"></u></i><small>${f(SAVE.xp)} / ${f(this.need(L))} XP</small></div></div><div class="spt"><b class="${SAVE.pts?'h':''}">${this.pn(SAVE.pts)}</b><small>${f(SAVE.cash)} Kč</small></div><button class="sx" data-sx aria-label="Zavřít">✕</button></div>
  <div class="sbs">${this.B.map(b=>{const[a,m]=this.cnt(b);return`<button data-sb="${b.id}" class="${b===B?'on':''}" style="--c:${b.c}"><i>${b.ic}</i><b>${b.n}</b><small>${a}/${m}</small></button>`}).join('')}</div>
  <div class="str${anim?' in':''}" style="--c:${B.c}"><div class="srt ${own?'on':''}${I.s==='own'?' sel':''}" ${B.own?'data-sn="own"':''}>${this.pic(B)}<em>${own?B.n:'🔒 '+B.n}</em></div><div class="scs n${B.r.length}">${cols}</div></div>
  <div class="sif" style="--c:${B.c}"><div><b>${I.n}</b><span>${I.d}</span></div>${I.has?'<p>✔ Máš</p>':!I.ok?`<p>🔒 ${I.why}</p>`:`<div class="sby"><button data-sp ${SAVE.pts<I.p?'disabled':''}>⭐ ${this.pn(I.p)}</button><button data-sk ${SAVE.cash<I.k?'disabled':''}>${f(I.k)} Kč</button></div>`}</div>`;
  const s2=$('skT').querySelector('.sbs');s2.scrollLeft=keep;if(anim){const o=s2.querySelector('.on');if(o)s2.scrollLeft=o.offsetLeft-s2.clientWidth/2+o.offsetWidth/2}},
 /* záblesk na uzlu + karta; při otevření větve větší */
 fx(I,big){const T=$('skT'),B=I.B,el=I.s==='own'?T.querySelector('.srt'):T.querySelector(`[data-sn="${I.s}"]`);if(el){el.classList.add('pop');const pr=el.previousElementSibling;if(pr&&pr.tagName==='S')pr.classList.add('fill');const r=el.getBoundingClientRect(),q=document.createElement('div');q.className='sfx';q.style.cssText=`left:${r.left+r.width/2}px;top:${r.top+r.height/2}px;--c:${B.c}`;let h='<i></i><i></i>';for(let k=0;k<14;k++){const a=k/14*6.283,d=50+Math.random()*60;h+=`<u style="--x:${(Math.cos(a)*d).toFixed(0)}px;--y:${(Math.sin(a)*d).toFixed(0)}px"></u>`}q.innerHTML=h;T.appendChild(q);setTimeout(()=>q.remove(),1000)}
  const c=document.createElement('div');c.className='scd'+(big?' big':'');c.style.setProperty('--c',B.c);c.innerHTML=`<div>${this.pic(B)}<small>${big?'VĚTEV OTEVŘENA':'VYLEPŠENO'}</small><b>${big?B.n:I.n}</b><p>${I.d}</p></div>`;T.appendChild(c);c.onclick=()=>c.remove();setTimeout(()=>c.remove(),big?2100:1300);
  try{navigator.vibrate&&navigator.vibrate(big?[30,40,60]:25)}catch(e){}if(Snd.tone){Snd.tone(300,900,.22,'triangle',.18);setTimeout(()=>Snd.tone(big?500:700,big?1500:1050,.3,'triangle',.15),110)}Snd.pb&&Snd.pb('cash',.35)}
};
/* KARTY BOSSŮ: obrázek před bojem a po výhře. Hra na chvíli stojí, ťuknutí = pokračovat. Ve hře ve více lidech se neukazují. */
const BC={
 /* hotové obrázky v art/boss/: z0…z8 = bossové úrovní, king = král, boss/fat/fast = pěší bossové ve městě; klíč+'w' = poražený. Příběh má obrázek před bojem v art/m_*.jpg */
 IMG:Object.fromEntries('z0 z1 z2 z3 z4 z5 z6 z7 z8 king boss fat fast'.split(' ').flatMap(k=>[[k,1],[k+'w',1]]).concat('dluh boletice zezice podmokly labsky sky dr1 dr2 dr4 dr5'.split(' ').map(k=>[k+'w',1]))),
 /* odměna za zombie bosse: od 30 000 Kč, s každou úrovní víc; král mrtvých od 100 000 Kč */
 pay(king){const l=G.zombie&&G.zombie.lv||0,o=G.zombie&&G.zombie.lap||0;const u=Math.max(0,(SAVE.lvl||1)-3)*1000;return king?100000+l*10000+o*100000+u*3:30000+l*5000+o*50000+u},
 kc(n){return n.toLocaleString('cs-CZ')+' Kč'},
 gain(n,xp,win){return(win?'+':'Odměna ')+this.kc(n)+'  •  +'+xp+' XP'},
 src(id,w,base){return this.IMG[id+(w?'w':'')]?`art/boss/${id}${w?'w':''}.webp?v=1`:this.IMG[id]?`art/boss/${id}.webp?v=1`:base},
 pre(id,base){for(const w of[0,1]){const i=new Image();i.src=this.src(id,w,base)}},
 show(o){if(G.coop||G.vs||this.on||SK.on||!(G.mode==='roam'||G.mode==='race'))return false;const own=this.IMG[o.id+(o.win?'w':'')];this.on=1;this.m=G.mode;G.prevMode=G.mode;G.mode='paused';Snd.engine(0,false);ZG.mfire=false;let e=$('bcard');if(!e){e=document.createElement('div');e.id='bcard';document.body.appendChild(e);e.addEventListener('click',e=>{if(performance.now()-this.t0>450)this.hide(e.target&&e.target.dataset.skip)})}
  e.className='on'+(o.win?' win':'')+(o.win&&!own?' gr':'');e.innerHTML=`<img src="${this.src(o.id,o.win,o.base)}" alt=""><div class="bt"><small>${o.win?'BOSS PORAŽEN':o.sub||'BOSS'}</small><b>${o.n}</b>${o.gain?`<p>${o.gain}</p>`:''}<button>${o.win?'POKRAČOVAT':'DO BOJE!'}</button>${o.tg?'<button data-skip="1" class="sk2">PROJET DÁL</button>':''}</div>${o.win&&!own?'<i class="stm">PORAŽEN</i>':''}<s></s>`;
  this.t0=performance.now();clearTimeout(this.to);this.to=setTimeout(()=>this.hide(),o.win?4500:o.tg?9000:3500);if(o.tg)ZB.set(o.tg);if(Snd.tone){if(o.win)Snd.tone(330,660,.5,'triangle',.18);else Snd.tone(75,38,1.2,'sawtooth',.3)}return true},
 hide(skip){if(!this.on)return;if(skip)ZB.set(null);this.on=0;clearTimeout(this.to);$('bcard').className='';if(G.mode==='paused'&&this.m){G.mode=this.m;G.keys={}}this.m=null},
 zid(){return'z'+G.zombie.lv%ZX.N.length},
 /* pěší boss ve městě: karta, když se k němu poprvé přiblížíš */
 foot(z,win){const w=G.world,o={id:z.zk||'boss',n:z.name.replace('💀 ',''),win,gain:this.gain(this.pay(),300,win),base:'art/zl_boss.webp',sub:'BOSS VE MĚSTĚ'};if(!win){o.tg=z;this.pre(o.id,o.base);return this.show(o)}setTimeout(()=>{if(G.world===w&&G.zombie)this.show(o)},1300)},
 z(n,win){if(!G.zombie)return;const w=G.world,o={id:this.zid(),n,win,gain:this.gain(this.pay(),300,win),base:'art/zl_boss.webp',sub:'BOSS ÚROVNĚ'};if(!win){o.tg=G.zombie.bf&&G.zombie.bf.c;this.pre(o.id,o.base);this.show(o);return}setTimeout(()=>{if(G.world===w&&G.zombie)this.show(o)},1300)},
 king(win){const w=G.world,o={id:'king',n:'Král mrtvých',win,gain:this.gain(this.pay(1),1000,win),base:'art/zl_boss.webp',sub:'HLAVNÍ BOSS'};setTimeout(()=>{if(G.world===w&&G.zombie){if(!win)o.tg=w.peds.find(q=>q.king&&!q.dead);this.show(o)}},win?1300:300)},
 /* příběh: karta, když se boss poprvé objeví poblízku */
 story(w){const L=RS.L;if(!L||!L.boss||RS.bi||RS.end)return;const p=w.player,c=w.cars.find(c=>c.boss&&!c.wreck);if(c&&Math.hypot(c.x-p.x,c.y-p.y)<750){RS.bi=1;this.pre(L.id,'art/m_'+L.id+'.jpg');this.show({id:L.id,n:L.boss,gain:this.gain(L.reward.cash,L.reward.resp,0),base:'art/m_'+L.id+'.jpg',sub:L.name})}},
 res(L){if(!L||!L.boss||!RS.win)return'';const own=this.IMG[L.id+'w'];return`<div class="bres${own?'':' gr'}"><img src="${this.src(L.id,1,'art/m_'+L.id+'.jpg')}" alt=""><i class="stm">${L.bossEsc?'UTEKL!':'PORAŽEN'}</i></div>`}
};
window.SK=SK;window.BC=BC;
{const s=document.createElement('style');s.textContent=`
#skB{position:relative;pointer-events:auto;margin:-5px 0 -6px auto;padding:2px 7px 5px;border:1px solid rgba(255,255,255,.28);border-radius:6px;background:rgba(8,9,16,.6);color:#fff;font:700 12px/1.25 Oswald,sans-serif;letter-spacing:.5px;white-space:nowrap;cursor:pointer}#skB::after{content:'';position:absolute;inset:-12px -10px -12px -12px}
#skB i{position:absolute;left:4px;right:4px;bottom:2px;height:2px;border-radius:2px;background:#33384a;overflow:hidden}#skB u{display:block;height:100%;background:#7bd34a}#skB em{font-style:normal;background:#ffcc1a;color:#111;border-radius:4px;padding:0 4px;margin-left:4px}
#skB.hot{border:2px solid #111;background:#ffcc1a;color:#111;font-size:14px;padding:3px 8px 6px}#skB.hot em{background:#111;color:#ffcc1a}#skB.hot i{background:#8a6a00}#skB.hot u{background:#111}#skB.hot{animation:skp 1.6s ease-in-out infinite}@keyframes skp{50%{box-shadow:0 0 12px rgba(255,204,26,.75)}}
#skUp{position:fixed;left:50%;top:calc(max(10px,env(safe-area-inset-top)) + 178px);z-index:60;display:none;grid-template-columns:auto auto;column-gap:14px;align-items:center;transform:translateX(-50%);padding:10px 16px;border:3px solid #ffcc1a;border-radius:14px;background:rgba(12,13,24,.94);box-shadow:0 0 0 3px #000,0 0 34px rgba(255,204,26,.65);color:#fff;font:700 15px/1.15 Oswald,sans-serif;white-space:nowrap;cursor:pointer;pointer-events:auto;touch-action:manipulation}
#skUp i{font-style:normal;color:#ffe27a;letter-spacing:1px}#skUp b{grid-column:1;grid-row:1/4;order:-1;font:400 60px/1 Bangers,Impact,sans-serif;color:#ffcc1a;text-shadow:3px 3px 0 #000}#skUp i,#skUp span,#skUp u{grid-column:2}#skUp u{text-decoration:none;margin-top:5px;padding:5px 12px;border-radius:8px;background:#ffcc1a;color:#111;text-align:center;font-size:16px}
#skUp.on{display:grid}@media(max-height:520px){#skUp{top:64px}}
#skT{position:fixed;inset:0;z-index:220;display:none;flex-direction:column;background:radial-gradient(120% 80% at 50% 0,#1b2033,#07080c 70%);color:#f3efe6;font-family:Oswald,sans-serif;padding:max(10px,env(safe-area-inset-top)) max(10px,env(safe-area-inset-right)) max(10px,env(safe-area-inset-bottom)) max(10px,env(safe-area-inset-left));box-sizing:border-box;touch-action:manipulation;user-select:none;-webkit-user-select:none}#skT.on{display:flex}#skT button{font-family:inherit;color:inherit;cursor:pointer}
#skT .stop{display:flex;align-items:center;gap:12px;max-width:760px;width:100%;margin:0 auto}#skT .slv{display:flex;align-items:center;gap:9px;flex:1}#skT .slv>b{display:grid;place-items:center;width:46px;height:46px;border-radius:50%;border:3px solid #7bd34a;font:400 24px Bangers,sans-serif;color:#fff}#skT .slv small{display:block;font-size:11px;color:#9a9eb2;letter-spacing:1px}#skT .slv>div{flex:1;max-width:220px}#skT .slv i{display:block;height:7px;border-radius:4px;background:#2c3040;overflow:hidden;margin:2px 0}#skT .slv u{display:block;height:100%;background:#7bd34a}
#skT .spt{text-align:right}#skT .spt b{display:block;font:400 22px Bangers,sans-serif;letter-spacing:1px;color:#8b90a5}#skT .spt b.h{color:#ffcc1a}#skT .spt small{font-size:13px;color:#cfd3e2}#skT .sx{width:44px;height:44px;border-radius:10px;border:1px solid #3a4056;background:#161925;font-size:18px}
#skT .sbs{display:flex;gap:7px;overflow-x:auto;margin:10px auto 6px;max-width:100%;scrollbar-width:none;flex:none;position:relative}#skT .sbs::-webkit-scrollbar{display:none}#skT .sbs button{flex:none;min-width:74px;padding:6px 8px;border-radius:10px;border:2px solid #2c3040;background:#12141d;display:flex;flex-direction:column;align-items:center;line-height:1.2}#skT .sbs i{font:normal 21px sans-serif}#skT .sbs b{font-size:12px;letter-spacing:.5px}#skT .sbs small{font-size:11px;color:#9a9eb2}#skT .sbs .on{border-color:var(--c);background:#1d2130}
#skT .str{flex:1;min-height:0;overflow-y:auto;display:flex;flex-direction:column;align-items:center;width:100%;max-width:760px;margin:0 auto}#skT .str.in>*{animation:ski .3s ease-out}@keyframes ski{0%{opacity:0;transform:translateY(12px)}}
#skT .srt{margin:auto 0 0;padding-top:8px;text-align:center;flex:none}#skT .srt span,#skT .srt img{display:grid;place-items:center;width:78px;height:78px;margin:0 auto;border-radius:50%;border:3px solid #3a4056;background:#12141d;font-size:36px;object-fit:cover;filter:grayscale(1);box-sizing:border-box}#skT .srt.on span,#skT .srt.on img{border-color:var(--c);filter:none;box-shadow:0 0 22px -4px var(--c)}#skT .srt.sel span,#skT .srt.sel img{outline:3px solid #fff;outline-offset:3px}#skT .srt[data-sn]{cursor:pointer}#skT .srt em{display:block;font:400 21px Bangers,sans-serif;letter-spacing:2px;margin-top:5px}
#skT .scs{display:flex;justify-content:center;gap:4px;width:100%;margin:0 0 auto}#skT .sc{flex:1;max-width:150px;min-width:0;display:flex;flex-direction:column;align-items:center;text-align:center}#skT .sc h5{margin:6px 0 0;font-size:12.5px;font-weight:600;line-height:1.15;min-height:29px;display:flex;align-items:center;color:#d8dbe8}#skT .sc small{font-size:11.5px;color:#a9adc0;line-height:1.15;margin-top:4px;padding:0 2px}
#skT .sc s{width:4px;height:13px;border-radius:2px;background:#2c3040;margin:3px 0}#skT .sc s.on{background:var(--c)}#skT .sc s.fill{animation:skf .35s ease-out;transform-origin:top}@keyframes skf{0%{transform:scaleY(0)}}
#skT .sn{width:52px;height:52px;border-radius:14px;border:3px solid #2c3040;background:#12141d;transform:rotate(45deg) scale(.84);padding:0}#skT .sn b{display:block;transform:rotate(-45deg);font-size:17px}#skT .sn.lk{color:#6d7288}#skT .sn.av{border-color:var(--c);background:#1d2130}#skT .sn.on{background:var(--c);border-color:#fff3;color:#111}#skT .sn.sel{outline:3px solid #fff;outline-offset:2px}#skT .sn.pop,#skT .srt.pop{animation:skb .5s ease-out}@keyframes skb{35%{scale:1.4}}
@media (orientation:portrait){#skT .scs.n6{flex-wrap:wrap}#skT .scs.n6 .sc{flex:0 0 32%}}
@media (orientation:landscape) and (max-height:520px){#skT .sbs{margin:5px auto 2px}#skT .sbs button{flex-direction:row;gap:5px;min-width:0;padding:4px 8px;min-height:36px}#skT .sbs i{font-size:16px}#skT .slv>b{width:36px;height:36px;font-size:19px}#skT .sx{height:38px}#skT .str{flex-direction:row;align-items:flex-start;gap:14px}#skT .srt{margin:auto 0;position:sticky;top:0;width:110px}#skT .srt span,#skT .srt img{width:62px;height:62px;font-size:28px}#skT .srt em{font-size:17px}#skT .scs{flex-direction:column;margin:auto 0;gap:0}#skT .sc,#skT .scs.n6 .sc{flex:none;max-width:none;flex-direction:row;min-height:45px}#skT .sc h5{width:112px;min-height:0;margin:0;text-align:left}#skT .sc s{width:12px;height:4px;margin:0 4px}#skT .sn{width:38px;height:38px;border-radius:10px;border-width:2px;flex:none}#skT .sn b{font-size:14px}#skT .sc small{flex:1;margin:0 0 0 5px;text-align:left;font-size:12px}}
#skT .sif{flex:none;display:flex;align-items:center;justify-content:space-between;gap:10px;max-width:760px;width:100%;box-sizing:border-box;margin:8px auto 0;padding:10px 12px;border-radius:12px;background:#161925;border:1px solid var(--c);min-height:66px}#skT .sif b{display:block;font-size:17px}#skT .sif span,#skT .sif p{font-size:13.5px;color:#cfd3e2;margin:0}#skT .sby{display:flex;gap:7px;flex:none}#skT .sby button{min-height:46px;padding:0 12px;border-radius:10px;border:0;background:#ffcc1a;color:#111;font-weight:700;font-size:15px;white-space:nowrap}#skT .sby button+button{background:#7bd34a}#skT .sby button:disabled{background:#2c3040;color:#8b90a5;cursor:default}
.sfx{position:fixed;pointer-events:none;z-index:3}.sfx i{position:absolute;left:-40px;top:-40px;width:80px;height:80px;border-radius:50%;border:4px solid var(--c);box-sizing:border-box;animation:skr .7s ease-out both}.sfx i+i{animation-delay:.13s}@keyframes skr{0%{transform:scale(.3);opacity:1}100%{transform:scale(2.6);opacity:0}}.sfx u{position:absolute;width:7px;height:7px;margin:-3px;border-radius:50%;background:var(--c);animation:sks .75s ease-out both}@keyframes sks{0%{transform:none;opacity:1}100%{transform:translate(var(--x),var(--y)) scale(.2);opacity:0}}
.scd{position:absolute;inset:0;display:grid;place-items:center;z-index:4;pointer-events:none}.scd.big{pointer-events:auto;background:rgba(5,6,10,.72);animation:skc 2.1s both}.scd div{text-align:center;padding:16px 26px;border-radius:18px;background:#12141d;border:3px solid var(--c);box-shadow:0 0 50px -8px var(--c);animation:skd 1.3s both}.scd.big div{animation-duration:2.1s}.scd span{font-size:50px;line-height:1.2;display:block}.scd img{width:min(56vw,240px);aspect-ratio:1;object-fit:cover;border-radius:12px;display:block;margin:0 auto 8px}.scd.big span{font-size:84px}.scd small{color:var(--c);letter-spacing:3px;font-size:13px}.scd b{display:block;font:400 30px Bangers,sans-serif;letter-spacing:2px}.scd p{margin:2px 0 0;font-size:16px}@keyframes skc{0%,100%{background:rgba(5,6,10,0)}12%,85%{background:rgba(5,6,10,.72)}}@keyframes skd{0%{opacity:0;transform:scale(.4) rotateY(80deg)}18%{opacity:1;transform:scale(1.08)}28%,82%{opacity:1;transform:none}100%{opacity:0;transform:translateY(-30px)}}
#bcard{position:fixed;inset:0;z-index:210;display:none;background:#000;overflow:hidden;cursor:pointer}#bcard.on{display:block}#bcard>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;animation:bck 5s linear both}#bcard.gr>img{filter:grayscale(.85) brightness(.6)}@keyframes bck{0%{transform:scale(1.14)}100%{transform:none}}#bcard .bt{position:absolute;left:0;right:0;bottom:0;padding:70px 20px calc(26px + env(safe-area-inset-bottom));text-align:center;color:#fff;font-family:Oswald,sans-serif;background:linear-gradient(transparent,rgba(0,0,0,.88) 45%);animation:ski .4s ease-out}#bcard small{letter-spacing:4px;color:#ff5a3a;font-weight:700;font-size:14px}#bcard.win small{color:#7bd34a}#bcard b{display:block;font:400 clamp(32px,9vw,58px)/1.05 Bangers,Impact,sans-serif;letter-spacing:2px;text-shadow:3px 3px 0 #111}#bcard p{margin:6px 0 0;font-size:18px;color:#ffcc1a}#bcard button{margin-top:12px;min-height:46px;padding:0 26px;border:0;border-radius:10px;background:#ffcc1a;color:#111;font:400 22px Bangers,sans-serif;letter-spacing:1px}#bcard .sk2{margin-left:10px;background:#1d2130;color:#9dffb0;border:2px solid #5affa0}#bcard>s{position:absolute;left:0;bottom:0;height:4px;width:100%;background:#ffcc1a;transform-origin:left;animation:bcs 3.5s linear both}#bcard.win>s{animation-duration:4.5s}@keyframes bcs{100%{transform:scaleX(0)}}
.stm{position:absolute;left:50%;top:36%;transform:translate(-50%,-50%) rotate(-12deg);font:400 clamp(34px,11vw,76px) Bangers,Impact,sans-serif;letter-spacing:4px;color:#ff3b30;border:6px solid #ff3b30;border-radius:12px;padding:2px 20px;animation:bst .35s .25s cubic-bezier(.2,1.6,.4,1) both}@keyframes bst{0%{opacity:0;transform:translate(-50%,-50%) rotate(-12deg) scale(2.4)}}
.bres{position:relative;height:150px;overflow:hidden;border-radius:10px;margin-bottom:8px}.bres img{width:100%;height:100%;object-fit:cover}.bres.gr img{filter:grayscale(.85) brightness(.65)}.bres .stm{font-size:32px;border-width:4px;top:50%;white-space:nowrap}
@media (orientation:landscape) and (max-height:520px){#skT .sif{margin-top:4px;padding:5px 12px;min-height:50px}#skT .sby button{min-height:40px}}
@media (orientation:portrait) and (min-height:640px){#skT .srt img{width:124px;height:124px}}
@media (orientation:landscape){#bcard{background:#0b0c12}#bcard>img{width:56%}#bcard .bt{left:54%;top:0;padding:16px calc(18px + env(safe-area-inset-right)) 16px 26px;display:flex;flex-direction:column;align-items:center;justify-content:center;background:linear-gradient(90deg,transparent,#0b0c12 9%)}#bcard b{font-size:clamp(30px,5.2vw,64px)}#bcard .stm{left:28%;font-size:clamp(30px,6vw,64px)}}
@media (prefers-reduced-motion:reduce){#skT *,#bcard *,.scd div{animation-duration:.01s!important}.scd.big,.scd div{animation:none!important}}`;document.head.appendChild(s)}
SK.init();
addEventListener('DOMContentLoaded',()=>{const h=$('hResp');if(h){const b=document.createElement('button');b.id='skB';b.setAttribute('aria-label','Strom vylepšení');b.title='Vylepšení (K)';for(const v of['pointerdown','touchstart'])b.addEventListener(v,e=>e.stopPropagation());b.onclick=e=>{e.stopPropagation();SK.open()};const r=h.parentNode;r.style.cssText+=';display:flex;align-items:center;gap:4px;white-space:nowrap';r.append(b);SK.hud()}});
addEventListener('keydown',e=>{if(BC.on){if(/^(Enter|Space|Escape)$/.test(e.code)){e.preventDefault();e.stopImmediatePropagation();if(performance.now()-BC.t0>450)BC.hide()}return}if(SK.on){if(e.code==='Escape'||e.code==='KeyK')SK.close();e.stopImmediatePropagation();return}if(e.code==='KeyK'&&!/^(INPUT|TEXTAREA)$/.test(e.target.tagName||'')&&(G.mode==='roam'||G.mode==='race'))SK.open()},true);
