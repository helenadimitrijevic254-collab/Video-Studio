const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const plan=JSON.parse(fs.readFileSync('out/plan.json'));const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1280,height:720}});fs.mkdirSync('out/vorschau',{recursive:true});
for(const s of plan){await p.goto('file://'+process.cwd()+`/out/szenen/s${String(s.n).padStart(2,'0')}.html`);await p.evaluate(()=>document.fonts.ready);
 await p.evaluate(t=>setT(t),s.len-0.8);
 const over=await p.evaluate(()=>{const m=document.querySelector('.merkslot').getBoundingClientRect();const els=[...document.querySelectorAll('.inhalt .anim')];let mx=0;for(const e of els){mx=Math.max(mx,e.getBoundingClientRect().bottom)};return {inhaltBottom:Math.round(mx),merkeTop:Math.round(m.top+ (document.querySelector('.merke')?0:999)), merkeH:Math.round(m.height)}});
 console.log(s.n,JSON.stringify(over));
 await p.screenshot({path:`out/vorschau/s${String(s.n).padStart(2,'0')}.png`});}
await b.close();})();
