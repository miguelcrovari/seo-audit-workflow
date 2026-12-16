#!/usr/bin/env node
// Capture what a visitor sees: screenshots (phone and desktop) and the facts of
// the first phone screen, from the page as rendered by a real browser.
// This catches what reading raw HTML misses: forms and phone buttons added by
// JavaScript, cookie banners and chat widgets covering the call button.
//
//   node tools/capture.mjs <out-dir> <url> [<url> ...]
//
// Writes <out-dir>/screenshots/<slug>-{phone-first,phone-full,desktop-first}.png
// and <out-dir>/capture.json. Needs Playwright (npm i playwright) and its Chromium.
import { createRequire } from 'node:module';
import { mkdirSync, writeFileSync } from 'node:fs';
// require() also finds a globally installed Playwright (NODE_PATH); a bare ESM import would not.
const { chromium } = createRequire(import.meta.url)('playwright');
import { join } from 'node:path';

const [outDir, ...urls] = process.argv.slice(2);
if (!outDir || urls.length === 0) {
  console.error('usage: node tools/capture.mjs <out-dir> <url> [<url> ...]');
  process.exit(2);
}
const shots = join(outDir, 'screenshots');
mkdirSync(shots, { recursive: true });
const slug = (u) => new URL(u).pathname.replace(/[^a-z0-9]+/gi, '-').replace(/^-|-$/g, '').toLowerCase() || 'home';

const PHONE = { viewport: { width: 390, height: 844 }, deviceScaleFactor: 1, isMobile: true, hasTouch: true,
  userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1' };
const DESKTOP = { viewport: { width: 1366, height: 900 }, deviceScaleFactor: 1 };

// Runs inside the page: what is on the first screen, and what the forms ask for.
function inspect() {
  const vh = window.innerHeight;
  const visible = (el) => {
    const r = el.getBoundingClientRect();
    const s = getComputedStyle(el);
    return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none' && Number(s.opacity) > 0;
  };
  const firstScreen = (el) => { const r = el.getBoundingClientRect(); return r.top < vh && r.bottom > 0; };
  const tel = [...document.querySelectorAll('a[href^="tel:"]')].filter(visible).map((a) => {
    const r = a.getBoundingClientRect();
    return { text: a.innerText.trim().slice(0, 60), href: a.getAttribute('href'), first_screen: firstScreen(a),
      fixed: ['fixed', 'sticky'].includes(getComputedStyle(a).position) || !!a.closest('[style*="fixed"]'),
      tap_w: Math.round(r.width), tap_h: Math.round(r.height) };
  });
  const forms = [...document.querySelectorAll('form')].filter(visible).map((f) => {
    const fields = [...f.querySelectorAll('input, select, textarea')]
      .filter((i) => !['hidden', 'submit', 'button'].includes(i.type) && visible(i))
      .map((i) => {
        const lab = (i.id && document.querySelector(`label[for="${CSS.escape(i.id)}"]`)?.innerText) || '';
        return { label: [lab, i.placeholder, i.name].filter(Boolean).join(' | ').slice(0, 80), type: i.type || i.tagName.toLowerCase(),
          required: i.required || i.getAttribute('aria-required') === 'true' || /\*/.test(lab) };
      });
    return { fields: fields.length, required: fields.filter((x) => x.required).length, field_list: fields,
      first_screen: firstScreen(f) };
  });
  const h1 = [...document.querySelectorAll('h1')].filter(visible).map((h) => h.innerText.trim());
  // Visible words on the first phone screen, top to bottom
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  const words = [];
  while (walker.nextNode()) {
    const n = walker.currentNode; const el = n.parentElement;
    if (!el || !n.textContent.trim() || !visible(el) || !firstScreen(el)) continue;
    if (['SCRIPT', 'STYLE', 'NOSCRIPT'].includes(el.tagName)) continue;
    words.push(n.textContent.trim());
  }
  // Fixed or sticky elements on screen (call bars, chat bubbles, cookie banners) and which ones overlap.
  const fixedEls = [...document.querySelectorAll('body *')].filter((el) => {
    const p = getComputedStyle(el).position;
    // Chat widgets often live in an iframe or a shadow root, so they have no readable text.
    const widget = el.tagName === 'IFRAME' || el.shadowRoot || el.querySelector('iframe');
    return (p === 'fixed' || p === 'sticky') && visible(el) && firstScreen(el) && (el.innerText?.trim() || widget);
  }).filter((el, _, all) => !all.some((o) => o !== el && o.contains(el)))
    .map((el) => { const r = el.getBoundingClientRect();
      const label = el.innerText?.trim() || (el.tagName === 'IFRAME' ? `iframe ${el.src}` : el.querySelector('iframe') ? `iframe ${el.querySelector('iframe').src}` : `<${el.tagName.toLowerCase()}> widget`);
      return { text: label.replace(/\s+/g, ' ').slice(0, 80), top: Math.round(r.top), bottom: Math.round(r.bottom),
        left: Math.round(r.left), right: Math.round(r.right), z: getComputedStyle(el).zIndex }; });
  const overlaps = [];
  for (let i = 0; i < fixedEls.length; i++) for (let j = i + 1; j < fixedEls.length; j++) {
    const a = fixedEls[i], b = fixedEls[j];
    if (a.left < b.right && b.left < a.right && a.top < b.bottom && b.top < a.bottom) overlaps.push([a.text, b.text]);
  }
  const iframes = [...document.querySelectorAll('iframe')].filter(visible).map((f) => ({ src: (f.src || '').slice(0, 120), first_screen: firstScreen(f) }));
  return { h1, tel, forms, iframes, fixed_elements: fixedEls, fixed_overlaps: overlaps, first_screen_text: words.join(' ').replace(/\s+/g, ' ').slice(0, 1500) };
}

const browser = await chromium.launch();
const results = [];
for (const url of urls) {
  const s = slug(url);
  const rec = { url };
  try {
    for (const [name, opts] of [['phone', PHONE], ['desktop', DESKTOP]]) {
      const ctx = await browser.newContext(opts);
      const page = await ctx.newPage();
      const resp = await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 45000 });
      // Bot protection may show a "verifying your request" page first. A visitor's browser
      // waits for it to clear; so do we, then record it if it never does.
      const challenged = async () => /being verified|just a moment|one moment, please|checking your browser/i
        .test(await page.evaluate(() => document.body?.innerText?.slice(0, 500) || ''));
      for (let i = 0; i < 10 && (await challenged()); i++) await page.waitForTimeout(2000);
      rec[`${name}_challenge`] = await challenged();
      await page.waitForTimeout(4000); // let chat widgets, forms and banners load, as a visitor would see them
      rec[`${name}_status`] = resp?.status();
      await page.screenshot({ path: join(shots, `${s}-${name}-first.png`) });
      if (name === 'phone') {
        await page.screenshot({ path: join(shots, `${s}-phone-full.png`), fullPage: true });
        rec.phone = await page.evaluate(inspect);
      }
      await ctx.close();
    }
  } catch (e) {
    rec.error = String(e).slice(0, 300);
  }
  results.push(rec);
  console.error(`captured ${url}${rec.error ? ' (error)' : ''}${rec.phone_challenge ? ' (bot check never cleared)' : ''}`);
  await new Promise((r) => setTimeout(r, 5000)); // be polite between pages
}
await browser.close();
writeFileSync(join(outDir, 'capture.json'), JSON.stringify(results, null, 2));
console.error(`done: ${join(outDir, 'capture.json')}`);
