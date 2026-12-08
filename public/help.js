/* Nápověda / tutoriál — tlačítko ? ve hře, v menu a v pauze */
const HELP={
 auta:{t:'🚗 AUTA',s:[
  {ic:'📱',h:'Jízda na telefonu',p:'Ťukni na <b>▲</b> jednou — auto se rozjede a <b>jede samo</b> (tempomat, tlačítko svítí). Dalším krátkým ťuknutím na ▲ nebo stiskem <b>▼</b> ho zastavíš; <b>▼</b> drž pro brzdu a couvání. Zatáčíš šipkami <b>◀ ▶</b>, nebo prstem po obrazovce — jak ti to víc sedí. <b>NITRO</b> = zrychlení.',k:['▲ ťuk = jede samo','▼ brzda / stop','◀ ▶ zatáčení','NITRO']},
  {ic:'🔧',h:'Výkonový tuning (Drago a další)',p:'V <b>Garáži → tuning</b> vylepšíš <b>Motor</b> (Stage 1–3), <b>Převodovku</b>, <b>Turbo</b> a <b>Aerodynamiku</b> (lepší ovládání). Drago má navíc exkluzivní <b>DRAGO Z-KIT</b> — výkon jako Koncept Z a víc zdraví. Plně vytuněné Drago předjede i Koncept Z.'},
  {ic:'🚀',h:'Nitro a jeho prokačka',p:'Tlačítko <b>NITRO</b> (klávesa <b>N</b>) zapne / vypne nitro. V <b>Garáži → tuning</b> si koupíš <b>Nitro – síla</b> (víc tahu a vyšší rychlost, až Stage 3 = raketa) a <b>Nitro – zásoba</b> (nitro vydrží místo ~5 s až ~18 s). Prokačka platí pro každé auto zvlášť.'},
  {ic:'💻',h:'Jízda na počítači',p:'Šipky nebo WASD. Myší míříš a střílíš.',k:['↑ plyn','↓ brzda / couvání','← → zatáčení','MEZERNÍK nitro','SHIFT smyk','C kamera','E motor','P pauza']},
  {ic:'🎥',h:'3 pohledy kamery',p:'Tlačítko <b>🎥</b> (klávesa <b>C</b>) přepíná pohled: <b>ZVENKU</b> (kamera za autem), <b>Z AUTA</b> (z kabiny řidiče — vidíš volant, budíky a zpětné zrcátko) a <b>SHORA</b> (klasický pohled z výšky, dobrý přehled o ulicích). V letadle 🎥 přepíná pohled z kokpitu.'},
  {ic:'🚋',h:'Autopilot',p:'Tlačítko <b>🚋</b> (klávesa <b>T</b>). Auto pak jede samo — <b>po misi rovnou k cíli</b>, nebo jen tak po městě. Na začátku je <b>vypnutý</b>, zapni si ho, až budeš chtít. Ťuknutím na ◀ ▶ odbočíš, podržením řídíš sám.'},
  {ic:'🔧',h:'Garáž a tuning',p:'V <b>GARÁŽI</b> vybereš auto a <b>vylepšíš</b> ho: kola, světla, spoilery, barvy, pancíř. Teď jsou všechna auta <b>ZDARMA — sleva 100 %</b>.'},
  {ic:'🎯',h:'Mise',p:'Mise jsou <b>žluté a modré kruhy</b> ve městě. Najeď do kruhu a mise začne. Mapu misí najdeš v pauze. Ikona <b>?</b> nahoře tuhle nápovědu kdykoliv otevře.'}]},
 letadla:{t:'✈ LETADLA',s:[
  {ic:'✈️',h:'Jak vzlétnout',p:'Ve městě ťukni na <b>✈ LETADLA</b> (klávesa <b>V</b>) a vyber stroj: sportovní, dopravní, stíhačku nebo <b>KONCEPT Z</b> s fialovým laserem. Všechna jsou odemčená. Letadlo je <b>nezničitelné</b> — o zem a střechy se jen odrazí.'},
  {ic:'📱',h:'Letadlo na telefonu',p:'Levý <b>joystick</b>: prst <b>nahoru = stoupáš</b>, <b>dolů = klesáš</b>, doleva/doprava = náklon a zatáčka.',k:['PAL střelba','🎯 zbraň','⚡ rychleji','🐢 pomaleji','🎥 kokpit','AP autopilot']},
  {ic:'💻',h:'Letadlo na počítači',p:'Letadlo zatáčí <b>náklonem</b> — nakloň se a mírně přitáhni nahoru.',k:['↑ nahoru','↓ dolů','← → / A D náklon','W / S rychlost','SHIFT přídavné spalování','MEZERNÍK střelba','Q zbraň','C kokpit','T autopilot','V přistát']},
  {ic:'🕹',h:'Pohled z kokpitu se šturvalem',p:'Tlačítko <b>🎥</b> (klávesa <b>C</b>) v letadle přepne na pohled <b>z kokpitu</b>. Vidíš palubní desku a <b>šturval</b>, který se hýbe s tvým řízením: nakloníš doleva/doprava = šturval se otočí, přitáhneš/potlačíš = šturval se posune. Řídíš stejně jako zvenku (prst / šipky / páčka gamepadu).'},
  {ic:'⭐',h:'Nová letadla: SU-7B a nová stíhačka',p:'V <b>HANGÁRU</b> je nové letadlo <b>SU-7B</b> (kanón, granáty, rakety, koberové bomby, přídavné spalování) a <b>stíhačka</b> má nový detailní model s kokpitem a pilotem. Vybereš je v hangáru nebo za letu tlačítkem <b>✈⇄</b> / klávesou <b>X</b>. Ovládání stejné: ← → náklon, ↑ ↓ nahoru/dolů, W/S rychlost, MEZERNÍK střelba, Q zbraň, SHIFT přídavné spalování, V přistát.'},
  {ic:'🎛',h:'Hudba v hlavním menu',p:'V hlavním menu vpravo nahoře (pod ONLINE) je přehrávač s ekvalizérem: horní řádek = <b>stanice</b>, dolní = <b>písnička</b>. Šipkami <b>‹ ›</b> přepínáš dozadu i dopředu.'},
  {ic:'📻',h:'Rádio hraje dál samo',p:'Když stanice dohraje všechny své písničky, rádio samo přepne na další stanici. Na počítači: <b>R</b> = další stanice, <b>B</b> = další písnička (nápověda je vidět vedle ikony rádia 📻). Na mobilu ťukni na 📻 nebo ⏭.'},
  {ic:'🖌',h:'Graffiti na autech a letadlech',p:'V <b>GARÁŽI</b> najdeš v tuningu řádek <b>🖌 Graffiti</b> (ÚSTÍ tag, Anděl, Labe, Plameny, Neon hvězdy, Komiks BUM!) — nastříká se na boky auta. V <b>HANGÁRU</b> si pod každým tvým letadlem vybereš <b>GRAFFITI NA LETADLE</b> — objeví se na křídlech a na trupu. Letadlové graffiti je zdarma.'},
  {ic:'🎯',h:'Mise v letadle',p:'Když najedeš do kruhu mise, vybereš čím pojedeš: <b>ZŮSTAT V DRAGO</b>, jiné své auto, nebo <b>letadlo</b> (sportovní, dopravní, stíhačka, Koncept Z). V letadle letíš k cíli podle šipky a navigace, střílíš <b>MEZERNÍKEM</b> / tlačítkem palby, <b>Q</b> přepíná zbraň (kanón • rakety • bomby).'},
  {ic:'🔄',h:'Výměna letadla za letu + rádio',p:'Za letu přepneš na jiné letadlo tlačítkem <b>✈⇄</b> (klávesa <b>X</b>) — výška i směr zůstanou. Rádio jde přepínat i v letadle: tlačítko <b>📻</b> / klávesa <b>R</b> = další stanice, <b>⏭</b> / <b>B</b> = další písnička. Hru můžeš rovnou začít v letadle: v menu <b>✈ HRÁT V LETADLE</b>.'},
  {ic:'💣',h:'Koberové bomby a vylepšení',p:'Každé letadlo má <b>KOBEROVÉ BOMBY</b> (přepni zbraň <b>Q</b> / 🎯). Jedno zmáčknutí = řada bomb za letadlem. V <b>Pauze → 🔫 ZBRANĚ</b> najdeš sekci <b>✈ LETADLA</b>: vylepši kulomet/kanón (kadence, poškození), rakety (víc raket najednou, větší výbuch) a bomby (víc bomb v řadě, větší výbuch). Vylepšení jsou zdarma.'},
  {ic:'🛬',h:'Autopilot letadla',p:'Když svítí zelené <b>AP</b> a pustíš ovládání, letadlo se <b>samo vyrovná</b> a drží bezpečnou výšku nad střechami. Pro začátečníky ideální. Na akrobacii ho vypni (AP / klávesa T).'},
  {ic:'💡',h:'Tipy',p:'Letadla jsou rychlá — zpomal <b>🐢</b> (nebo S). Stíhačka a Koncept Z mají přídavné spalování ⚡. <b>🎥</b> přepne pohled z kokpitu. Přistaneš tlačítkem <b>🛬 PŘISTÁT</b> — auto se objeví na nejbližší silnici.'}]},
 zbrane:{t:'🔫 ZBRANĚ',s:[
  {ic:'🔫',h:'3 typy zbraní',p:'<b>🔫 KULOMET</b> — nekonečná munice. <b>🚀 GRANÁTOMET</b> — velký výbuch. <b>💣 GRANÁTY</b> — hodíš před sebe. Ťukni na <b>ikonu zbraně</b> vedle PAL a zbraň se přepne (klávesa <b>Q</b>).'},
  {ic:'🧲',h:'Automatické míření',p:'Tlačítko <b>🎯</b> (klávesa <b>G</b>) zapíná a vypíná automatické míření. Když svítí červeně, kulomet a granáty samy míří na nejbližšího nepřítele před tebou — <b>bosse mají přednost</b> — a střely se k cíli lehce stáčí. Platí i pro naváděné rakety. Na policii nemíří.'},
  {ic:'🎯',h:'Střelba',p:'📱 Tlačítko <b>PAL</b> střílí, ťuknutím na obrazovku míříš. 💻 <b>Myš</b> míří, kliknutí střílí. Na policii výbuchy nefungují.'},
  {ic:'⭐',h:'Vylepšování zbraní',p:'V <b>pauze → ZBRANĚ</b> vylepšíš rychlost, poškození, dosah výbuchu a další. Normálně za peníze, <b>teď je všechno ZDARMA</b> — zkoušej, měň a vylepšuj!'},
  {ic:'🚀',h:'Zbraně letadel',p:'Letadla mají vlastní arzenál: kulomet, kanón, <b>naváděné rakety</b>, raketomet, granáty a <b>fialový laser</b> Konceptu Z. Přepínáš 🎯 nebo Q.'}]},
 hudba:{t:'🎵 HUDBA',s:[
  {ic:'🎚',h:'Ekvalizér a co hraje',p:'Pod tlačítkem <b>📻</b> skáčou malé barevné sloupečky podle hudby. V <b>pauze</b> uvidíš název stanice a písničky (třeba <b>MACHT FM • Rock verze</b>) i s větším ekvalizérem.'},
  {ic:'📻',h:'Rádio',p:'17 stanic — od rocku přes phonk a disco až po dechovku. <b>📻</b> (klávesa <b>R</b>) přepne stanici, <b>⏭</b> (klávesa <b>B</b>) pustí další písničku.'},
  {ic:'🎸',h:'Zoryx Studio',p:'Hudební doprovod: <b>Zoryx Studio</b>. Na <b>ROCK RÁDIU</b> najdeš vlastní metalové písničky na každé stanici originální songy s vokály v češtině i angličtině a na 8 stanicích nové <b>rockové verze</b> — disco, eurodance, phonk, country, pop, rap, synthwave i techno s kytarami. Stanice vždy začne písničkou. Poslechni si je! Brzy přibudou další.'},
  {ic:'🎧',h:'Soundtrack ke stažení',p:'Všech 75 skladeb si pustíš i mimo hru a stáhneš zdarma (i jako ZIP) na <a href="/radio" target="_blank" style="color:#ffcc00"><b>gta-2-racing.web.app/radio</b></a>. Pošli odkaz kamarádům!'},
  {ic:'🚗',h:'Rádio v autě a se zhasnutým displejem',p:'Rádio hraje dál, i když zhasne displej nebo přepneš aplikaci (hra se pauzne, hudba ne). V autě přes Bluetooth / CarPlay / Android Auto: <b>⏭</b> = další písnička (po poslední písničce skočí na další stanici), <b>⏮</b> = další stanice, ▶/⏸ = pauza. Stejně fungují tlačítka na zamčené obrazovce a sluchátkách.'}]}
};
const HT=['auta','letadla','zbrane','hudba'],HS={tab:'auta',i:0,prev:null};
function helpOpen(tab){let el=$('helpOv');if(!el){el=document.createElement('div');el.id='helpOv';document.body.appendChild(el);
  el.addEventListener('pointerdown',e=>e.stopPropagation());el.addEventListener('click',e=>{e.stopPropagation();const b=e.target.closest('[data-ht],[data-hn],[data-hx],[data-hd]');if(!b)return;Snd.click&&Snd.click();
   if(b.dataset.ht){HS.tab=b.dataset.ht;HS.i=0}else if(b.dataset.hd){HS.i=+b.dataset.hd}else if(b.dataset.hn){const n=HELP[HS.tab].s.length;HS.i+= +b.dataset.hn;if(HS.i>=n){const t=HT.indexOf(HS.tab);if(b.dataset.last&&t<HT.length-1){HS.tab=HT[t+1];HS.i=0}else{helpClose();return}}if(HS.i<0)HS.i=0}else if(b.dataset.hx){helpClose();return}helpDraw()})}
 HS.tab=tab||HS.tab||'auta';HS.i=0;
 if(typeof G!=='undefined'){const ps=$('scr-pause');if(G.mode==='paused'&&ps&&ps.classList.contains('on')){ps.classList.remove('on');HS.prev=G.prevMode}else if(G.mode==='roam'||G.mode==='race'){HS.prev=G.mode;G.mode='paused';Snd.engine&&Snd.engine(0,false)}}
 el.classList.add('on');helpDraw()}
function helpClose(){const el=$('helpOv');if(el)el.classList.remove('on');SAVE.helpV1=1;save();if(HS.prev&&typeof G!=='undefined'&&G.mode==='paused'){G.mode=HS.prev;G.last=performance.now()}HS.prev=null}
function helpDraw(){const el=$('helpOv'),T=HELP[HS.tab],S=T.s[HS.i],n=T.s.length,last=HS.i===n-1;
 el.innerHTML=`<div class="hbox2"><div class="htabs">${HT.map(k=>`<button data-ht="${k}" class="${k===HS.tab?'on':''}">${HELP[k].t}</button>`).join('')}</div>
 <div class="hslide"><div class="hic">${S.ic}</div><h3>${S.h}</h3><p>${S.p}</p>${S.k?`<div class="hkeys">${S.k.map(x=>`<span>${x}</span>`).join('')}</div>`:''}</div>
 <div class="hdots">${T.s.map((_,i)=>`<i data-hd="${i}" class="${i===HS.i?'on':''}"></i>`).join('')}</div>
 <div class="hnav"><button class="btn sm dark" data-hn="-1" ${HS.i?'':'disabled'}>‹ ZPĚT</button><button class="btn sm" data-hn="1" ${last?'data-last="1"':''}>${last?(HT.indexOf(HS.tab)<HT.length-1?'DALŠÍ TÉMA ›':'HOTOVO ✔'):'DÁL ›'}</button></div>
 <button class="hx" data-hx="1">✖ ZAVŘÍT</button></div>`}
addEventListener('keydown',e=>{if(e.code==='KeyH'&&typeof G!=='undefined'&&(G.mode==='roam'||G.mode==='race'||G.mode==='paused')){const el=$('helpOv');if(el&&el.classList.contains('on'))helpClose();else helpOpen(typeof FLY!=='undefined'&&FLY.on?'letadla':null)}else if(e.code==='Escape'){const el=$('helpOv');if(el&&el.classList.contains('on')){helpClose();e.stopImmediatePropagation()}}},true);
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('#helpB,#mHelp,#pHelp');if(!b)return;e.stopPropagation();Snd.click&&Snd.click();helpOpen(b.id==='helpB'&&typeof FLY!=='undefined'&&FLY.on?'letadla':null)},true);
{const _sr=window.startRoam;if(_sr)window.startRoam=function(){const r=_sr.apply(this,arguments);if(!SAVE.helpV1)setTimeout(()=>{if(G.mode==='roam'&&!SAVE.helpV1)helpOpen('auta')},1800);return r}}
{const st=document.createElement('style');st.textContent=`
#helpOv{position:fixed;inset:0;z-index:60;display:none;align-items:center;justify-content:center;background:rgba(4,5,12,.78);padding:12px;font-family:Oswald,sans-serif;color:#fff}#helpOv.on{display:flex}
#helpOv .hbox2{width:min(96vw,520px);max-height:94vh;overflow:auto;background:linear-gradient(180deg,#151a2e,#0a0c16);border:2px solid #1aa3ff;border-radius:16px;padding:12px 14px 14px;box-shadow:0 10px 40px rgba(0,0,0,.6);position:relative}
#helpOv .htabs{display:grid;grid-template-columns:repeat(4,1fr);gap:5px;margin-bottom:10px}#helpOv .htabs button{border:1px solid rgba(255,255,255,.2);background:rgba(255,255,255,.06);color:#cfd6ff;border-radius:8px;padding:7px 2px;font:400 15px Bangers,sans-serif;letter-spacing:1px;cursor:pointer}
#helpOv .htabs button.on{background:#1aa3ff;color:#fff;border-color:#fff}
#helpOv .hslide{text-align:center;min-height:250px;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:4px 6px}
#helpOv .hic{font-size:64px;line-height:1.1;margin-bottom:4px;filter:drop-shadow(0 4px 10px rgba(26,163,255,.5))}#helpOv h3{font:400 30px Bangers,sans-serif;letter-spacing:1.5px;color:#ffcc1a;margin:2px 0 6px}
#helpOv p{font-size:16px;line-height:1.45;margin:0 0 8px;color:#e8ebff}#helpOv p b{color:#7fd0ff}
#helpOv .hkeys{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;margin-top:4px}#helpOv .hkeys span{background:#222944;border:1px solid #4a5590;border-bottom-width:3px;border-radius:7px;padding:4px 9px;font-size:14px;white-space:nowrap}
#helpOv .hdots{display:flex;gap:7px;justify-content:center;margin:8px 0}#helpOv .hdots i{width:10px;height:10px;border-radius:50%;background:#3a4060;cursor:pointer}#helpOv .hdots i.on{background:#ffcc1a}
#helpOv .hnav{display:flex;justify-content:space-between;gap:10px}#helpOv .hnav .btn{flex:1}
#helpOv .hx{position:absolute;right:10px;top:-14px;background:#ff2d55;color:#fff;border:2px solid #fff;border-radius:14px;padding:3px 10px;font:13px Oswald,sans-serif;cursor:pointer}
`;document.head.appendChild(st)}
