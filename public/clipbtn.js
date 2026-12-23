// Tlačítko „Klip“ v přehrávači: komiksový klip aktuální stanice se přehraje v okně (hudba hraje dál z přehrávače).
(()=>{const CL=['rock','disco','chem174','jungle','oldschool','phonk','lofi','techno'];
const css=document.createElement('style');css.textContent='#clpM{position:fixed;inset:0;z-index:120;background:#000c;display:none;align-items:center;justify-content:center}#clpM.on{display:flex}#clpM .bx{position:relative;height:min(86vh,720px);aspect-ratio:9/16;max-width:94vw;border:4px solid #000;border-radius:14px;box-shadow:8px 10px 0 #000b,0 0 40px var(--c,#ffcc00);overflow:hidden;background:#000}#clpM video{width:100%;height:100%;object-fit:cover;display:block}#clpM .x{position:absolute;right:8px;top:8px;width:38px;height:38px;border-radius:19px;background:#000a;color:#fff;font-size:20px}';document.head.appendChild(css);
const m=document.createElement('div');m.id='clpM';m.innerHTML='<div class="bx"><video playsinline muted loop></video><button class="x" aria-label="Zavřít">✕</button></div>';document.body.appendChild(m);
const v=m.querySelector('video');
function close(){m.classList.remove('on');v.pause();v.removeAttribute('src');v.load()}
m.addEventListener('click',e=>{if(e.target===m||e.target.classList.contains('x'))close()});
document.addEventListener('keydown',e=>{if(e.key==='Escape')close()});
function open(){const t=Q[qi];const k=t&&t.s&&t.s.k;const kk=CL.includes(k)?k:CL[Math.floor(Math.random()*CL.length)];m.querySelector('.bx').style.setProperty('--c',(t&&t.s&&t.s.c)||'#ffcc00');v.src='clips/'+kk+'.mp4?v=3';v.play().catch(()=>{});m.classList.add('on');try{rEv('radio_clip',{station:k||''})}catch(e){}}
function add(){const w=document.querySelector('#wa .wc');if(!w||document.getElementById('waClp'))return;const b=document.createElement('button');b.id='waClp';b.setAttribute('aria-label','Klip');b.title='Klip';b.textContent='🎬';b.onclick=open;w.appendChild(b)}
add();setInterval(add,1500);
})();
