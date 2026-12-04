// Records KI-News, Frag Maik and Community tabs (phone size) for R075.
const {chromium}=require('playwright');const fs=require('fs');const D=__dirname,BASE='http://127.0.0.1:8765/flow-dna/';
(async()=>{const b=await chromium.launch();
 const go=async(name,fn)=>{const c=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,recordVideo:{dir:D+'/rec',size:{width:780,height:1688}}});const p=await c.newPage();
  await p.goto(BASE+'index.html');await p.evaluate(()=>{localStorage.setItem('dna-kurse-alle',String(Date.now()+864e5))});await fn(p);const v=p.video();await c.close();fs.renameSync(await v.path(),D+'/'+name+'.webm')};
 const scroll=async(p,px,n=30)=>{for(let i=0;i<n;i++){await p.evaluate(d=>{const v=document.getElementById('view');(v&&v.scrollHeight>v.clientHeight?v:document.scrollingElement).scrollBy(0,d)},px/n);await p.waitForTimeout(90)}};
 await go('news',async p=>{await p.goto(BASE+'index.html?tab=news');await p.waitForTimeout(1300);await scroll(p,1800);await p.waitForTimeout(400)});
 await go('coach',async p=>{await p.goto(BASE+'index.html?tab=coach');await p.waitForTimeout(1300);await p.click('[data-cq]');await p.waitForTimeout(2600)});
 await go('community',async p=>{await p.goto(BASE+'index.html?tab=community');await p.waitForTimeout(1300);await scroll(p,1400);await p.waitForTimeout(400)});
 await b.close()})();
