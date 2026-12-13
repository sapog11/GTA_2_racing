const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const pg=await b.newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));
await pg.goto('file:///home/user/gta_2_racing/tools/parts.html');await pg.waitForFunction(()=>window.__done,null,{timeout:30000}).catch(()=>{});
const r=await pg.evaluate(()=>window.__png||null);fs.writeFileSync('spec.json',JSON.stringify(await pg.evaluate(()=>window.__spec)));console.log(errs);if(r)for(const p of r)fs.writeFileSync('/home/user/gta_2_racing/design/blueprints/golfik_parts/'+p.id+'.png',Buffer.from(p.png.split(',')[1],'base64'));await b.close()})();
