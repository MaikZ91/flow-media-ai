const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/reel.html');await p.waitForTimeout(1500);await p.evaluate(()=>document.fonts.ready);
const fps=30,T=12;fs.mkdirSync('/tmp/claude-0/-home-user/a01ee5cb-df27-59af-9971-bacc4c22168f/scratchpad/r087',{recursive:true});
for(let i=0;i<fps*T;i++){await p.evaluate(t=>setT(t),i/fps);await p.screenshot({path:`/tmp/claude-0/-home-user/a01ee5cb-df27-59af-9971-bacc4c22168f/scratchpad/r087/f${String(i).padStart(4,'0')}.png`});}
await b.close();})();
