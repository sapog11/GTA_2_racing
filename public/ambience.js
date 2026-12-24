// Městská zvuková kulisa: šum města, řeka, listí, ptáci ve dne, cvrčci v noci, zvonek tramvaje, vzdálená siréna.
// Vše syntetizované (WebAudio), žádné soubory. Hlasitost závisí na okolí hráče (budovy / zeleň / voda), denní době a dešti.
const AMB={g:null,hum:null,wat:null,leaf:null,tN:2,tB:3,cnt:{},ok:false,lv:{hum:0,wat:0,leaf:0},
init(){const c=Snd.ctx;if(!c||this.ok)return;this.ok=true;
 const mk=(type,f,q)=>{const s=c.createBufferSource();s.buffer=Snd.noise;s.loop=true;const fl=c.createBiquadFilter();fl.type=type;fl.frequency.value=f;fl.Q.value=q||.5;const g=c.createGain();g.gain.value=0;s.connect(fl);fl.connect(g);g.connect(Snd.sfx);s.start();return{g,fl}};
 this.hum=mk('lowpass',260,.6);this.wat=mk('bandpass',700,.5);this.leaf=mk('bandpass',1600,.8)},
scan(w,p){let b=0,gr=0,wt=0,rd=0,n=0;const tx=Math.floor(p.x/T),ty=Math.floor(p.y/T);for(let j=-6;j<=6;j+=3)for(let i=-6;i<=6;i+=3){const t=tileAt(tx+i,ty+j);n++;if(t===BUILD)b++;else if(t===GRASS||t===FOREST)gr++;else if(t===WATER)wt++;else if(t===ROAD||t===PLAZA)rd++}
 return{b:b/n,gr:gr/n,wt:wt/n,rd:rd/n}},
chirp(f0,f1,d,v,t0){const c=Snd.ctx,o=c.createOscillator(),g=c.createGain();o.type='sine';o.frequency.setValueAtTime(f0,t0);o.frequency.exponentialRampToValueAtTime(f1,t0+d);g.gain.setValueAtTime(0,t0);g.gain.linearRampToValueAtTime(v,t0+d*.2);g.gain.exponentialRampToValueAtTime(.0001,t0+d);o.connect(g);g.connect(Snd.sfx);o.start(t0);o.stop(t0+d+.05)},
bird(){const c=Snd.ctx,t=c.currentTime,b=rr(2400,3800),n=Math.floor(rr(2,5));for(let i=0;i<n;i++)this.chirp(b*rr(.9,1.1),b*rr(1.15,1.5),rr(.06,.12),.012,t+i*rr(.11,.17))},
cricket(){const c=Snd.ctx,t=c.currentTime;for(let i=0;i<6;i++)this.chirp(4300,4200,.035,.006,t+i*.06)},
tram(){const c=Snd.ctx,t=c.currentTime;for(let i=0;i<2;i++){this.chirp(1320,1300,.35,.02,t+i*.3);this.chirp(1980,1960,.3,.008,t+i*.3)}},
bell(){const c=Snd.ctx,t=c.currentTime;for(let i=0;i<3;i++){this.chirp(520,515,1.6,.016,t+i*1.1);this.chirp(1040,1030,1.1,.006,t+i*1.1)}},
farSiren(){const c=Snd.ctx,t=c.currentTime;for(let i=0;i<6;i++)this.chirp(i%2?700:520,i%2?700:520,.42,.004,t+i*.42)},
on(w){return typeof Snd!=='undefined'&&Snd.ctx&&G.mode==='roam'&&!G.zombie&&!G.vs&&SAVE.ambience!==false&&w&&w.player},
update(w,dt){if(!this.on(w)){if(this.ok){const t=Snd.ctx.currentTime;for(const k of['hum','wat','leaf'])this[k].g.gain.setTargetAtTime(0,t,.5)}return}
 this.init();const p=w.player,c=Snd.ctx,t=c.currentTime,s=this.scan(w,p),night=!!w.night,rain=!!w.rain;
 const mask=1-Math.min(.6,Math.hypot(p.vx||0,p.vy||0)/700);
 const day=night?.55:1;
 this.hum.g.gain.setTargetAtTime((.012+.05*(s.b+s.rd))*day*mask,t,.8);this.hum.fl.frequency.setTargetAtTime(200+260*s.rd,t,1);
 this.wat.g.gain.setTargetAtTime(Math.min(1,s.wt*3)*.035*mask,t,.8);
 this.leaf.g.gain.setTargetAtTime(Math.min(1,s.gr*1.8)*(rain?.01:.022)*mask,t,.8);
 this.tN-=dt;if(this.tN<=0){this.tN=rr(2.5,6);if(!rain){if(!night&&s.gr>.25){if(SAVE.ambBirds===true)this.bird()}else if(night&&s.gr>.2&&!(typeof ADV!=='undefined'&&ADV.act()))this.cricket()}}
 this.tB-=dt;if(this.tB<=0){this.tB=rr(25,60);const r=R();if(s.b+s.rd>.5){if(r<.35&&!night)this.tram();else if(r<.5)this.bell();else if(r<.62)this.farSiren()}}}};
