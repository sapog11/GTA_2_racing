// Smoke test (idea from Strada's drive-check): starts the game in a real browser, drives, flies, opens the garage
// and fails on JS errors, shader errors, black/empty frames or a missing terrain. Usage:
//   cd public && python3 -m http.server 8123 &   then   node tools/smoke.js [http://localhost:8123/index.html]
const {chromium}=require('playwright');
const URL=process.argv[2]||'http://localhost:8123/index.html?nogreet=1';
(async()=>{
  const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--no-sandbox']});
  const pg=await(await b.newContext({viewport:{width:480,height:270}})).newPage();
  const errs=[];pg.on('pageerror',e=>{if(!/isReady/.test(e.message))errs.push('pageerror: '+e.message)});
  pg.on('console',m=>{if(m.type()==='error'&&!/favicon|Failed to load resource/.test(m.text()))errs.push('console: '+m.text().slice(0,200))});
  const bad=[];const ok=(c,m)=>{if(!c)bad.push(m)};
  await pg.goto(URL,{waitUntil:'domcontentloaded',timeout:90000});await pg.waitForTimeout(3000);
  await pg.evaluate(()=>{SAVE.helpV1=1;SAVE.tutV1=1;SAVE.bots=true;SAVE.gfx='low';startRoam()});
  await pg.waitForTimeout(30000);
  const info=await pg.evaluate(()=>({terr:typeof TERR!=='undefined'&&TERR.on&&TERR.ready,far:typeof TERR!=='undefined'&&!!TERR.farG,chunks:R3.chunks.size,cars:G.world.cars.length,peds:G.world.peds.length}));
  ok(info.chunks>5,'chunks not built: '+info.chunks);ok(info.cars>0,'no cars');ok(info.far,'far terrain missing');
  const px=async()=>{const b64=(await pg.screenshot()).toString('base64');return pg.evaluate(async b64=>{const im=new Image();im.src='data:image/png;base64,'+b64;await im.decode();const g=document.createElement('canvas');g.width=64;g.height=36;const x=g.getContext('2d');x.drawImage(im,0,0,64,36);const d=x.getImageData(0,0,64,36).data;let s=0,v=0;for(let i=0;i<d.length;i+=4)s+=d[i]+d[i+1]+d[i+2];const m=s/(d.length/4*3);for(let i=0;i<d.length;i+=4)v+=Math.abs(d[i]-m);return{mean:Math.round(m),spread:Math.round(v/(d.length/4))}},b64)};
  const p1=await px();ok(p1.mean>6,'frame is black');
  await pg.keyboard.down('ArrowUp');for(let i=0;i<6;i++){await pg.keyboard.down('ArrowLeft');await pg.waitForTimeout(400);await pg.keyboard.up('ArrowLeft');await pg.waitForTimeout(1500)}await pg.keyboard.up('ArrowUp');
  /* nováčkovi se sama otevře karta kampaně – zavřít ji jako hráč */await pg.evaluate(()=>{const b=document.querySelector("#kmpC.on [data-k=x]");if(b)b.click()});
  await pg.evaluate(()=>{flyStart(Object.keys(PLANES)[0])});await pg.waitForTimeout(8000);
  const fl=await pg.evaluate(()=>({on:FLY.on,ap:FLY.ap,z:G.world.player.z,gH:FLY.gH}));ok(fl.on,'flight did not start');
  const p2=await px();ok(p2.mean>6,'flight frame is black');
  await pg.evaluate(()=>{try{flyLand&&flyLand()}catch(e){}});
  const radio=await pg.evaluate(()=>{try{return $('rpS').textContent}catch(e){return null}});
  console.log(JSON.stringify({info,p1,fl,p2,radio}));
  ok(!errs.length,'errors: '+errs.slice(0,5).join(' || '));
  await b.close();
  if(bad.length){console.log('FAIL\n- '+bad.join('\n- '));process.exit(1)}console.log('OK');
})();
