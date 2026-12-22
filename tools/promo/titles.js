// Comic title cards (transparent PNG) for the promo. node titles.js <outdir>
const {chromium}=require('playwright');
const out=process.argv[2]||'.';
const T=[['t1','NOC. DÉŠŤ. ÚSTÍ.'],['t2','POLICIE ZA TEBOU!'],['t3','AUTA • LETADLA • NITRO!'],['w1','HONIČKY!'],['w2','MISE!'],['w3','ONLINE!'],['w4','LETADLA!'],['w5','NITRO!'],['t4','JEDNO MĚSTO.'],['t5','ŽÁDNÁ PRAVIDLA.'],['end','HRAJ ZDARMA'],['url','GOOGLE PLAY • APP STORE • ANDELYUSTI.CZ']];
(async()=>{const b=await chromium.launch();
for(const [mode,W,H,fs] of [['l',1280,720,104],['v',720,1280,84]]){
 const p=await b.newPage({viewport:{width:W,height:H}});
 for(const [id,txt] of T){
  const f=id==='url'?fs*.42:id==='end'?fs*.85:/^w/.test(id)?fs*1.25:fs;
  await p.setContent(`<html><head><link href="https://fonts.googleapis.com/css2?family=Bangers&display=swap" rel="stylesheet"><style>html,body{margin:0;background:transparent}body{width:${W}px;height:${H}px;display:flex;align-items:${id==='url'?'flex-end':id==='end'?'flex-start':'center'};justify-content:center;padding-bottom:${id==='url'?H*.06:0}px;padding-top:${id==='end'?H*.1:0}px;box-sizing:border-box}
  .b{font:400 ${f}px/1 Bangers,Impact,sans-serif;letter-spacing:3px;text-align:center;max-width:${W*.92}px;color:#ffcc1a;transform:skew(-8deg) rotate(-3deg);-webkit-text-stroke:${f*.07}px #000;paint-order:stroke fill;text-shadow:${f*.06}px ${f*.06}px 0 #ff2e6e,${f*.12}px ${f*.12}px 0 #000}</style></head><body><div class="b">${txt}</div></body></html>`);
  await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
  await p.screenshot({path:`${out}/${id}_${mode}.png`,omitBackground:true});
 }}
await b.close()})();
