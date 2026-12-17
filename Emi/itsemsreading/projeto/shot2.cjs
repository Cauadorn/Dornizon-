const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:3500,height:1500}});
await p.goto('file://'+process.cwd()+'/posts-v2.html');await p.waitForFunction('window.READY');await p.evaluate(()=>document.fonts.ready);
for(const id of ['v1','v2','v3'])await (await p.$('#'+id)).screenshot({path:id+'.png'});await b.close()})();
