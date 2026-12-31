/* ---------- Načítací obrazovka se slajdy (módy, ovládání, tuning…) ---------- */
const LDR={on:false,i:0,t:0,since:0,shown:0};
const LDRS=[
 {img:'art/keyart.jpg',h:'ÚSTÍ – MĚSTO ANDĚLŮ',p:'Otevřený svět celého <b>Ústeckého kraje</b>. Ve městě jezdíš autem, nad krajem létáš letadlem — kam chceš, až k hranici kraje.',k:['🗺 MAPA v pauze','? nápověda kdykoliv']},
 {img:'art/racestart.jpg',h:'PŘÍBĚH A MISE',p:'Žluté kruhy = <b>hlavní příběh</b>, modré = vedlejší mise, fialové = <b>Doktor Rap</b>. Najeď do kruhu a vyber, čím pojedeš — auto, nebo letadlo.',k:['E / ▶ začít misi','🧭 navigace v mapě']},
 {img:'art/ld_garage.jpg',h:'GARÁŽ A TUNING',p:'Motor Stage 1–3, převodovka, turbo, <b>nitro</b>, spoilery, kola, pancíř a <b>graffiti</b>. Tlačítkem <b>🔍 PROHLÍDKA</b> si auto prohlédneš přes celou obrazovku — zepředu, z boku, zezadu i shora.',k:['🔑 GARÁŽ v menu','◀ ▶ pohledy','+ − zoom']},
 {img:'art/ld_drift.jpg',h:'OVLÁDÁNÍ AUTA',p:'<b>Telefon:</b> ▲ plyn (jednou ťukni = tempomat), ▼ brzda, joystick zatáčení. <b>Počítač:</b> šipky / WASD, SHIFT smyk, C kamera, T autopilot.',k:['MEZERNÍK nitro','MYŠ střelba','R rádio','B písnička']},
 {img:'art/plane_koncept.jpg',h:'LETADLA',p:'Sportovní, dopravní, stíhačka, <b>ŠERŠEŇ</b> a <b>Koncept Z</b> s fialovým laserem. Letadlo zatáčí náklonem — nakloň se a přitáhni.',k:['V vzlétnout / přistát','T autopilot','Q zbraň']},
 {img:'art/plane_jet.jpg',h:'VZDUŠNÝ BOJ S BOTY',p:'Vyber <b>2–10 soupeřů</b> a čas. Každý je sám za sebe, na mapě je vidíš jako barevné šipky. Za každý sestřel <b>peníze</b>, série = ×2.',k:['⚔ BOJ / MISE','MEZERNÍK / PAL palba']},
 {img:'art/ld_flares.jpg',h:'KLAMNÉ CÍLE 🎆',p:'Když na tebe letí raketa, bliká <b>⚠ RAKETA ZA TEBOU!</b> Odpal klamné cíle — raketa se stočí za nimi a vybuchne. Máš <b>4 nálože</b>, každých 7 s se jedna dobije.',k:['Z klamné cíle','🎆 vpravo dole u ⚡']},
 {img:'art/ld_lock.jpg',h:'KONCEPT Z: ZAMĚŘENÍ',p:'Fialový <b>laser</b> i <b>rakety</b> Konceptu Z se samy navádějí na zamčený cíl. Drž soupeře v kruhu, až se zamkne — pak stačí pálit.',k:['Q přepnout zbraň','MEZERNÍK / PAL']},
 {img:'art/rap.jpg',h:'DOKTOR RAP',p:'Černý plášť, zlatý mikrofon a plán, aby celé Ústí poslouchalo jen jeho rap. Porazíš ho v ulicích i ve vzduchu — <b>Vzdušný koncert</b> je finální letecká mise.',k:['💀 kapitoly Doktor Rap','🎤 letecká mise']},
 {img:'art/lucie.jpg',h:'KOČKA A ŠROT',p:'<b>Kočka</b> — řidička: nitro 2× silnější a 2× delší. <b>Šrot</b> — střelec: střílí 2× rychleji v autě i v letadle. Vybereš si na začátku hry.',k:['🦸 výběr hrdiny']},
 {img:'art/zombie.webp?v=1',h:'ZOMBIE PŘEŽITÍ',p:'Noc, mlha a hordy zombie. Ve dvou: jeden řídí, druhý střílí. Sbírej bonusy a vydrž co nejdéle.',k:['🧟 MÓDY v menu','🎮 gamepad']},
 {img:'art/shootout.jpg',h:'ONLINE VERSUS',p:'1 na 1 nebo 2 na 2 — řidič a střelec v jednom autě. Narážení bolí jen ve vysoké rychlosti.',k:['🌐 ONLINE v menu']},
 {img:'art/usti_radio_cover.jpg',h:'RÁDIO ÚSTÍ',p:'Rock, rap, DnB, synth i country. Když stanice dohraje, přepne se sama. Hudbu ovládáš i z hlavního menu a z pauzy.',k:['R další stanice','B další písnička']},
 {img:'art/bridge.jpg',h:'ŠIRŠÍ MĚSTO',p:'Ústí je o čtvrtinu větší — širší silnice na honičky a drift. A za městem začíná kraj: Teplice, Děčín, Most, Litoměřice…',k:['🛣 drift SHIFT']}
];
/* zombie mód má vlastní slajdy, nic o letadlech a rádiu */
const ZLDRS=[
 {img:'art/zl_cil.webp?v=1',h:'KAM JEDEŠ',p:'Dojeď k <b>zelenému sloupu</b>. Vede tě k němu <b>zelená šipka</b>. Je jich 27: z Ústí přes <b>Děčín</b> a <b>Tisou</b> zpátky domů. Na každém dostaneš opravu, munici a nitro.',k:['27 úrovní','po smrti od posledního hotového místa']},
 {img:'art/zl_autopilot.webp?v=1',h:'AUTOPILOT',p:'Zapni ho a auto <b>jede samo</b> k cíli. Uhýbá překážkám a sbírá lékárničky, munici i nitro u cesty. Ty jen <b>střílíš</b> – míření si cíl najde samo.',k:isTouch?['AUTO PILOT vedle nitra','podrž PAL']:['T autopilot','MYŠ / MEZERNÍK střelba']},
 {img:'art/zl_vyber.webp?v=1',h:'PŘEPNI ZBRAŇ',p:'<b>Kulomet</b> na hordu, <b>raketomet</b> na auta a bosse, <b>granáty</b> kolem sebe, <b>blesk</b> skáče mezi nimi, <b>oheň</b> pálí zpod auta. Munice dochází – pak se zbraň přepne sama.',k:isTouch?['ťukni na obrázek zbraně','PAL střelba']:['Q nebo pravé tlačítko = další zbraň']},
 {img:'art/zl_vylepseni.webp?v=1',h:'VYLEPŠUJ AUTO',p:'Za zombie máš <b>zkušenosti</b>. Každá úroveň dá <b>bod</b>, každá pátá dva. Vylepši motor, pancíř, nitro i zbraně – za body, nebo za <b>koruny</b>.',k:['ťukni na LV nahoře','nebo pauza → ⭐ VYLEPŠENÍ']},
 {img:'art/zl_bossove.webp?v=1',h:'BOSSOVÉ',p:'Vyber <b>DO BOJE!</b> a autopilot krouží kolem bosse, nebo <b>PROJET DÁL</b>. Kde je, ukazuje <b>oranžová šipka</b>. Když slábne, zuří a volá hordu. Odměna od <b>30 000 Kč</b>.',k:['raketomet na bosse','VLNA na hordu']},
 {img:'art/zl_triky.webp?v=1',h:'VLNA, MINY, OHEŇ',p:'<b>Zvuková vlna</b> odhodí všechny kolem auta. Ve větvi <b>TRIKY</b> si koupíš <b>miny</b> za autem a <b>ohnivé nitro</b> – fungují samy, k jakékoli zbrani.',k:[isTouch?'tlačítko VLNA':'X vlna','⭐ větev TRIKY']},
 {img:'art/zl_druhy.webp?v=1',h:'KDO CO UMÍ',p:'<b>Běžec</b> tě dožene, <b>plazivec</b> leze pod auto, <b>skokan</b> skočí na kapotu, <b>plivač</b> plive sliz na dálku a <b>tlouštík</b> vydrží nejvíc.',k:['přejeď je','nebo je sestřel']},
 {img:'art/zl_bonusy.webp?v=1',h:'SBÍREJ A POZOR NA SLIZ',p:'<b>Lékárnička</b> opraví auto – od 8. úrovně k tobě při nízkém zdraví sama přiletí. <b>Bedna</b> doplní munici, <b>lahev</b> nitro. Zelený <b>sliz</b> tě zpomalí.',k:['♥ oprava','munice','nitro']},
 {img:'art/zombie.webp?v=1',h:'KOČKA A ŠROT',p:'<b>Kočka</b> řídí: lepší ovládání a nitro 2× silnější i delší. <b>Šrot</b> střílí: poškození +60 % a dvojnásobná kadence.',k:['POSTAVY v menu']},
 {img:'art/zl_auta.webp?v=1',h:'NAKAŽENÁ AUTA',p:'Džípy, dodávky i kamiony hnijí s nimi. Honí tě a <b>přehrazují silnici</b>. Prostřílej se, nebo je objeď.',k:['rakety na auta','nitro na útěk']},
 {img:'art/zl_boss.webp?v=1',h:'KDYŽ DOJDE MUNICE',p:'Jeď na <b>taran</b>! Rozjeď se, zapni nitro a cestou seber bedny. Jen do obra nenarážej: stojí jako <b>zeď</b>.',k:['bedny leží u cesty','⭐ BERANIDLO = silnější náraz']}
];
const ldrL=()=>LDR.z?ZLDRS:LDRS;
function ldrCss(){if($('ldrCss'))return;const s=document.createElement('style');s.id='ldrCss';s.textContent=`
#ldr{position:fixed;inset:0;z-index:300;display:none;flex-direction:column;align-items:center;justify-content:center;background:radial-gradient(ellipse at 50% 30%,#2a1238,#07060c 75%);color:#fff;font-family:Oswald,sans-serif;padding:max(14px,env(safe-area-inset-top)) 16px max(14px,env(safe-area-inset-bottom));opacity:0;transition:opacity .5s}
#ldr.on{display:flex}#ldr.vis{opacity:1}
#ldr .card{width:min(94vw,720px);background:rgba(10,8,18,.85);border:2px solid rgba(255,204,26,.6);border-radius:16px;overflow:hidden;box-shadow:0 10px 50px rgba(0,0,0,.6);cursor:pointer}
#ldr .im{position:relative;width:100%;aspect-ratio:16/8;background:#111 center/cover no-repeat;transition:background-image .3s}
#ldr .im:after{content:'';position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 55%,rgba(10,8,18,.95))}
#ldr .im b{position:absolute;left:16px;bottom:8px;z-index:1;font:400 34px Bangers,sans-serif;letter-spacing:2px;color:#ffcc1a;text-shadow:3px 3px 0 #000}
#ldr .tx{padding:8px 16px 14px;font-size:15px;line-height:1.4;color:#e6e2f0}#ldr .tx b{color:#ffcc1a}
#ldr .ks{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}#ldr .ks span{font-size:12px;padding:3px 8px;border-radius:7px;background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.2)}
#ldr .dots{display:flex;gap:6px;margin:12px 0 8px}#ldr .dots i{width:8px;height:8px;border-radius:50%;background:rgba(255,255,255,.25)}#ldr .dots i.on{background:#ffcc1a}
#ldr .bar{width:min(94vw,720px);height:10px;border-radius:6px;background:rgba(255,255,255,.12);overflow:hidden;border:1px solid rgba(255,255,255,.2)}#ldr .bar i{display:block;height:100%;width:0;background:linear-gradient(90deg,#c04dff,#ffcc1a);transition:width .4s}
#ldr .st{margin-top:6px;font:400 20px Bangers,sans-serif;letter-spacing:2px;color:#ffcc1a}
#ldr .hint{font-size:11px;color:#998;margin-top:2px}
#ldr.zz{background:radial-gradient(ellipse at 50% 30%,#12240f,#050806 75%)}#ldr.zz .card{border-color:rgba(108,220,60,.6)}#ldr.zz .im b,#ldr.zz .st,#ldr.zz .tx b{color:#7fe04a}#ldr.zz .dots i.on{background:#7fe04a}#ldr.zz .bar i{background:linear-gradient(90deg,#2f7a22,#8ff04f)}#ldr.zz .im{aspect-ratio:16/9;background-position:50% 35%}
@media (max-height:520px){#ldr .hint{display:none}#ldr .dots{margin:6px 0 4px}#ldr .im{aspect-ratio:16/3.6}#ldr .im b{font-size:26px}#ldr .tx{font-size:13px;padding:6px 12px 10px}}
@media (max-width:520px){#ldr .im{aspect-ratio:16/10}#ldr .im b{font-size:28px}}`;document.head.appendChild(s)}
function ldrEl(){let e=$('ldr');if(e)return e;ldrCss();e=document.createElement('div');e.id='ldr';e.innerHTML='<div class="card"><div class="im"><b></b></div><div class="tx"><div class="p"></div><div class="ks"></div></div></div><div class="dots">'+LDRS.map(()=>'<i></i>').join('')+'</div><div class="bar"><i></i></div><div class="st">NAČÍTÁM ÚSTECKÝ KRAJ…</div><div class="hint">ťukni na kartu = další tip</div>';
 e.querySelector('.card').onclick=ev=>{ev.stopPropagation();ldrSlide(LDR.i+1)};document.body.appendChild(e);return e}
function ldrSlide(i){const e=ldrEl(),L=ldrL();{const d=e.querySelector('.dots');if(d.children.length!==L.length)d.innerHTML=L.map(()=>'<i></i>').join('')}LDR.i=(i+L.length)%L.length;LDR.t=0;const s=L[LDR.i];{const im=new Image();im.src=L[(LDR.i+1)%L.length].img}e.querySelector('.im').style.backgroundImage=`url(${s.img})`;e.querySelector('.im b').textContent=s.h;e.querySelector('.p').innerHTML=s.p;e.querySelector('.ks').innerHTML=s.k.map(k=>`<span>${k}</span>`).join('');e.querySelectorAll('.dots i').forEach((d,j)=>d.classList.toggle('on',j===LDR.i))}
/* progress 0..1 */
const LDRC=['golfik','civka','bavorak','felda','traffic_kombi','traffic_taxi'];
function ldrCars(){if(typeof R3==='undefined'||!R3.aiCar)return 1;let n=0;const LC=isTouch&&typeof G!=='undefined'&&(G.zombie||G.zIntro)?['civka','traffic_kombi']:LDRC;for(const id of LC){try{R3.aiCar(id)}catch(e){}if(R3.aiCars&&R3.aiCars[id])n++}return n/LC.length}
function ldrProg(){if(typeof R3==='undefined')return 0;let p=0;const Z=typeof G!=='undefined'&&G.zombie&&LQ.on;if(R3.ok)p+=.2;if(Z)p+=.45*LQ.prog();else if(R3.pkDone)p+=.15;if(!Z){p+=.15*Math.min(1,((R3.aiPeople&&R3.aiPeople.length)||0)/6);p+=.15*ldrCars()}
 const w=typeof G!=='undefined'&&G.world,q=w&&(w.player||w.cam);if(q&&R3.chunks&&R3.CH){const S=R3.CH*T,cx=Math.floor(q.x/S),cy=Math.floor(q.y/S),nx=Math.ceil(MAPPX/S),ny=Math.ceil(MAPPY/S);let want=0,have=0;for(let y=cy-1;y<=cy+1;y++)for(let x=cx-1;x<=cx+1;x++){if(x<0||y<0||x>=nx||y>=ny)continue;want++;if(R3.chunks.has(R3.chunkKey(x,y)))have++}p+=.35*(want?have/want:1)}
 /* když se skoro hotové načítání 5 s nehne, pustit do hry, zbytek se dotáhne za jízdy */const tn=performance.now();if(Math.abs(p-(ldrProg.p||0))>.002){ldrProg.p=p;ldrProg.t=tn}else if(p>=.9&&p<.999&&tn-ldrProg.t>5000)return 1; return Math.min(1,p)}
/* zombie × město: slajdy se přepnou i tehdy, když načítání běželo už před volbou režimu */
function ldrMode(){const e=ldrEl(),z=!!(LDR.zs||typeof G!=='undefined'&&(G.zombie||G.zIntro));if(LDR.z===z)return false;LDR.z=z;e.classList.toggle('zz',z);return true}
/* každé spuštění zombie začne další kartou, ať se časem ukážou všechny */
function ldrFirst(){if(!LDR.z)return LDR.shown?LDR.i+1:Math.random()*LDRS.length|0;let n=0;try{n=+localStorage.zslide||0;localStorage.zslide=(n+3)%ZLDRS.length}catch(e){}return n}
function ldrShow(){if(typeof R3!=='undefined'&&R3.off)return;const e=ldrEl();if(LDR.on){if(ldrMode())ldrSlide(ldrFirst());return}ldrMode();LDR.on=true;LDR.warm=0;LDR.since=performance.now();ldrSlide(ldrFirst());LDR.shown++;e.classList.add('on');requestAnimationFrame(()=>e.classList.add('vis'))}
function ldrHide(){const e=$('ldr');if(!e||!LDR.on)return;LDR.on=false;e.classList.remove('vis');setTimeout(()=>{if(!LDR.on)e.classList.remove('on')},500)}
setInterval(()=>{const w=typeof G!=='undefined'&&G.world,inGame=w&&(G.mode==='roam'||G.mode==='race'||G.mode==='entering'),pr=ldrProg(),q=w&&w.player,air=q&&q.air||'',now=performance.now();
 if(w!==LDR.w||air!==LDR.air){LDR.w=w;LDR.air=air;LDR.arm=now}const armed=now-(LDR.arm||0)<2500,dead=typeof R3==='undefined'||R3.off||(!R3.ok&&now>30000);
 if(!LDR.on){if(inGame&&!dead&&(pr<.6||armed&&(pr<.999||!LDR.wd&&typeof R3!=='undefined'&&R3.warmHold))){LDR.miss=(LDR.miss||0)+1;if(LDR.miss>=2)ldrShow()}else LDR.miss=0;return}
 if(dead){ldrHide();return}
 const e=$('ldr');e.querySelector('.bar i').style.width=Math.round(pr*100)+'%';e.querySelector('.st').textContent=LDR.z&&pr<.999?'VJÍŽDÍM DO MRTVÉHO MĚSTA… '+Math.round(pr*100)+' %':pr<.45?'NAČÍTÁM ÚSTECKÝ KRAJ… '+Math.round(pr*100)+' %':pr<.999?'STAVÍM ULICE KOLEM TEBE… '+Math.round(pr*100)+' %':LDR.warm?'HOTOVO!':'LADÍM GRAFIKU…';
 if(ldrMode())ldrSlide(ldrFirst());LDR.t+=.25;if(LDR.t>=5.5)ldrSlide(LDR.i+1);
 const el=performance.now()-LDR.since;if((pr>=.999&&el>1200&&(LDR.warm||typeof R3==='undefined'||!R3.warmHold))||!inGame&&el>400||el>90000){LDR.miss=0;ldrHide()}},250);
