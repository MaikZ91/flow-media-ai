// screenshots of the phone screens from the landing page
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:3});
await p.route(/posthog|supabase|facebook/,r=>r.abort());await p.goto('file://'+__dirname+'/../../../marketing/5-tage/index.html');await p.waitForTimeout(800);
await p.addStyleTag({content:'.x *{animation:none!important;}.ag .c{opacity:1!important;transform:none!important}.sc,.ph{border-radius:0!important}.tag,.dots{display:none!important}'});
for(let i=1;i<8;i++){await p.evaluate(i=>to(i),i);await p.waitForTimeout(500);await (await p.$(`.it[data-i="${i}"] .sc`)).screenshot({path:`p${i}.png`});
 if(i==1){await p.evaluate(()=>tab(1));await p.waitForTimeout(120);await (await p.$('.it[data-i="1"] .sc')).screenshot({path:'p1b.png'})}}
console.log(await p.evaluate(()=>{const r=document.querySelector('.sc').getBoundingClientRect();return [r.width,r.height]}));await b.close()})();
