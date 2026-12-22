const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/'+(process.argv[2]||'livro.html')+'');await p.waitForFunction('window.READY');
for(let k=0;k<=8;k++){await p.evaluate(k=>setState(k,false),k);await p.screenshot({path:`s${k}.png`,omitBackground:true});}
await p.evaluate(()=>setState(8,true));await p.screenshot({path:'s9.png',omitBackground:true});
await b.close()})();
