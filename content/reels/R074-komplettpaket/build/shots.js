// Phone screenshots of the real course app for the Komplettpaket landing page.
const {chromium} = require('playwright');
const OUT = '/home/user/flow-media-ai/marketing/komplettpaket/img/', BASE = 'http://127.0.0.1:8765/flow-dna/';
(async () => {
  require('fs').mkdirSync(OUT, {recursive: true});
  const b = await chromium.launch(); const c = await b.newContext({viewport: {width: 390, height: 844}, deviceScaleFactor: 2}); const p = await c.newPage();
  const shot = async n => { await p.waitForTimeout(500); await p.screenshot({path: OUT + n + '.jpg', type: 'jpeg', quality: 85}) };
  await p.goto(BASE + 'index.html');
  await p.evaluate(() => { localStorage.setItem('dna-kurse-alle', String(Date.now() + 864e5)); localStorage.setItem('dna-kurs-done-ki-basics', '[0,1,2]'); localStorage.setItem('dna-theme', '"light"') });
  await p.goto(BASE + 'index.html?kurs=ki-basics'); await p.waitForTimeout(800); await shot('app-kurs');
  await p.click('[data-ks="3"]'); await p.waitForTimeout(300); await shot('app-video');
  await p.click('[data-sfw]'); await shot('app-satz');
  await p.click('[data-sfw]'); await p.click('[data-sfw]'); await p.waitForTimeout(200);
  const h = await p.textContent('#kst .bd h2'); console.log('step', h);
  await p.click('[data-sth]'); await shot('app-dunkel');
  await c.close(); await b.close();
})();
