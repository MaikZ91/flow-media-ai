const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/reel.html');await p.waitForTimeout(1500);await p.evaluate(()=>document.fonts.ready);
const fps=30,T=12,out=process.argv[2];const only=process.argv[3];
if(only){for(const t of only.split(',')){await p.evaluate(x=>setT(x),+t);await p.screenshot({path:out+'/s'+t+'.png'});}await b.close();return}
for(let i=0;i<fps*T;i++){await p.evaluate(t=>setT(t),i/fps);await p.screenshot({path:out+'/f'+String(i).padStart(4,'0')+'.png'});}
await b.close();})();
