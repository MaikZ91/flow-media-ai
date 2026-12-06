const {chromium}=require('playwright');const fs=require('fs');(async()=>{const O=__dirname+'/frames';fs.rmSync(O,{recursive:true,force:true});fs.mkdirSync(O,{recursive:true});
const b=await chromium.launch();const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});
await p.goto('file://'+__dirname+'/cartoon.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
const only=process.argv[2]?process.argv[2].split(',').map(Number):null;
const N=Math.round(await p.evaluate(()=>TEND)*25);
for(let i=0;i<N;i++){const t=i/25;if(only&&!only.some(x=>Math.abs(x-t)<0.02))continue;await p.evaluate(t=>draw(t),t);await p.screenshot({path:`${O}/f${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:93})}
await b.close();console.log('frames',N)})();
