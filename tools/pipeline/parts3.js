const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const id=process.argv[2];const P=JSON.parse(fs.readFileSync(process.argv[3]));const b=await chromium.launch();const pg=await b.newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));
await pg.addInitScript(P=>{window.__CARPARTS=P},P);await pg.goto('file:///home/user/gta_2_racing/tools/parts.html');await pg.waitForFunction(()=>window.__done,null,{timeout:30000}).catch(()=>{});
const r=await pg.evaluate(()=>window.__png||null);const dir='/home/user/gta_2_racing/design/blueprints/'+id+'_parts/';
if(r)for(const p of r)fs.writeFileSync(dir+p.id+'.png',Buffer.from(p.png.split(',')[1],'base64'));console.log(id,errs,r&&r.length);await b.close()})();
