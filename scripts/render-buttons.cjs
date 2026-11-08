// Renders the README image buttons to docs/buttons/*.png (transparent, 2x).
const puppeteer = require('/Users/theaimogul/dev/hackathon - community/chiggitycheck/node_modules/puppeteer-core');
const path = require('path');
const ROOT = path.resolve(__dirname, '..');
const page_ = 'file://' + path.join(__dirname, 'buttons.html');
const img = (p) => 'file://' + path.join(ROOT, p);
const jobs = [
  ['hero', { kind: 'hero', img: img('../hackathon-site/assets/miami-palms.jpg') }],
  ['chiggitycheck', { kind: 'card', tone: 'pink', name: 'ChiggityCheck', tag: 'Patrons · who stopped showing up', img: img('docs/chiggitycheck.png') }],
  ['tidewatch', { kind: 'card', tone: 'teal', name: 'Tidewatch', tag: 'Donors · who stopped giving', img: img('docs/tidewatch.png') }],
  ['code-chiggitycheck', { kind: 'pill', repo: 'chiggitycheck' }],
  ['code-tidewatch', { kind: 'pill', repo: 'tidewatch' }],
];
(async () => {
  const b = await puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true, args: ['--allow-file-access-from-files'] });
  for (const [name, q] of jobs) {
    const p = await b.newPage();
    await p.setViewport({ width: 1900, height: 900, deviceScaleFactor: 2 });
    await p.goto(page_ + '?' + new URLSearchParams(q), { waitUntil: 'networkidle0' });
    await p.evaluate(() => document.fonts.ready);
    const el = await p.$('#stage > *');
    await el.screenshot({ path: path.join(ROOT, 'docs/buttons', name + '.png'), omitBackground: true });
    await p.close();
    process.stdout.write(name + ' ');
  }
  await b.close();
  console.log('done');
})();
