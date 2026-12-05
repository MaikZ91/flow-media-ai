// Renders the transparent overlay (ov.html) as a PNG sequence at 25 fps, 1080x1920.
const {chromium} = require('playwright');
const path = require('path'), fs = require('fs');
(async () => {
  const DUR = 12.5, FPS = 25, out = process.argv[2];
  fs.mkdirSync(out, {recursive: true});
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 540, height: 960}, deviceScaleFactor: 2});
  await p.goto('file://' + path.join(__dirname, 'ov.html'));
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(500);
  for (let i = 0; i < Math.round(DUR * FPS); i++) {
    await p.evaluate(t => draw(t), i / FPS);
    await p.screenshot({path: `${out}/f${String(i).padStart(4, '0')}.png`, omitBackground: true});
  }
  await b.close();
})();
