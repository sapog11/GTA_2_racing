/* Bannery režimů na hlavní obrazovce + vyskakovací okna s popisem (jedna URL) */
const MODES=[
 {id:'story',img:'art/keyart.jpg',t:'OTEVŘENÝ SVĚT',tag:'Hraj jak chceš',s:'Celé Ústí a Děčín otevřené: jezdi, lítej, mise najdeš po městě. Gangy, honičky, desítky misí.',
  d:['Hlavní kampaň hry. Jezdíš po Ústí nad Labem a Děčíně, plníš mise, honíš se s gangy a utíkáš policii.','Mise najdeš ve městě jako <b>žluté (hlavní)</b> a <b>modré (vedlejší)</b> kruhy. Najeď do kruhu a mise začne. Mapu misí otevřeš v pauze.'],
  k:['📱 Ťukni ▲ = auto jede samo, ▼ = stop, ◀ ▶ nebo prst = zatáčení','💻 Šipky / WASD, MEZERNÍK nitro, myš = střelba','🚋 Autopilot (T) tě doveze k cíli mise','🎥 Kamera (C): zvenku • z auta • shora'],go:'▶ HRÁT',run:()=>document.querySelector('#scr-menu [data-go="play"]').click()},
 {id:'rap',img:'art/rap.jpg',t:'DOKTOR RAP',tag:'Doplňková kampaň',s:'Šílený doktor, beaty a pět bláznivých misí.',
  d:['Samostatná kampaň s vlastním příběhem a komiksovými scénami. Doktor Rap má plán — a ty jsi jeho řidič.','Pět misí plných honiček, výbuchů a rapu. Postup se ukládá, kdykoliv můžeš pokračovat.'],
  k:['Ovládání stejné jako v příběhu','Každá mise má vlastní cíl a odměnu'],go:'▶ DOKTOR RAP',run:()=>$('mRap').click()},
 {id:'zombie',img:'art/zombie.jpg',t:'ZOMBIE APOKALYPSA',tag:'Minihra • přežití',s:'Noc, déšť a hordy zombíků. Jak dlouho vydržíš?',
  d:['Město přepadla zombie apokalypsa. Přejíždíš a střílíš hordy, sbíráš lékárničky a munici a hledáš bezpečné zóny.','Každá vlna je těžší, objeví se i obří <b>Tank</b>. Za combo zabití dostaneš víc bodů — překonej svůj rekord!'],
  k:['🔫 Kulomet, 🚀 granátomet, 💣 granáty — přepínáš ikonou zbraně (Q)','Najeď do zelené zóny pro doplnění zdraví','Auto má 3× víc zdraví'],go:'▶ HRÁT ZOMBIE',run:()=>{miniMenu();setTimeout(()=>{const b=$('mgZ');b&&b.click()},60)}},
 {id:'planes',img:'art/plane_koncept.jpg',t:'LETADLA',tag:'Nové!',s:'Stíhačka, dopravák, akrobat a tajný KONCEPT Z s laserem.',
  d:['Vzlétni nad Ústím! Čtyři letadla: <b>sportovní</b>, <b>dopravní</b>, <b>stíhačka</b> a <b>KONCEPT Z</b> s fialovým laserem. Všechna jsou odemčená a nezničitelná.','Kulomet, kanón, naváděné rakety, raketomet a granáty. <b>Autopilot AP</b> letadlo sám vyrovná, když pustíš ovládání.'],
  k:['📱 Joystick: prst nahoru = stoupáš, dolů = klesáš, do stran = náklon','💻 ↑↓ výška, ←→ náklon, W/S rychlost, MEZERNÍK střelba','T autopilot • V přistát'],go:'▶ LETĚT',run:()=>{const b=document.querySelector('#scr-menu [data-go="play"]');if(!SAVE.hero){b.click();return}startRoam(G.lastPos||HOME);setTimeout(()=>{FLY.open=true;flyDraw()},900)}},
 {id:'online',img:'art/shootout.jpg',t:'ONLINE',tag:'Hraj s kamarády',s:'Versus 1v1 a 2v2, řidič + střelec v jednom autě.',
  d:['Přihlas se a hraj proti kamarádům. <b>Versus 1v1 nebo 2v2</b> — jeden řídí, druhý střílí ze stejného auta.','Rány berou podle rychlosti nárazu, výbuchy dávají největší poškození. Vyhrává tým, který zničí soupeře.'],
  k:['Pozvi kamaráda odkazem nebo kódem','Řidič: ovládání auta • Střelec: míření a střelba'],go:'▶ ONLINE',run:()=>$('mOnline').click()},
 {id:'garage',img:'art/car_koncept.jpg',t:'GARÁŽ A TUNING',tag:'Auta a tuning',s:'9 aut, kola, světla, spoilery, pancíř a strom vylepšení.',
  d:['V garáži vybereš auto a vyladíš ho: kola, světla, spoilery, barvy, polepy, pancíř a další. Auto si otočíš prstem ve 3D.','Auta a díly kupuješ za <b>koruny</b>. Motor, nitro, pancíř a zbraně vylepšíš ve <b>stromu vylepšení</b> (LV ve hře) za body, nebo za koruny.'],
  k:['‹ › přepínáš auta','Tuning se ukládá ke každému autu zvlášť'],go:'▶ DO GARÁŽE',run:()=>{ensureAmbient();showGarage()}},
 {id:'radio',img:'art/street.jpg',t:'ROCK RÁDIO',tag:'Zoryx Studio',s:'17 stanic, vlastní písničky s vokály a rockové verze.',
  d:['Hudební doprovod: <b>Zoryx Studio</b>. Na <b>ROCK RÁDIU</b> metal a nu-metal, na ostatních stanicích originální písně v češtině i angličtině a nové <b>rockové verze</b> — disco, phonk, country, rap, synthwave, techno.','Stanice vždy začne písničkou. Brzy přibudou další!','🎧 Celý soundtrack (75 skladeb) poslouchej a stáhni zdarma na <a href="/radio" target="_blank" style="color:#ffcc00"><b>gta-2-racing.web.app/radio</b></a>'],
  k:['📻 / R = další stanice','⏭ / B = další písnička'],go:'▶ POSLECHNOUT ROCK',run:()=>{try{SAVE.radio='rock';save();Snd.unlock&&Snd.unlock();Snd.setStyle('rock');toast('📻 ROCK RÁDIO')}catch(e){}}}
];
const MB={i:0,t:0,pause:0};
function mbBuild(){const m=$('scr-menu');if(!m||$('mBan'))return;const el=document.createElement('div');el.id='mBan';m.appendChild(el);
 el.innerHTML=`<div class="mbt">REŽIMY HRY</div><div class="mbv"><div class="mbs">${MODES.map(M=>`<div class="mbc" data-mi="${M.id}"><div class="mbi" style="background-image:url(${M.img})"><i>${M.tag}</i></div><b>${M.t}</b><p>${M.s}</p><button data-mv="${M.id}">VÍCE ›</button></div>`).join('')}</div></div>
 <div class="mbn"><button data-mb="-1">‹</button><span>${MODES.map((_,i)=>`<i data-md="${i}"></i>`).join('')}</span><button data-mb="1">›</button></div>`;
 el.addEventListener('click',e=>{e.stopPropagation();const b=e.target.closest('[data-mb],[data-md],[data-mv],[data-mi]');if(!b)return;Snd.click&&Snd.click();MB.pause=performance.now();
  if(b.dataset.mb)mbGo(MB.i+ +b.dataset.mb);else if(b.dataset.md)mbGo(+b.dataset.md);else modePop(b.dataset.mv||b.dataset.mi)});
 let sx=null;el.addEventListener('touchstart',e=>{sx=e.touches[0].clientX},{passive:true});el.addEventListener('touchend',e=>{if(sx===null)return;const d=e.changedTouches[0].clientX-sx;sx=null;if(Math.abs(d)>40){MB.pause=performance.now();mbGo(MB.i+(d<0?1:-1))}},{passive:true});
 mbGo(0);setInterval(()=>{if(performance.now()-MB.pause>12000&&m.classList.contains('on')&&!$('modePop')?.classList.contains('on'))mbGo(MB.i+1)},5500)}
function mbGo(i){const n=MODES.length;MB.i=(i+n)%n;const el=$('mBan');if(!el)return;el.querySelector('.mbs').style.transform=`translateX(${-MB.i*100}%)`;el.querySelectorAll('[data-md]').forEach((d,k)=>d.classList.toggle('on',k===MB.i))}
function modePop(id){const M=MODES.find(x=>x.id===id);if(!M)return;let el=$('modePop');if(!el){el=document.createElement('div');el.id='modePop';document.body.appendChild(el);
  el.addEventListener('click',e=>{e.stopPropagation();if(e.target===el||e.target.closest('[data-px]')){el.classList.remove('on');return}const g=e.target.closest('[data-pg]');if(g){Snd.click&&Snd.click();el.classList.remove('on');const M2=MODES.find(x=>x.id===g.dataset.pg);M2&&M2.run()}})}
 el.innerHTML=`<div class="mpb"><div class="mpi" style="background-image:linear-gradient(180deg,rgba(0,0,0,0) 40%,rgba(10,12,22,1)),url(${M.img})"><i>${M.tag}</i><h3>${M.t}</h3></div><div class="mpt">${M.d.map(p=>`<p>${p}</p>`).join('')}<div class="mpk"><b>JAK HRÁT</b>${M.k.map(k=>`<span>${k}</span>`).join('')}</div></div>
 <div class="mpn"><button class="btn" data-pg="${M.id}">${M.go}</button><button class="btn dark" data-px="1">ZAVŘÍT</button></div></div>`;el.classList.add('on')}
addEventListener('keydown',e=>{if(e.code==='Escape'){const el=$('modePop');if(el&&el.classList.contains('on')){el.classList.remove('on');e.stopImmediatePropagation()}}},true);
{const st=document.createElement('style');st.textContent=`
#mBan{position:fixed;right:max(12px,env(safe-area-inset-right));top:50%;transform:translateY(-50%);width:min(340px,46vw);z-index:5;pointer-events:auto;font-family:Oswald,sans-serif;color:#fff}
#mBan .mbt{font:700 11px Oswald,sans-serif;letter-spacing:3px;color:#aab;text-shadow:0 1px 3px #000;margin:0 0 4px 2px}
#mBan .mbv{overflow:hidden;border-radius:14px;border:2px solid rgba(255,204,26,.85);box-shadow:0 8px 30px rgba(0,0,0,.6);background:rgba(8,10,20,.88)}
#mBan .mbs{display:flex;transition:transform .45s cubic-bezier(.3,.7,.2,1)}
#mBan .mbc{flex:0 0 100%;cursor:pointer;padding-bottom:10px}
#mBan .mbi{aspect-ratio:16/10;background:#111 center/cover;position:relative}#mBan .mbi i{position:absolute;left:8px;top:8px;background:#ff2d55;color:#fff;font:700 11px Oswald,sans-serif;font-style:normal;padding:2px 7px;border-radius:5px;letter-spacing:.5px}
#mBan b{display:block;font:400 clamp(20px,4.6vw,28px) Bangers,sans-serif;letter-spacing:1.5px;color:#ffcc1a;margin:6px 10px 0;line-height:1}
#mBan p{font-size:clamp(11px,2.9vw,14px);line-height:1.3;margin:4px 10px 8px;color:#dfe3ff}
#mBan .mbc button{margin:0 10px;background:#1aa3ff;color:#fff;border:2px solid #fff;border-radius:8px;font:400 16px Bangers,sans-serif;letter-spacing:1px;padding:3px 12px;cursor:pointer}
#mBan .mbn{display:flex;align-items:center;justify-content:space-between;margin-top:6px}#mBan .mbn button{background:rgba(8,10,20,.8);color:#fff;border:1px solid rgba(255,255,255,.35);border-radius:8px;width:34px;height:28px;font-size:18px;cursor:pointer}
#mBan .mbn span{display:flex;gap:5px}#mBan .mbn i{width:8px;height:8px;border-radius:50%;background:rgba(255,255,255,.3);cursor:pointer}#mBan .mbn i.on{background:#ffcc1a}
#scr-menu:not(.on) #mBan{display:none}
@media (max-height:430px){#mBan{width:min(250px,32vw);top:calc(50% + 26px)}#mBan p{display:none}}
#modePop{position:fixed;inset:0;z-index:62;display:none;align-items:center;justify-content:center;background:rgba(4,5,12,.8);padding:12px;font-family:Oswald,sans-serif;color:#fff}#modePop.on{display:flex}
#modePop .mpb{width:min(96vw,540px);max-height:94vh;overflow:auto;background:#0a0c16;border:2px solid #ffcc1a;border-radius:16px;box-shadow:0 10px 40px rgba(0,0,0,.7)}
#modePop .mpi{aspect-ratio:16/8;background:#111 center/cover;position:relative;display:flex;flex-direction:column;justify-content:flex-end;padding:10px 14px}
#modePop .mpi i{position:absolute;left:12px;top:12px;background:#ff2d55;font:700 12px Oswald,sans-serif;font-style:normal;padding:3px 8px;border-radius:5px}
#modePop h3{font:400 clamp(30px,8vw,44px) Bangers,sans-serif;letter-spacing:2px;color:#ffcc1a;margin:0;text-shadow:0 3px 8px #000}
#modePop .mpt{padding:6px 16px 4px}#modePop p{font-size:15px;line-height:1.45;margin:6px 0;color:#e8ebff}#modePop p b{color:#7fd0ff}
#modePop .mpk{margin:10px 0 4px;display:flex;flex-direction:column;gap:5px}#modePop .mpk b{font:700 11px Oswald,sans-serif;letter-spacing:3px;color:#aab}#modePop .mpk span{background:#1a1f36;border-left:3px solid #1aa3ff;border-radius:6px;padding:5px 10px;font-size:14px}
#modePop .mpn{display:flex;gap:10px;padding:10px 16px 16px}#modePop .mpn .btn{flex:1;margin:0;min-width:0;width:auto;font-size:20px;padding:6px 8px}
`;document.head.appendChild(st)}
mbBuild();
