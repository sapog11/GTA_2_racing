const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();for(const id of process.argv.slice(2)){const j=JSON.parse(fs.readFileSync(id+'_parts.json'));
const pg=await b.newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));
await pg.addInitScript(P=>{window.__CARPARTS=P},j.parts);
await pg.goto('file:///home/user/gta_2_racing/tools/parts.html');await pg.waitForFunction(()=>window.__done,null,{timeout:30000}).catch(()=>{});
const r=await pg.evaluate(()=>window.__png||null);const dir='/home/user/gta_2_racing/design/blueprints/'+id+'_parts/';fs.mkdirSync(dir,{recursive:true});
if(r)for(const p of r)fs.writeFileSync(dir+p.id+'.png',Buffer.from(p.png.split(',')[1],'base64'));
fs.writeFileSync(dir+'spec.json',JSON.stringify(await pg.evaluate(()=>window.__spec)));console.log(id,errs,r&&r.length);await pg.close()}await b.close()})();
