const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:540,height:960}});
await p.goto('file://'+__dirname+'/stage.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(600);
const T=[0.05,2.5,5.5,8,12,17.5,20,22.5,24.2,26,28.5];for(const t of T){await p.evaluate(t=>draw(t),t);await p.screenshot({path:`${__dirname}/p_${t}.jpg`,type:'jpeg',quality:70})}await b.close()})();
