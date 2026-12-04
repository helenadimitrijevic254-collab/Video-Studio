const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const [dir,out]=process.argv.slice(2);
const subs=new Proxy({"01_oma_warnt":["GEH NIE AUF DEN","<r>DACHBODEN.</r>"],"02_handy_oma":["AUF DEM DISPLAY:","<y>OMA</y>"],"03_sie_geht_ran":["HAST DU IHN","<r>AUFGEMACHT?</r>"],"04_geister_oma":["WANN DU ENDLICH","<y>KOMMST.</y>"],"05_klappe_offen":["DIE KLAPPE STEHT","<r>OFFEN.</r>"],"06_haus_nacht":["",""],"07_grab":["",""],"08_oma_nah":["",""],"09_decke_knarrt":["",""]},{get:(o,k)=>o[k]||["",""]});
const clocks=new Proxy({"01_oma_warnt":"03:03:12","02_handy_oma":"03:03:19","03_sie_geht_ran":"03:03:24","04_geister_oma":"03:03:31","05_klappe_offen":"03:03:40","06_haus_nacht":"03:03:00","07_grab":"03:03:00","08_oma_nah":"03:03:00","09_decke_knarrt":"03:03:00"},{get:(o,k)=>o[k]||"03:03:00"});
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
fs.mkdirSync(out,{recursive:true});
for(const f of fs.readdirSync(dir).filter(f=>f.endsWith('.svg')).sort()){const n=f.replace('.svg','');
const svg=fs.readFileSync(path.join(dir,f),'utf8');
const t=subs[n].map(l=>l.replace(/<r>(.*?)<\/r>/,'<span class=r>$1</span>').replace(/<y>(.*?)<\/y>/,'<span class=y>$1</span>')).join('<br>');
await p.setContent(`<html><head><link href="https://fonts.googleapis.com/css2?family=Montserrat:ital,wght@0,600;0,700;0,900;1,900&display=swap" rel=stylesheet><style>
body{margin:0;width:1080px;height:1920px;overflow:hidden;background:#000;position:relative;font-family:Montserrat}
svg{position:absolute;inset:0}
.grain{position:absolute;inset:0;opacity:.13;mix-blend-mode:overlay;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence baseFrequency='.9' numOctaves='2'/></filter><rect width='300' height='300' filter='url(%23n)'/></svg>")}
.hud{position:absolute;top:150px;left:50%;transform:translateX(-50%);background:rgba(10,8,20,.72);border:2px solid rgba(255,255,255,.15);border-radius:40px;padding:12px 34px;color:#fff;font-weight:700;font-size:38px;letter-spacing:2px;white-space:nowrap}
.hud i{display:inline-block;width:18px;height:18px;border-radius:50%;background:#ff3b4e;margin-right:14px;vertical-align:middle}
.sub{position:absolute;left:40px;right:40px;bottom:520px;text-align:center;font-weight:900;font-style:italic;font-size:96px;line-height:1.08;color:#fff;-webkit-text-stroke:14px #000;paint-order:stroke fill;text-shadow:0 8px 0 rgba(0,0,0,.55)}
.r{color:#ff3b4e}.y{color:#ffd23a}
</style></head><body>${svg}<div class=grain></div><div class=hud><i></i>OMAS HAUS · ${clocks[n]}</div><div class=sub>${t}</div></body></html>`,{waitUntil:'networkidle'});
await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:path.join(out,n+'.png')});
// ohne Text (für das Video)
await p.evaluate(()=>{document.querySelector('.sub').remove()});await p.screenshot({path:path.join(out,'hud_'+n+'.png')});await p.evaluate(()=>{document.querySelector('.hud').remove()});
await p.screenshot({path:path.join(out,'roh_'+n+'.png')});}
await b.close();})();
