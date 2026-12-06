const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:540,height:960}});
await p.goto('file://'+__dirname+'/stage.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
const ts=[0.1,1.4,3.9,6.9,8.3,9.9,11.4,12.5,15.5];for(const t of ts){await p.evaluate(t=>draw(t),t);await p.waitForTimeout(120);await p.screenshot({path:__dirname+'/chk_'+t+'.jpg',type:'jpeg',quality:80})}
await b.close()})();
