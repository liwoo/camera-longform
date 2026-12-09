import {createRequire} from 'module';
const require = createRequire(process.cwd() + '/remotion/package.json');
const {chromium} = require('playwright-core');
import fs from 'fs';
// Re-shoot pages whose text-scroll fails (lazy pages, Futurism): full-page clip with the first target 42% down a 1440x810 frame.
// usage: node shoot_clip.mjs jobs.json id [id..]  (run from the project dir)
const out = 'remotion/public/shots'; const metaPath = `${out}/shots.json`;
const meta = JSON.parse(fs.readFileSync(metaPath, 'utf8'));
const ids = process.argv.slice(3); const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')).filter(j => ids.includes(j.id));
const browser = await chromium.launch({channel: 'chrome', headless: true});
for (const j of jobs) {
  const ctx = await browser.newContext({viewport: {width: 1440, height: 810}, deviceScaleFactor: 2});
  const page = await ctx.newPage();
  await page.goto(j.url, {waitUntil: 'domcontentloaded', timeout: 45000});
  await page.waitForTimeout(5000);
  await page.evaluate(j.js);
  const first = j.targets[0];
  await page.waitForTimeout(1200);
  await page.evaluate(j.js);
  const targets = [];
  for (const t of j.targets) {
    const rs = await page.evaluate((t) => {
      const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n;
      while ((n = w.nextNode())) { const raw = n.textContent.replace(/\s+/g, ' '); const i = raw.indexOf(t); if (i < 0) continue;
        if (raw !== n.textContent) continue;
        const r = document.createRange(); r.setStart(n, i); r.setEnd(n, i + t.length);
        return [...r.getClientRects()].filter(x => x.width > 2).map(x => ({x: x.left * 2, y: x.top * 2, w: x.width * 2, h: x.height * 2})); }
      return [];
    }, t);
    targets.push({text: t, rects: rs});
  }
  const y0 = Math.max(0, Math.round(targets[0].rects[0].y / 2 - 810 * 0.42));
  await page.screenshot({path: `${out}/${j.id}.png`, fullPage: true, clip: {x: 0, y: y0, width: 1440, height: 810}});
  for (const t of targets) for (const r of t.rects) r.y -= y0 * 2;
  meta[j.id] = {url: j.url, w: 2880, h: 1620, targets, title: await page.title()};
  console.log(j.id, JSON.stringify(targets.map(t => t.rects.map(r => [Math.round(r.x), Math.round(r.y)]))));
  await ctx.close();
}
fs.writeFileSync(metaPath, JSON.stringify(meta, null, 1));
await browser.close();
