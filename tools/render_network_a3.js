#!/usr/bin/env node
// node render_network_a3.js <file.html> ... -> <file>_stage_a3.pdf (A3 landscape, "By stage" layout)
const path = require('path');
const puppeteer = require('/home/rob/.local/share/mitsue-pdf-tools/node_modules/puppeteer-core');
(async () => {
  const browser = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox', '--disable-gpu'] });
  for (const f of process.argv.slice(2)) {
    const abs = path.resolve(f), out = abs.replace(/\.html?$/i, '_stage_a3.pdf');
    const page = await browser.newPage();
    await page.setViewport({ width: 1587, height: 1123 });
    await page.goto('file://' + abs, { waitUntil: 'networkidle0' });
    await page.click('#b2');
    await new Promise(r => setTimeout(r, 4000));
    await page.addStyleTag({ content: '#b1,#b2,#q,#qc{display:none!important}body{height:100vh!important}@page{size:420mm 297mm;margin:0}' });
    await new Promise(r => setTimeout(r, 500));
    await page.pdf({ path: out, width: '1587px', height: '1123px', printBackground: true, pageRanges: '1' });
    console.log('OK', out);
    await page.close();
  }
  await browser.close();
})();
