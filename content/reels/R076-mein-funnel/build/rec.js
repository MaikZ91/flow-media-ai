// Records the 5-day landing page and the check-in chat (phone size). Supabase insert and PostHog are stubbed.
const {chromium}=require('playwright');const fs=require('fs');const D=__dirname;
const URL='file:///home/user/flow-media-ai/marketing/5-tage/index.html';
(async()=>{const b=await chromium.launch();
 const go=async(name,fn)=>{const c=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,recordVideo:{dir:D+'/rec',size:{width:780,height:1688}}});const p=await c.newPage();
  await p.route('**/rest/v1/**',r=>r.fulfill({status:201,body:''}));await p.route('**/*posthog*/**',r=>r.fulfill({status:200,body:''}));
  await p.route('**/connect.facebook.net/**',r=>r.abort());
  await p.goto(URL);await p.evaluate(()=>document.fonts.ready);await fn(p);const v=p.video();await c.close();fs.renameSync(await v.path(),D+'/'+name+'.webm')};
 await go('landing',async p=>{await p.waitForTimeout(6500)});
 await go('chat',async p=>{await p.waitForTimeout(900);await p.click('a.cta');await p.waitForTimeout(2600);
  await p.click('.hi-opts button:nth-child(2)');await p.waitForTimeout(2300);
  await p.type('#hi-text','Eine Website für mein Coaching mit Online-Terminbuchung',{delay:45});await p.waitForTimeout(400);
  await p.click('#hi-send');await p.waitForTimeout(3200);await p.hover('.hi-go');await p.waitForTimeout(1200)});
 await b.close()})();
