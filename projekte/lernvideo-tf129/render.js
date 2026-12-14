const {chromium}=require('playwright');const fs=require('fs');const {spawn}=require('child_process');
const FPS=25;const plan=JSON.parse(fs.readFileSync('out/plan.json'));fs.mkdirSync('out/teile',{recursive:true});
async function szene(browser,s){
  const name=`out/teile/s${String(s.n).padStart(2,'0')}.mp4`;
  const page=await browser.newPage({viewport:{width:1280,height:720},deviceScaleFactor:1.5});
  await page.goto('file://'+process.cwd()+`/out/szenen/s${String(s.n).padStart(2,'0')}.html`);await page.evaluate(()=>document.fonts.ready);
  const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-r',String(FPS),name]);
  const n=Math.round(s.len*FPS);let last=null,prevSub=-1,renders=0;
  const write=b=>new Promise(r=>{if(!ff.stdin.write(b))ff.stdin.once('drain',r);else r();});
  for(let f=0;f<n;f++){const t=f/FPS;
    const dyn=s.fenster.some(([a,e])=>t>=a&&t<=e);
    let si=-1;s.subs.forEach(([a,e],i)=>{if(t>=a&&t<e+0.25)si=i;});
    if(dyn||si!==prevSub||!last){await page.evaluate(t=>setT(t),t);last=await page.screenshot({type:'jpeg',quality:88});renders++;}
    prevSub=si;await write(last);}
  ff.stdin.end();await new Promise(r=>ff.on('close',r));await page.close();
  console.log(`Szene ${s.n}: ${n} Frames, ${renders} gerendert`);
}
(async()=>{const b=await chromium.launch();const q=[...plan];
 await Promise.all([0,1,2,3].map(async()=>{while(q.length){await szene(b,q.shift());}}));await b.close();})();
