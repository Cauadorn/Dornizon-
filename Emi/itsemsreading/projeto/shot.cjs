const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:3500,height:1500}});
await p.goto('file://'+process.cwd()+'/posts.html');await p.waitForFunction('window.READY');await p.evaluate(()=>document.fonts.ready);
for(const id of ['p1','p2','p3'])await (await p.$('#'+id)).screenshot({path:id+'.png'});await b.close()})();
