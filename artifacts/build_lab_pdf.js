/*
 * build_lab_pdf.js
 *
 * Objective: render the phone-friendly lesson guide
 *   artifacts/laboratorio-excel-dois-grupos.html
 * into a PDF with pages of 100 mm x 200 mm (Chromium via Playwright).
 *
 * Usage (from the repository root):
 *   node artifacts/build_lab_pdf.js
 *
 * Outputs:
 *   artifacts/laboratorio-excel-dois-grupos.pdf
 *
 * Requirements: Playwright and its Chromium browser already installed.
 */
const { chromium } = require('playwright');
const path = require('path');
const { pathToFileURL } = require('url');

(async () => {
  const dir = __dirname;
  const htmlPath = path.join(dir, 'laboratorio-excel-dois-grupos.html');
  const pdfPath = path.join(dir, 'laboratorio-excel-dois-grupos.pdf');

  const browser = await chromium.launch();
  try {
    const page = await browser.newPage();
    await page.goto(pathToFileURL(htmlPath).href);
    await page.evaluate(() => document.fonts.ready);
    await page.pdf({
      path: pdfPath,
      width: '100mm',
      height: '200mm',
      printBackground: true,
      preferCSSPageSize: true,
    });
    console.log('PDF written to ' + pdfPath);
  } finally {
    await browser.close();
  }
})().catch((err) => {
  console.error(err);
  process.exit(1);
});
