const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const ROOT='/home/user/gta_2_racing/public',TOOLS='/home/user/gta_2_racing/tools';
const MT={'.html':'text/html','.js':'text/javascript','.json':'application/json','.glb':'model/gltf-binary','.wasm':'application/wasm'};
const cars=JSON.parse(process.argv[2]);
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader']});const ctx=await b.newContext({viewport:{width:1200,height:850}});
await ctx.route('http://game.local/**',r=>{let u=new URL(r.request().url()).pathname;let f=u==='/blueprint.html'?path.join(TOOLS,'blueprint.html'):path.join(ROOT,decodeURIComponent(u));if(!fs.existsSync(f))return r.fulfill({status:404,body:''});r.fulfill({status:200,body:fs.readFileSync(f),headers:{'content-type':MT[path.extname(f)]||'application/octet-stream'}})});
for(const c of cars){const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));
 await pg.goto(`http://game.local/blueprint.html?id=${c.id}&len=${c.len}&wid=${c.wid}&hgt=${c.hgt}&wb=${c.wb}&t=${encodeURIComponent(c.t)}${c.solo?"&solo="+c.solo:""}${c.col?"&col="+c.col:""}`);
 await pg.waitForFunction(()=>window.__done||0,null,{timeout:60000}).catch(()=>{});
 const r=await pg.evaluate(()=>window.__png?{png:window.__png,info:window.__info}:null);
 if(r){fs.writeFileSync(process.argv[3]+"/"+c.id+(c.solo?"_"+c.solo:"")+(c.col?"_col_"+c.col:"")+".png",Buffer.from(r.png.split(',')[1],'base64'));console.log(c.id,JSON.stringify(r.info))}else console.log(c.id,'FAIL',errs);await pg.close()}
await b.close()})();
