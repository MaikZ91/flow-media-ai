const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:1});
await p.goto('file://'+__dirname+'/stage.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
for(const t of process.argv.slice(2)){await p.evaluate(t=>draw(t),+t);await p.waitForTimeout(150);await p.screenshot({path:__dirname+`/chk/p${t}.png`})}await b.close()})();
