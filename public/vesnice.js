/* Vesnice a úzké lesní silnice mezi Ústím a Děčínem (map/villages.js z tools/villages/build.py).
   init() doplní silnice a domy do mapy ještě před startem hry, tiles() pak les, pole a vozovku. ?vesnice=0 = bez nich. */
const VIL={on:false,
 init(u){const V=window.VILLAGES;if(!V||this.on||/[?&]vesnice=0/.test(location.search))return;const E=u.edges;
  for(const[i,w]of V.n){const e=E[i];e[3]=w;e[5]=0;e[6]=1}
  /* nová silnice se napojuje uprostřed staré: starou rozdělit */
  for(const[i,S]of V.s){const e=E[i],P=e[2],end=e[1];let k0=0,a=e[0];S.concat([[P.length-1,end]]).forEach(([k,n],q)=>{const s=e.slice();s[0]=a;s[1]=n;s[2]=P.slice(k0,k+1);if(q)E.push(s);else E[i]=s;a=n;k0=k})}
  for(const e of V.e){e[6]=e[3]<1.6?1:0;E.push(e)}
  for(const p of V.p)u.places.push(p);if(window.BLOCKS)for(const b of V.b)BLOCKS.push(this.un(b));this.on=true},
 /* rozbalení úsporného zápisu bloku na stejný tvar, jaký má map/blocks.js */
 un(b){const D=(a,x,y)=>{const o=a.slice();for(let i=0;i<o.length;i+=2){x=o[i]+=x;y=o[i+1]+=y}return o},g=D(b[1],0,0),X=g[0],Y=g[1],Q=b[2],t=[];for(let i=2;i<Q.length;i+=3)t.push([Q[0]+Q[i],Q[1]+Q[i+1],Q[i+2]]);
  return{n:b[0],d:'vesnice',g,t,h:b[3].map(q=>{const p=D(q[0],X,Y),n=p.length,e=[];if(typeof q[3]==='string')for(let i=0;i<n;i+=2)e.push([p[i],p[i+1],p[(i+2)%n],p[(i+3)%n],q[3][i/2],0]);else for(let i=0;i<q[3].length;i+=5){const E=q[3],x=E[i]+X,y=E[i+1]+Y,k=E[i+4];e.push([x,y,x+E[i+2],y+E[i+3],k[0],k[0]==='p'?+k.slice(1):0])}
   let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;for(let i=0;i<n;i+=2){x0=Math.min(x0,p[i]);x1=Math.max(x1,p[i]);y0=Math.min(y0,p[i+1]);y1=Math.max(y1,p[i+1])}
   const h=Object.assign({x:x0-1,y:y0-1,w:x1-x0+2,h:y1-y0+2,H:q[1],lv:q[2],p,e},q[6]);
   if(q[4].length)h.r=q[4].map(([c,z,nn])=>{const k=D(c,p[0],p[1]),o=[];for(let i=0;i<z.length;i++)o.push(k[2*i],k[2*i+1],z[i]/2);return[o,nn?[nn[0]/100,nn[1]/100]:null]});
   if(q[5].length)h.g=q[5].map(a=>{const f=e[a[0]],L=Math.hypot(f[2]-f[0],f[3]-f[1]),l=[];for(let i=1;i<a.length;i+=2)l.push([a[i]<0?L:a[i],a[i+1]/2]);return[f[0],f[1],f[2],f[3],l]});return h})}},
 tiles(t){if(!this.on)return;const R=VILLAGES.t;let k=0;for(let i=0;i<R.length;i+=3){k+=R[i];t.fill(R[i+2],k,k+R[i+1])}}};
window.VIL=VIL;
/* mise na vesnických silnicích */
VIL.missions=function(L,P,C){if(!this.on||L.some(l=>l.id==='rallye1'))return;const k=(id,t,art,cap,who,say,end)=>{C[id]={title:t,panels:[{art,cap,bubs:[{w:who,t:say,x:4,y:24}],who:[who,null]},{art:'racestart',cap2:end}]}};
 const at=L.findIndex(l=>l.rap),add=[
  {id:'rallye1',req:'zavod',name:'Rallye přes vesnice',sub:'Velké Chvojno → Mnichov → Lipová • 5 aut',type:'race',reward:{resp:160,cash:70000},dark:.74,rain:false,story:'Úzké silnice mezi loukama a lesem. Dvě auta se tam sotva vejdou vedle sebe.'},
  {id:'rallye2',req:'rallye1',name:'Lesní rallye',sub:'Lipová → Slavošov → Český Bukov • 5 aut',type:'race',reward:{resp:200,cash:90000},dark:.78,rain:true,story:'Déšť, les a samá zatáčka. Tady vyhrává ten, kdo umí smyk.'},
  {id:'posta',req:'rallye1',name:'Pošta přes kopce',sub:'Martiněves → Sněžník • na čas',type:'chase',cops:0,time:215,reward:{resp:150,cash:65000},dark:.76,rain:false,story:'Pošťákovi chcípla dodávka. Balík musí být na Sněžníku, než zavřou hospodu.',win:'Balík je na místě a hospoda ještě svítí.'}];
 L.splice(at<0?L.length:at,0,...add);P.rallye1=['Velké Chvojno','Luční Chvojno','Mnichov','Lipová'];P.rallye2=['Lipová','Český Bukov'];P.posta=['Martiněves','Sněžník'];
 k('rallye1','Rallye přes vesnice','m_chuderov','Velké Chvojno. Tady končí město.','lucie','Úzký silnice, žádný svodidla. Tohle je moje.','Vyhraj rallye!');
 k('rallye2','Lesní rallye','m_techlovice','Mokrý asfalt mezi stromama.','lucie','V zatáčkách ruční brzda, jinak skončíš v lese.','Vyhraj rallye!');
 k('posta','Pošta přes kopce','m_hostice','Martiněves. Balík na sedačce, hodinky na ruce.','lucie','Na Sněžník je to do kopce. Tak šlápni na to.','Doruč balík včas!')};
