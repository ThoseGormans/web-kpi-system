// Run with node tests/visibility-browser.cjs. All data comes from the local example.
const assert = require('node:assert/strict');
const fs = require('node:fs/promises');
const os = require('node:os');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium } = require('playwright');

const asset = path.resolve(__dirname, '../skills/web-kpi-system/assets/visibility.html');
const title = '</script><svg id=probe>';

async function run() {
  const browser = await chromium.launch(process.env.DASHBOARD_BROWSER
    ? { executablePath: process.env.DASHBOARD_BROWSER } : { channel: 'chrome' });
  const folder = await fs.mkdtemp(path.join(os.tmpdir(), 'kpi-visibility-'));
  const saved = path.join(folder, 'copy.html');
  try {
    const context = await browser.newContext({ offline: true, forcedColors: 'none', acceptDownloads: true });
    const errors = [];
    context.on('request', req => {
      if (!/^(file|blob|data):/.test(req.url())) errors.push(req.url());
    });
    const page = await context.newPage();
    page.setDefaultTimeout(6000);
    page.on('pageerror', err => errors.push(err.message));
    page.on('console', msg => { if (msg.type() === 'error') errors.push(msg.text()); });
    page.on('websocket', socket => errors.push(socket.url()));

    const click = name => page.getByRole('button', { name, exact: true }).click();
    const heading = () => page.locator('h1').textContent();
    const metric = name => page.locator('.card').filter({ hasText: name }).locator('.metricNum').innerText();
    async function checkWidth(state) {
      const width = page.viewportSize().width;
      const overflow = await page.evaluate(() => document.documentElement.scrollWidth - innerWidth);
      assert.ok(overflow <= 1, `${state} overflows by ${overflow}px at ${width}px`);
    }

    for (const width of [390, 1440]) {
      await page.setViewportSize({ width, height: 900 });
      await page.goto(pathToFileURL(asset).href);
      assert.equal(await heading(), 'Overview');
      await checkWidth('Overview');
      assert.equal(await metric('Search clicks'), '11,988');
      assert.equal(await metric('New reviews'), '32');
      for (const [days, clicks] of [[7, '2,805'], [90, '32,289'], [30, '11,988']]) {
        await click(`${days} days`);
        assert.equal(await metric('Search clicks'), clicks);
      }
      const depth = page.getByRole('switch', { name: /3D/ });
      const initial = await depth.getAttribute('aria-checked');
      for (const expected of [String(initial !== 'true'), initial]) {
        await depth.click();
        assert.equal(await depth.getAttribute('aria-checked'), expected);
        assert.equal(await page.locator('body').getAttribute('data-depth'), expected);
        const layers = await page.locator('.donut svg path[transform]').count();
        assert.equal(layers > 0, expected === 'true', '3D must change the rendered chart');
      }
    }

    await page.locator('button[data-do="go"][data-key="2"]').click();
    assert.equal(await heading(), 'Search & SEO');
    await checkWidth('Search');
    await page.locator('button[data-do="go"][data-key="1"]').click();
    assert.equal(await heading(), 'Reviews');
    await checkWidth('Reviews');
    await click('Add KPI');
    await click('Add 1–2 star reviews');
    await page.locator('[data-do="metric"][data-key="low"]').click();
    await click('See reviews');
    const filtered = page.locator('.reviewList [data-do="review"]');
    assert.equal(await filtered.count(), 1);
    await click('90 days');
    assert.equal(await filtered.count(), 2);
    await click('30 days');
    await page.locator('[data-do="stars"][data-key="0"]').click();
    assert.equal(await filtered.count(), 32);
    await page.locator('#platform').selectOption('Yelp');
    assert.equal(await page.locator('[data-do="filter"][data-key="open"]').innerText(), 'Needs reply · 0');
    await page.locator('#platform').selectOption('');
    const pending = page.locator('[data-do="review"]').filter({ hasText: /Needs reply/i });
    const count = await pending.count();
    assert.ok(count > 0);
    await pending.first().click();
    await page.locator('dialog[open]').getByRole('button', { name: 'Mark as replied' }).click();
    await page.keyboard.press('Escape');
    assert.equal(await pending.count(), count - 1);

    await click('Add page');
    const pageName = page.getByLabel('Page name');
    await pageName.fill(title);
    await page.keyboard.press('Control+k');
    assert.equal(await pageName.inputValue(), title);
    await click('Create page');
    await click('Edit dashboard');
    await pageName.fill('Pending name');
    await click('Delete page');
    await click('Cancel');
    assert.equal(await pageName.inputValue(), 'Pending name');
    await page.keyboard.press('Escape');
    await click('Add KPI');
    await click('Add Search clicks');
    await page.keyboard.press('Escape');
    assert.equal(await heading(), title);
    assert.equal(await metric('Search clicks'), '11,988');
    assert.equal(await page.locator('#probe').count(), 0);
    const [download] = await Promise.all([page.waitForEvent('download'), click('Save a copy')]);
    await download.saveAs(saved);
    await page.goto(pathToFileURL(saved).href);
    if (await heading() !== title) await page.locator('[data-do="go"]').filter({ hasText: title }).click();
    assert.equal(await heading(), title);
    assert.equal(await metric('Search clicks'), '11,988');
    assert.equal(await page.locator('#probe').count(), 0);
    await checkWidth('Saved page');
    assert.deepEqual(errors, []);
    console.log('Visibility example passed offline at 390 and 1440px, including dates, 3D, reviews and saved widgets.');
  } finally {
    await browser.close();
    await fs.rm(saved, { force: true });
    await fs.rmdir(folder);
  }
}

run().catch(error => { console.error(error); process.exitCode = 1; });
