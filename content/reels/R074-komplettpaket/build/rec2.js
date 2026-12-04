const {chromium} = require('playwright'); const fs = require('fs');
const D = __dirname, BASE = 'http://127.0.0.1:8765/flow-dna/';
(async () => {
  const b = await chromium.launch();
  for (const [name, tab, px] of [['kurse', 'kurse', 2600], ['skills', '', 3200]]) {
    const c = await b.newContext({viewport: {width: 390, height: 844}, deviceScaleFactor: 2, recordVideo: {dir: D + '/rec2', size: {width: 780, height: 1688}}});
    const p = await c.newPage(); await p.goto(BASE + 'index.html' + (tab ? '?tab=' + tab : '')); await p.waitForTimeout(1500);
    for (let i = 0; i < 40; i++) { await p.evaluate(d => { const v = document.getElementById('view'); (v && v.scrollHeight > v.clientHeight ? v : document.scrollingElement).scrollBy(0, d) }, px / 40); await p.waitForTimeout(100) }
    await p.waitForTimeout(500); const v = p.video(); await c.close(); fs.renameSync(await v.path(), D + '/' + name + '.webm');
  }
  await b.close();
})();
