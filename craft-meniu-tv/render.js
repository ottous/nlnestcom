const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 3840, height: 2160 }, deviceScaleFactor: 1 });
  for (const n of ['ecran-1-cafea', 'ecran-2-bauturi']) {
    await p.goto('file://' + path.join(__dirname, n + '.html'));
    await p.waitForSelector('body[data-done]');
    console.log(n, await p.evaluate(() => document.body.dataset.size));
    await p.screenshot({ path: path.join(__dirname, n + '-4k.png') });
  }
  await b.close();
})();
