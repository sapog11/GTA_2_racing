// "Moje hudba": vlastní soubory zůstávají jen v zařízení (IndexedDB). Analýza (BPM + spektrum pro equalizer) běží v prohlížeči.
(()=>{
const MYST={k:'my',n:'Moje hudba',c:'#7c4dff',i:'📁',d:'Tvoje vlastní soubory – zůstávají jen v tomto zařízení.',tr:[]},MY=MYST.tr,MYEQ={};
const MAXMB=80,MAXSEC=900;let db=null,nid=0;
const idb=()=>new Promise((ok,ko)=>{if(db)return ok(db);const r=indexedDB.open('usti-my',1);r.onupgradeneeded=()=>r.result.createObjectStore('f',{keyPath:'id'});r.onsuccess=()=>{db=r.result;ok(db)};r.onerror=()=>ko(r.error)});
const tx=(m,fn)=>idb().then(d=>new Promise((ok,ko)=>{const t=d.transaction('f',m),s=t.objectStore('f'),q=fn(s);t.oncomplete=()=>ok(q&&q.result);t.onerror=()=>ko(t.error)}));
function fft(re,im){const n=re.length;for(let i=1,j=0;i<n;i++){let b=n>>1;for(;j&b;b>>=1)j^=b;j^=b;if(i<j){let t=re[i];re[i]=re[j];re[j]=t;t=im[i];im[i]=im[j];im[j]=t}}
 for(let l=2;l<=n;l<<=1){const a=-2*Math.PI/l,wr=Math.cos(a),wi=Math.sin(a);for(let i=0;i<n;i+=l){let cr=1,ci=0;for(let j=0;j<l/2;j++){const u=i+j,v=u+l/2,xr=re[v]*cr-im[v]*ci,xi=re[v]*ci+im[v]*cr;re[v]=re[u]-xr;im[v]=im[u]-xi;re[u]+=xr;im[u]+=xi;const t=cr*wr-ci*wi;ci=cr*wi+ci*wr;cr=t}}}}
async function analyze(blob,prog){const AC=window.AudioContext||window.webkitAudioContext,c=new AC();let buf;try{buf=await c.decodeAudioData(await blob.arrayBuffer())}finally{try{c.close()}catch(e){}}
 const SR=buf.sampleRate,len=Math.min(buf.length,SR*MAXSEC),x=new Float32Array(len),nc=buf.numberOfChannels;for(let k=0;k<nc;k++){const d=buf.getChannelData(k);for(let i=0;i<len;i++)x[i]+=d[i]/nc}
 // spektrum 24 pásem, 12 fps
 const N=2048,hop=Math.floor(SR/12),nf=Math.max(1,Math.floor((len-N)/hop)),NB=24,eq=new Uint8Array(nf*NB),fr=SR/N,edges=[];for(let i=0;i<=NB;i++)edges.push(50*Math.pow(10000/50,i/NB));
 const idx=[];for(let b=0;b<NB;b++){const a=Math.max(1,Math.round(edges[b]/fr)),e=Math.max(a+1,Math.round(edges[b+1]/fr));idx.push([a,e])}
 const win=new Float32Array(N);for(let i=0;i<N;i++)win[i]=.5-.5*Math.cos(2*Math.PI*i/(N-1));const re=new Float32Array(N),im=new Float32Array(N),M=new Float32Array(nf*NB);let all=[];
 for(let k=0;k<nf;k++){for(let i=0;i<N;i++){re[i]=x[k*hop+i]*win[i];im[i]=0}fft(re,im);for(let b=0;b<NB;b++){let s=0;const[a,e]=idx[b];for(let j=a;j<e;j++)s+=Math.hypot(re[j],im[j]);M[k*NB+b]=20*Math.log10(s/(e-a)+1e-6)}if(k%80===0){prog&&prog(k/nf*.7);await new Promise(r=>setTimeout(r))}}
 const sorted=Float32Array.from(M).sort(),hi=sorted[Math.floor(sorted.length*.99)],lo=hi-55;for(let i=0;i<M.length;i++)eq[i]=Math.round(255*Math.pow(Math.max(0,Math.min(1,(M[i]-lo)/(hi-lo))),1.3));
 // BPM z basového toku (N=1024, hop 512)
 const N2=1024,h2=512,n2=Math.floor((len-N2)/h2),fl=new Float32Array(n2),re2=new Float32Array(N2),im2=new Float32Array(N2),w2=new Float32Array(N2),f2=SR/N2;for(let i=0;i<N2;i++)w2[i]=.5-.5*Math.cos(2*Math.PI*i/(N2-1));
 const a2=Math.max(1,Math.round(40/f2)),b2=Math.round(250/f2);let pv=0;for(let k=0;k<n2;k++){for(let i=0;i<N2;i++){re2[i]=x[k*h2+i]*w2[i];im2[i]=0}fft(re2,im2);let s=0;for(let j=a2;j<b2;j++)s+=Math.hypot(re2[j],im2[j]);fl[k]=Math.max(0,s-pv);pv=s;if(k%400===0){prog&&prog(.7+k/n2*.3);await new Promise(r=>setTimeout(r))}}
 const fps=SR/h2;let best=0,bl=0;const lmin=Math.floor(fps*60/200),lmax=Math.ceil(fps*60/60);for(let l=lmin;l<=lmax;l++){let s=0;for(let i=0;i+l<n2;i++)s+=fl[i]*fl[i+l];s/= (n2-l);const bpm=60*fps/l,w=Math.exp(-Math.pow(Math.log2(bpm/120),2)/2);s*=w;if(s>best){best=s;bl=l}}
 let bpm=bl?60*fps/bl:0;while(bpm&&bpm<75)bpm*=2;while(bpm>170)bpm/=2;
 return{dur:len/SR,eq,bpm:Math.round(bpm)}}
const fmt=s=>{s=Math.max(0,Math.round(s||0));return Math.floor(s/60)+':'+String(s%60).padStart(2,'0')};
const clean=n=>n.replace(/\.[a-z0-9]{2,5}$/i,'').replace(/[_]+/g,' ').replace(/\s+/g,' ').trim();
function rec2tr(r,i){const f=URL.createObjectURL(r.blob);MYEQ[f]=r.eq;return{f,t:r.title,d:r.dur,n:100000+r.id,s:MYST,my:1,id:r.id,bpm:r.bpm}}
async function loadAll(){try{const all=(await tx('readonly',s=>s.getAll()))||[];all.sort((a,b)=>a.id-b.id);for(const t of MY)try{URL.revokeObjectURL(t.f)}catch(e){}MY.length=0;for(const r of all){nid=Math.max(nid,r.id);MY.push(rec2tr(r))}}catch(e){}render()}
const sec=document.createElement('section');sec.id='myS';sec.className='st';sec.style.setProperty('--c',MYST.c);sec.style.margin='0 0 16px';
const grid=document.getElementById('grid');grid.parentNode.insertBefore(sec,grid);
const inp=document.createElement('input');inp.type='file';inp.accept='audio/*,.mp3,.m4a,.aac,.wav,.ogg,.flac,.opus';inp.multiple=true;inp.style.display='none';document.body.appendChild(inp);
function render(msg){sec.innerHTML=`<div class="hd"><div class="ic">${MYST.i}</div><div><h2>${MYST.n}</h2><p>${MYST.d}</p></div></div><div class="tools"><button id="myAdd">➕ Přidat soubory</button>${MY.length?'<button id="myPl">▶ Pustit</button>':''}</div>${msg?`<div id="myMsg" style="padding:8px 16px;color:#ffcc1a">${msg}</div>`:''}`+(MY.length?MY.map((t,i)=>`<div class="tr" data-n="${t.n}" data-i="${i}"><button class="pl" aria-label="Přehrát">▶</button><div class="tt"><b>${t.t.replace(/</g,'&lt;')}</b><small>${t.bpm?t.bpm+' BPM':'BPM ?'} • lokálně</small></div><span class="du">${fmt(t.d)}</span><button class="of" data-del="${t.id}" aria-label="Smazat" title="Smazat">🗑</button></div>`).join(''):'<p style="padding:6px 16px 16px;color:var(--mut);margin:0">Přidej vlastní MP3, M4A, WAV, OGG… Soubory zůstanou jen v tvém telefonu nebo počítači (nikam se nenahrávají). Aplikace sama zjistí BPM a nakreslí equalizer podle tvé hudby.</p>')}
async function addFiles(files){const list=[...files].filter(f=>/^audio\//.test(f.type)||/\.(mp3|m4a|aac|wav|ogg|opus|flac)$/i.test(f.name));if(!list.length){render('Vyber zvukový soubor (MP3, M4A, WAV, OGG…).');return}
 for(let k=0;k<list.length;k++){const f=list[k],pre=`(${k+1}/${list.length}) ${clean(f.name)}`;if(f.size>MAXMB*1048576){render(`Soubor „${clean(f.name)}“ je větší než ${MAXMB} MB.`);continue}
  render(`Analyzuji ${pre} …`);try{const a=await analyze(f,p=>{const m=document.getElementById('myMsg');if(m)m.textContent=`Analyzuji ${pre} … ${Math.round(p*100)} %`});const r={id:++nid,title:clean(f.name),blob:f,dur:a.dur,eq:a.eq,bpm:a.bpm,ts:Date.now()};await tx('readwrite',s=>s.put(r));MY.push(rec2tr(r))}catch(e){render(`Soubor „${clean(f.name)}“ se nepodařilo přečíst.`);await new Promise(r=>setTimeout(r,1500))}}
 render();if(navigator.storage&&navigator.storage.persist)try{navigator.storage.persist()}catch(e){}}
inp.onchange=()=>{addFiles(inp.files);inp.value=''};
sec.addEventListener('click',async e=>{if(e.target.closest('#myAdd')){inp.click();return}if(e.target.closest('#myPl')){play(MY,0);return}
 const d=e.target.closest('[data-del]');if(d){if(!confirm('Smazat tuto skladbu ze zařízení?'))return;const id=+d.dataset.del;const cur=Q[qi];if(cur&&cur.id===id&&cur.my){A.pause()}await tx('readwrite',s=>s.delete(id));await loadAll();return}
 const pl=e.target.closest('.pl');if(pl){const i=+pl.closest('.tr').dataset.i,t=MY[i];if(Q[qi]===t){A.paused?A.play():A.pause()}else play(MY,i)}});
const _el=eqLoad;eqLoad=function(f){if(MYEQ[f]){EQK=f;EQD=MYEQ[f];return}return _el(f)};
const cta=document.querySelector('.cta');if(cta){const b=document.createElement('button');b.className='b d';b.innerHTML='<span>📁 MOJE HUDBA</span>';b.onclick=()=>{sec.scrollIntoView({behavior:'smooth',block:'start'})};cta.insertBefore(b,document.getElementById('goG')||null)}
loadAll()})();
