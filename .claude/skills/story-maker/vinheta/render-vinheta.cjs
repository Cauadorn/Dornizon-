const { chromium } = require('playwright'); const path=require('path');
(async()=>{ const [,,html,outdir,dur]=process.argv;
 const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
 await p.goto('file://'+path.resolve(html)); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(300);
 const n=Math.round(+dur*30);
 for(let i=0;i<n;i++){ await p.evaluate(t=>window.render(t), i/30);
   await p.screenshot({path:`${outdir}/f${String(i).padStart(3,'0')}.png`, omitBackground:true}); }
 await b.close(); })();
