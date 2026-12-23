// Creates a PDF beside each reveal.js deck of the rendered website.
// Usage: node scripts/slides-pdf.js [site-folder]   (default: _site)
// Uses the reveal.js print mode (?print-pdf) in headless Chromium.
const { chromium } = require('playwright');
const { readdirSync, readFileSync } = require('node:fs');
const { join, resolve } = require('node:path');
const { pathToFileURL } = require('node:url');

(async () => {

const site = resolve(process.argv[2] ?? '_site');
const modulesDir = join(site, 'modules');
// Every .html in a module folder that is a reveal.js deck (the module page is not).
const decks = readdirSync(modulesDir, { withFileTypes: true })
  .filter((d) => d.isDirectory())
  .flatMap((d) => readdirSync(join(modulesDir, d.name))
    .filter((f) => f.endsWith('.html'))
    .map((f) => join(modulesDir, d.name, f)))
  .filter((f) => readFileSync(f, 'utf8').includes('class="reveal"'))
  .sort();

const browser = await chromium.launch();
// Viewport with the size of the slides, so reveal.js does not redo the layout when printing.
const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
let failures = 0;
for (const html of decks) {
  const pdf = html.replace(/\.html$/, '.pdf');
  try {
    await page.emulateMedia({ media: 'print' });
    await page.goto(pathToFileURL(html).href + '?print-pdf', { waitUntil: 'load' });
    // reveal.js builds the print pages (.pdf-page) after loading.
    await page.waitForSelector('.reveal .pdf-page', { timeout: 30000 });
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(500);
    await page.pdf({ path: pdf, preferCSSPageSize: true, printBackground: true });
    console.log('PDF created:', pdf.replace(site + '/', ''));
  } catch (e) {
    failures++;
    console.error('Failed to create', pdf, '\n', e.message);
  }
}
await browser.close();
if (failures) process.exit(1);
})();
