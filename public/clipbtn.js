// Komiksový klip pod přehrávačem: obrázky se střídají přesně podle času písničky (A.currentTime), takže přetáčení i další skladba fungují samy.
// Písničky s textem mají ruční scénář (clips/tl.json → songs), ostatní se stříhají podle hlasitosti (EQD) z obrázků stanice (→ st).
(()=>{let TL=null,key='',shots=null,cur=-1,an=[],hid=false,tLoad=0,eqWas=null;/* ✕ platí jen do zavření stránky */try{hid=sessionStorage.getItem('usti_clip_off')==='1'}catch(e){}
const css=document.createElement('style');css.textContent=`#clp{position:relative;margin:2px 10px 10px;height:min(54vw,300px);border:3px solid #000;border-radius:8px;overflow:hidden;background:#05060c;box-shadow:0 0 0 1px var(--c,#ffcc00);cursor:pointer;display:none}
#clp.on{display:block}#clp.cov .clpT{display:none}@keyframes clpGo{50%{scale:1.06}}#clp .go{animation:clpGo .92s ease-in-out infinite;display:none;position:absolute;left:50%;bottom:10px;transform:translateX(-50%) rotate(-2deg);z-index:3;white-space:nowrap;border:4px solid #000;border-radius:14px;background:#ffcc00;color:#111;font:400 clamp(18px,5.4vw,28px)/1 Bangers,Impact,sans-serif;letter-spacing:.04em;padding:9px 16px;box-shadow:4px 5px 0 #000;cursor:pointer}#clp.cov .go{display:block}#clp.cov .x{display:none}#wa.fl #clp{height:min(30vw,170px);margin:0 10px 8px}@media(max-height:520px){#wa.fl #clp{display:none}}
#clp .clpI,#clpM .clpI{position:absolute;inset:0;will-change:transform}#clp img,#clpM img{position:absolute;left:0;top:0;transform-origin:0 0;will-change:transform;max-width:none}
.clpT{position:absolute;left:50%;bottom:8px;transform:translateX(-50%) rotate(-1deg);width:max-content;max-width:92%;text-align:center;font:400 clamp(15px,4.4vw,22px)/1.15 Bangers,Impact,sans-serif;letter-spacing:.03em;background:#ffe25a;color:#111;border:3px solid #000;border-radius:8px;padding:4px 10px;box-shadow:3px 3px 0 #000;z-index:2}.clpT:empty{display:none}.clpT.l{background:#ff3b46;color:#fff;font-size:clamp(18px,5.6vw,28px)}
#wa.fl .clpT{font-size:14px;padding:2px 8px;bottom:4px;border-width:2px}.clpF{position:absolute;inset:0;background:#fff;opacity:0;pointer-events:none;z-index:1}
#clp .x{position:absolute;right:4px;top:4px;z-index:3;width:32px;height:32px;border:0;border-radius:50%;background:#000a;color:#fff;font-size:15px;cursor:pointer}
#clpM{position:fixed;inset:0;z-index:120;background:#000e;display:none;align-items:center;justify-content:center}#clpM.on{display:flex}#clpM .bx{position:relative;height:min(88vh,860px);height:min(88dvh,860px);aspect-ratio:9/16;max-width:96vw;border:4px solid #000;border-radius:12px;overflow:hidden;background:#05060c;box-shadow:0 0 0 3px var(--c,#ffcc00),0 0 40px var(--c,#ffcc00)}
#clpM .clpT{bottom:7%;font-size:clamp(20px,6vw,30px)}#clpM .clpT.l{font-size:clamp(26px,8vw,40px)}#clpM .x{position:absolute;right:8px;top:8px;z-index:3;width:44px;height:44px;border-radius:50%;border:2px solid #000;background:#ffcc00;font-size:20px;cursor:pointer}
#clpM .tap{display:none;position:absolute;inset:0;z-index:2;cursor:pointer;font-family:Bangers,Impact,sans-serif;text-align:center}#clpM.cov .tap{display:block}#clpM.cov .clpT{display:none}
#clpM .tap b{position:absolute;left:0;right:0;top:16px;font-weight:400;font-size:clamp(34px,11vw,54px);line-height:1;color:#ffcc00;letter-spacing:.03em;-webkit-text-stroke:7px #000;paint-order:stroke fill}#clpM .tap i{position:absolute;left:50%;bottom:8%;transform:translateX(-50%) rotate(-2deg);animation:clpGo .92s ease-in-out infinite;white-space:nowrap;font-style:normal;font-size:clamp(23px,7.2vw,36px);line-height:1;color:#111;background:#ffcc00;border:4px solid #000;border-radius:14px;padding:13px 18px;box-shadow:4px 5px 0 #000}#clpM.cov .x{top:62px;background:#000a;color:#fff}
/* telefon: klip přes celou šířku, v plovoucím přehrávači místo ekvalizéru */
@media(max-width:640px){#clp{margin:2px 0 0;border-width:3px 0 0;border-radius:0 0 8px 8px;height:min(92vw,52vh);height:min(92vw,54svh)}#clp .go{bottom:auto;top:14px}#clp .x{width:40px;height:40px}
#wa.fl{left:0;right:0}#wa.fl .wm>:not(#waT){flex:1 1 100%;width:100%;box-sizing:border-box}#wa.fl #waT,#wa.fl .wv{display:none}#wa.fl #clp{margin:0;height:min(60vw,36vh);height:min(60vw,36svh)}#wa.fl .clpT{font-size:17px;padding:3px 10px;bottom:7px}#wa.fl .clpT.l{font-size:20px}}
@media(max-height:520px){#wa.fl #clp{display:none}}`;document.head.appendChild(css);
const mk=()=>{const d=document.createElement('div');d.innerHTML='<div class="clpI"></div><div class="clpF"></div><div class="clpT"></div>';return[...d.children]};
const inl=document.createElement('div');inl.id='clp';inl.append(...mk());{const x=document.createElement('button');x.className='x';x.textContent='✕';x.setAttribute('aria-label','Skrýt klip');inl.appendChild(x);const g=document.createElement('button');g.className='go';g.textContent='🔊 PUSTIT SE ZVUKEM';inl.appendChild(g)}
const m=document.createElement('div');m.id='clpM';m.innerHTML='<div class="bx"></div>';const bx=m.firstChild;bx.append(...mk());{const x=document.createElement('button');x.className='x';x.textContent='✕';x.setAttribute('aria-label','Zavřít');bx.appendChild(x);const g=document.createElement('div');g.className='tap';g.innerHTML='<b>ÚSTÍ RÁDIO</b><i>🔊 KLEPNI A HRAJEME</i>';bx.appendChild(g)}document.body.appendChild(m);
const full=()=>m.classList.contains('on'),box=()=>full()?bx:inl,trk=()=>Q[qi],tk=t=>t.f.replace(/^.*\//,'').replace(/\.mp3.*$/,'');
const CB=(window.Capacitor&&Capacitor.isNativePlatform&&Capacitor.isNativePlatform())?'https://gta-2-racing.web.app/':'';const url=f=>f.startsWith('story/')?CB+'art/'+f+'.webp?v=5':'art/'+f+'.jpg?v=5',IM={};
const pic=f=>{if(!IM[f]){const i=new Image();i.decoding='async';i.src=url(f);IM[f]=i}return IM[f]};
function load(){if(TL||tLoad)return;tLoad=1;fetch('clips/tl.json?v=15').then(r=>r.json()).then(j=>{TL=j;key=''}).catch(()=>{setTimeout(()=>{tLoad=0},8000)})}
// střih podle hlasitosti: tichá část → klidné obrázky, hlasitá → akce
function autoShots(t){const S=TL.st[t.s.k];if(!S)return null;const D=A.duration||t.d||120,E=[],seed=t.n||1;
 if(EQD){const n=Math.floor(EQD.length/24/12);for(let s=0;s<n;s++){let v=0;for(let i=s*288;i<(s+1)*288;i++)v+=EQD[i];E.push(v/288)}}
 const o=E.slice().sort((a,b)=>a-b),lo=o[Math.floor(o.length*.25)],hi=o[Math.floor(o.length*.6)],lv=x=>{if(!E.length)return 1;const v=E[Math.min(E.length-1,Math.floor(x))];return v<lo?0:v>=hi?2:1};
 const u=[seed,seed,seed],r=[];let x=0,pv='';while(x<D-1.5){const l=lv(x+.5);let d=l===2?2.4:3.4;const mx=l===2?3.6:5.6;while(d<mx&&lv(x+d+.5)===l)d+=.6;let f=S[l][u[l]++%S[l].length];if(f===pv)f=S[l][u[l]++%S[l].length];if(f===pv)f=S[(l+1)%3].find(q=>q!==pv)||f;pv=f;r.push([x,f,'',l]);x+=d}return r}
function setup(){const t=trk();if(!TL||!t||!t.s)return;const k=t.f+(EQD?1:0);if(k===key)return;if(EQK&&EQK!==tk(t))return;key=k;shots=TL.songs[tk(t)]||autoShots(t);cur=-1;inl.style.setProperty('--c',t.s.c);bx.style.setProperty('--c',t.s.c)}
const fl=b=>{const f=b.querySelector('.clpF');if(f.animate)f.animate([{opacity:.32},{opacity:0}],{duration:160})};
// a_* = list 2×2 se čtyřmi fázemi pohybu: listují se do rytmu jako kreslený film, předchozí fáze krátce prosvítá
// ukázka bez zvuku: než telefon dovolí zvuk (první klepnutí), běží refrén klipu podle vlastních hodin
let pv0=0;const PV=()=>!!window.CLP_COVER&&A.paused&&!A.currentTime,PZ=()=>PV()?false:A.paused,
 CT=()=>{if(!PV()){pv0=0;return A.currentTime}if(!pv0)pv0=performance.now();const s=(performance.now()-pv0)/1000,C=caps(),a=C?36.98:0,b=C?57.28:(A.duration||60);return a+s%(b-a)};
let FL=null,CI=-2,BT=null;
const caps=()=>TL&&TL.cap&&trk()&&TL.cap[tk(trk())],kick=ct=>{const K=TL.kick&&TL.kick[tk(trk())];return!K||K.some(k=>ct>=k[0]&&ct<k[1])};
// text podle slov, obraz poskočí s každým úderem bubnu
function beat(ct){const b=box(),C=caps();if(C){const i=C.findIndex(c=>ct>=c[0]&&ct<c[1]);if(i!==CI){CI=i;const T=b.querySelector('.clpT');T.textContent=i<0?'':C[i][2];T.classList.toggle('l',i>=0&&C[i][3]===2);if(i>=0&&T.animate)T.animate([{scale:'1.35'},{scale:'1'}],{duration:140,easing:'ease-out'})}}
 const t=trk(),B=t&&(TL.beat||{})[tk(t)];if(!B||!shots||!shots[cur])return;const q=Math.floor((ct+.02-B[0])/B[1]);if(q===BT)return;BT=q;const L=shots[cur][3];if(!kick(ct)&&!/a_(lever|r_pedal)/.test(shots[cur][1]))return; /* páka: tah v tichu před dropem */const h=b.querySelector('.clpI'),z=L===2?1.07:1.035,x=L===2?(q%2?.8:-.8):0;if(h.animate)h.animate([{transform:`scale(${z}) translateX(${x}%)`},{transform:'none'}],{duration:210,easing:'ease-out'})}
function flip(b,h,s,el,W,H){an=[];const pw=el.naturalWidth/2,ph=el.naturalHeight/2,k=Math.max(H/ph,W/pw>1.05*H/ph?0:W/pw),w=pw*k,n=Math.max(1,Math.ceil(W/w-.05)),x0=(W-n*w)/2,y0=(H-ph*k)/2,cs=[];h.replaceChildren();
 for(let i=0;i<n;i++){const c=document.createElement('div');c.style.cssText=`position:absolute;overflow:hidden;left:${x0+i*w}px;top:${y0}px;width:${w+.5}px;height:${ph*k}px`+(i%2?';transform:scaleX(-1)':'');const L=[0,1].map(()=>{const m=el.cloneNode();m.style.width=pw*2*k+'px';m.style.height=ph*2*k+'px';c.appendChild(m);return m});h.appendChild(c);cs.push(L)}
 FL={cs,s,w,h:ph*k,p:-1,f:-1};step2(CT())}
function step2(ct){const F=FL,t=trk(),B=(TL.beat||{})[tk(t)]||[0,.46],SQ=(TL.seq||{})[F.s[1]]||[0,1,2,3],q=Math.max(0,Math.floor((ct+.02-B[0])/B[1]*(kick(ct)?2:1))),f=SQ[q%SQ.length];if(q===F.p||f===F.f)return;F.p=q;const pf=q%2?F.f:-1;F.f=f; // na úder bubnu ostrý střih, mezi údery prosvítá předchozí kresba

 const at=(m,f)=>m.style.transform=`translate(${-(f%2)*F.w}px,${-(f>>1)*F.h}px)`;for(const[a,g]of F.cs){at(a,f);if(pf<0||!g.animate){g.style.opacity=0;continue}at(g,pf);g.style.opacity=0;g.animate([{opacity:.6},{opacity:0}],{duration:110})}}
function draw(i,ct){FL=null;const s=shots[i],b=box(),W=b.clientWidth,H=b.clientHeight;if(!W||!H)return;const end=i+1<shots.length?shots[i+1][0]:(A.duration||s[0]+5),dur=Math.max(.6,end-s[0]),el=pic(s[1]),h=b.querySelector('.clpI'),L=s[3];
 const T=b.querySelector('.clpT');if(!caps()){T.textContent=s[2];T.classList.toggle('l',L===2)}else CI=-2;
 const put=()=>{if(cur!==i||box()!==b)return;const iw=el.naturalWidth,ih=el.naturalHeight;if(!iw)return;if(s[1].includes('/a_')){flip(b,h,s,el,W,H);if(L===2&&!PZ()&&ct-s[0]<.3)fl(b);return}const im=el.cloneNode();const z=L===2?1.16:1.09,k0=Math.max(W/iw,H/ih),up=i%2===0,tall=(k0*ih-H)>H*.4;
  const pos=(k,p)=>{const ox=k*iw-W,oy=k*ih-H,fy=tall?p:.45,fx=i%3===0?.35:i%3===1?.65:.5;return`translate(${-ox*fx}px,${-oy*fy}px) scale(${k})`};
  const a=up?k0:k0*z,c=up?k0*z:k0,r=tall?(L===2?[.08,.6]:L===1?[.12,.5]:[.15,.42]):[.45,.45],p=s[1].endsWith('techno32')?[.35,.68]:up?r:[r[1],r[0]];
  im.style.width=iw+'px';im.style.height=ih+'px';im.style.transform=pos(a,p[0]);h.replaceChildren(im);an=[];
  if(im.animate){const q=im.animate([{transform:pos(a,p[0])},{transform:pos(c,p[1])}],{duration:dur*1000,easing:'linear',fill:'forwards'});q.currentTime=Math.max(0,(CT()-s[0])*1000);if(PZ())q.pause();an.push(q);
   if(L===2&&!PZ()&&ct-s[0]<.3)fl(b)}};
 if(el.complete&&el.naturalWidth)put();else{el.addEventListener('load',put,{once:true});el.addEventListener('error',()=>{delete IM[s[1]]},{once:true})}
 for(let j=1;j<3;j++)if(shots[i+j])pic(shots[i+j][1])}
function mount(){const w=document.getElementById('wa');if(w&&!inl.isConnected)w.appendChild(inl);const cov=!!window.CLP_COVER&&qi>=0&&A.paused&&!A.currentTime,on=!hid&&qi>=0&&(cov||!A.paused||A.currentTime>0);inl.classList.toggle('cov',cov);m.classList.toggle('cov',cov);if(cov&&on&&!cvO){cvO=1;m.classList.add('on');cur=-1} /* zvuk je blokovaný: stránka začne klipem přes celou obrazovku, klepnutí kamkoli pustí písničku */if(inl.classList.contains('on')!==on){inl.classList.toggle('on',on);cur=-1}return on}
let lw=0,lp=null,cvO=0;
function tick(){if(document.hidden)return;const on=mount();if(!on&&!full())return;load();setup();if(!shots||!shots.length)return;
 const ct=CT();let i=0;while(i+1<shots.length&&shots[i+1][0]<=ct+.03)i++;const w=box().clientWidth*1e4+box().clientHeight;
 if(i!==cur||w!==lw){cur=i;lw=w;draw(i,ct)}
 else if(FL)step2(ct);
 if(PZ())beat(ct);
 else if(an[0]){const x=(ct-shots[i][0])*1000;if(Math.abs((an[0].currentTime||0)-x)>350)try{an[0].currentTime=Math.max(0,x)}catch(e){}}
 if(lp!==PZ()){lp=PZ()}an.forEach(q=>{if(PZ()){if(q.playState==='running')q.pause()}else if(q.playState==='paused')q.play()})}
setInterval(tick,80);(function raf(){if(TL&&shots&&!PZ()&&!document.hidden&&(full()||(inl.isConnected&&inl.classList.contains('on')))){const n=shots[cur+1];if(n&&n[0]<=CT()+.03)tick(); /* střih dřív než další póza */if(FL)step2(CT());beat(CT())};requestAnimationFrame(raf)})();A.addEventListener('seeked',tick);A.addEventListener('playing',tick);
function close(){m.classList.remove('on');cur=-1}
function openF(){m.classList.add('on');cur=-1;load();tick();const t=trk();try{rEv('radio_clip',{station:t&&t.s&&t.s.k||'',track:t&&t.t||''})}catch(e){}}
function setHid(v){hid=v;try{sessionStorage.setItem('usti_clip_off',v?'1':'0')}catch(e){}cur=-1;tick()}
inl.addEventListener('click',e=>{if(e.target.classList.contains('x'))setHid(true);else if(inl.classList.contains('cov')){try{eqInit()}catch(e){}A.play().catch(()=>{})}else openF()});
m.addEventListener('click',e=>{if(m.classList.contains('cov')&&!e.target.classList.contains('x')){try{eqInit()}catch(e){}A.play().catch(()=>{});return}if(e.target===m||e.target.classList.contains('x'))close()});
document.addEventListener('keydown',e=>{if(e.key==='Escape')close()});
function btn(){if(hid){setHid(false);if(qi>=0)return}openF()}
function add(){const w=document.querySelector('#wa .wc');if(!w||document.getElementById('waClp'))return;const b=document.createElement('button');b.id='waClp';b.setAttribute('aria-label','Klip');b.title='Klip';b.textContent='🎬';b.onclick=btn;w.appendChild(b)}
function share(){const t=trk();const url='https://andelyusti.cz/radio'+(t?'?s='+tKey(t):'');const txt=(t?'🎧 '+t.t+' — '+t.s.n:'🎧 ÚSTÍ RÁDIO');try{rEv('radio_share',{station:t&&t.s&&t.s.k||'',track:t&&t.t||''})}catch(e){}
 if(navigator.share){navigator.share({title:'ÚSTÍ RÁDIO',text:txt,url}).catch(()=>{});return}
 const done=()=>{const e=document.createElement('div');e.textContent='Odkaz zkopírován ✔';e.style.cssText='position:fixed;left:50%;bottom:30px;transform:translateX(-50%);background:#000d;color:#fff;padding:8px 16px;border-radius:20px;z-index:130;font:15px Oswald,sans-serif';document.body.appendChild(e);setTimeout(()=>e.remove(),2000)};
 if(navigator.clipboard)navigator.clipboard.writeText(txt+'\n'+url).then(done,()=>prompt('Zkopíruj odkaz:',url));else prompt('Zkopíruj odkaz:',url)}
function addS(){const w=document.querySelector('#wa .wc');if(!w||document.getElementById('waSr'))return;const b=document.createElement('button');b.id='waSr';b.setAttribute('aria-label','Sdílet');b.title='Sdílet';b.textContent='📤';b.onclick=share;w.appendChild(b)}
add();addS();setInterval(()=>{add();addS()},1500);
})();
