// Renders tools/cv/cv.html to the downloadable CV PDF.
// Usage (needs Node and Playwright): node tools/cv/render.js
const path = require('path');
const { chromium } = require('playwright');

(async () => {
  const html = 'file://' + path.join(__dirname, 'cv.html');
  const out = path.join(__dirname, '..', '..', 'assets', 'cv', 'CV_Tran_Thi_Truc_Anh_Ruby_on_Rails_Developer_2026.pdf');
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto(html, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  await page.pdf({ path: out, format: 'A4', printBackground: true, preferCSSPageSize: true });
  await browser.close();
  console.log('wrote', out);
})();
