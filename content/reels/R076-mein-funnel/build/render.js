const {chromium}=require('playwright');const fs=require('fs');(async()=>{const O=__dirname+'/frames';fs.rmSync(O,{recursive:true,force:true});fs.mkdirSync(O,{recursive:true});
const b=await chromium.launch();const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});
await p.goto('file://'+__dirname+'/stage.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
const N=Math.round(await p.evaluate(()=>TEND)*25);
for(let i=0;i<N;i++){await p.evaluate(t=>draw(t),i/25);await p.evaluate(()=>Promise.all([...document.images].map(im=>im.complete?0:new Promise(r=>{im.onload=im.onerror=r}))));await p.screenshot({path:`${O}/f${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:92})}
await b.close();console.log('frames',N)})();
