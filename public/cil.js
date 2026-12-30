/* Cíl žluté čáry: velká cedule nad cílem (název + zbývající km), světelný sloup a křížek na zrušení */
const CIL={k:'',
 tex(n,d){const c=this.cv||(this.cv=document.createElement('canvas'));c.width=640;c.height=200;const x=c.getContext('2d');x.clearRect(0,0,640,200);let f=50;x.font='700 '+f+'px Oswald,Arial';while(x.measureText(n).width>560&&f>24){f-=3;x.font='700 '+f+'px Oswald,Arial'}
  const w=Math.max(x.measureText(n).width,200)+60,l=(640-w)/2;x.fillStyle='rgba(12,14,22,.86)';x.beginPath();x.roundRect(l,6,w,150,22);x.fill();x.beginPath();x.moveTo(296,155);x.lineTo(344,155);x.lineTo(320,192);x.fill();x.lineWidth=6;x.strokeStyle='#ffcc1a';x.beginPath();x.roundRect(l+3,9,w-6,144,20);x.stroke();
  x.textAlign='center';x.fillStyle='#fff';x.fillText(n,320,70);x.fillStyle='#ffcc1a';x.font='700 54px Oswald,Arial';x.fillText('🏁 '+d,320,134);return c},
 off(){if(this.g)this.g.visible=false;this.k=''},
 tick(w,p,tg,P){const R=typeof R3!=='undefined'&&R3.ok?R3:null;if(!R||G.mode!=='roam'||G.zombie||!window.THREE){this.off();return}
  if(!this.g){const T3=THREE,g=this.g=new T3.Group();const t=this.t=new T3.CanvasTexture(this.tex('…',''));t.colorSpace=T3.SRGBColorSpace;t.generateMipmaps=false;t.minFilter=T3.LinearFilter;const s=this.s=new T3.Sprite(new T3.SpriteMaterial({map:t,transparent:true,depthTest:false,depthWrite:false,fog:false,sizeAttenuation:false,toneMapped:false}));s.center.set(.5,.04);s.renderOrder=60;g.add(s);
   const b=this.b=new T3.Mesh(new T3.CylinderGeometry(9,9,1,16,1,true),new T3.MeshBasicMaterial({color:0xffcc1a,transparent:true,opacity:.28,blending:T3.AdditiveBlending,depthWrite:false,side:T3.DoubleSide,fog:false}));b.position.y=.5;g.add(b);R.scene.add(g)}
  let L=0;if(P&&P.length>1){L=Math.hypot(P[0].x-p.x,P[0].y-p.y);for(let i=1;i<P.length;i++)L+=Math.hypot(P[i].x-P[i-1].x,P[i].y-P[i-1].y)}else L=Math.hypot(tg.x-p.x,tg.y-p.y);
  const m=L*DU,d=m<1000?Math.max(10,Math.round(m/10)*10)+' m':(m/1000).toFixed(1)+' km',n=String(tg.name||'Cíl'),k=n+d;this.d=d;if(k!==this.k){this.k=k;this.tex(n,d);this.t.needsUpdate=true}
  const dist=Math.hypot(tg.x-p.x,tg.y-p.y),hh=Math.min(420,90+dist*.16),top=R.camMode==='top';this.g.visible=true;this.g.position.set(tg.x,0,tg.y);this.b.scale.y=hh;this.b.position.y=hh/2;this.s.position.y=hh;const z=innerHeight>innerWidth?.24:.17;this.s.scale.set(z*3.2*.62,z*.62,1);this.s.visible=dist>110;this.s.material.opacity=top?.95:Math.min(1,(dist-90)/160)}};
window.CIL=CIL;
