// Novoroční vzhled stránky /radio (do 13. 1.): sníh, girlanda a sněhová čepice na přehrávači. ?advent=0 vypne, ?advent=1 vynutí.
(()=>{const d=new Date(),m=d.getMonth(),dd=d.getDate(),q=location.search;let on=m===11||(m===0&&dd<=13);if(/[?&]advent=0/.test(q))on=false;if(/[?&]advent=1/.test(q))on=true;if(!on)return;
document.body.classList.add('xmas');
const c=document.createElement('canvas');c.id='snowC';c.style.cssText='position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:70';document.body.appendChild(c);const x=c.getContext('2d');let W=0,H=0,dpr=Math.min(2,window.devicePixelRatio||1);
const rs=()=>{W=innerWidth;H=innerHeight;c.width=W*dpr;c.height=H*dpr;x.setTransform(dpr,0,0,dpr,0,0)};rs();addEventListener('resize',rs);
const N=innerWidth<600?55:90,F=[];for(let i=0;i<N;i++)F.push({x:Math.random()*W,y:Math.random()*H,r:1+Math.random()*2.6,v:18+Math.random()*34,w:Math.random()*6.28,s:.4+Math.random()*.9});
let last=performance.now();(function loop(t){const dt=Math.min(.05,(t-last)/1000);last=t;x.clearRect(0,0,W,H);x.fillStyle='rgba(255,255,255,.85)';for(const f of F){f.y+=f.v*dt;f.w+=dt*f.s;f.x+=Math.sin(f.w)*14*dt;if(f.y>H+4){f.y=-4;f.x=Math.random()*W}if(f.x<-4)f.x=W+4;if(f.x>W+4)f.x=-4;x.beginPath();x.arc(f.x,f.y,f.r,0,6.283);x.fill()}requestAnimationFrame(loop)})(last);
})();
