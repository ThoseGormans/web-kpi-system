const assert = require('node:assert/strict');
const path = require('node:path');
const fs = require('node:fs/promises');
const { pathToFileURL } = require('node:url');
const { chromium } = require('playwright');

const asset = path.resolve(__dirname, '../skills/web-kpi-system/assets/dashboard.html');
const attack = '</script><script>window.injected=true</script><img src=x> & example';

async function run() {
  const browser = await chromium.launch({
    executablePath: process.env.DASHBOARD_BROWSER,
    headless: true,
  });
  const errors = [];
  const tmp = await fs.mkdtemp(path.join(require('node:os').tmpdir(), 'web-kpi-'));
  try {
    const context = await browser.newContext({ offline: true, acceptDownloads: true });
    context.setDefaultTimeout(6000);
    const page = await context.newPage();
    page.on('request', request => {
      if (!/^(file|blob|data):/.test(request.url())) errors.push(request.url());
    });
    page.on('pageerror', e => errors.push(e.message));
    page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
    page.on('websocket', socket => errors.push(socket.url()));

    const open = file => page.goto(pathToFileURL(file).href);
    const button = (name, parent = page) => parent.getByRole('button', { name, exact: true });
    const click = (name, parent) => button(name, parent).click();
    const field = (name, parent = page) => parent.getByLabel(name, { exact: true });
    const box = id => page.getByRole('group', { name: new RegExp('^' + id + ' ') });
    const cards = page.locator('.card');
    const numbers = () => cards.locator('.number').allTextContents();
    const title = () => page.locator('h1').innerText();
    const status = () => page.getByRole('status').innerText();

    async function overflow(state) {
      for (const width of [320, 768, 1024, 1440]) {
        await page.setViewportSize({ width, height: 900 });
        const clipped = await page.evaluate(() => {
          const areas = document.querySelectorAll('html, main, .card, .steps, fieldset, dialog[open]');
          return [...areas].filter(el => el.scrollWidth > el.clientWidth + 1).map(el => el.tagName);
        });
        assert.deepEqual(clipped, [], state + ' overflow at ' + width);
      }
    }

    async function details(id, inspectWidth = false) {
      await page.getByRole('button', { name: new RegExp('^Details for ' + id + ' ') }).click();
      const modal = page.getByRole('dialog');
      assert.equal(await page.evaluate(() => document.activeElement.id), 'detailTitle');
      if (inspectWidth) await overflow('details');
      const fields = await modal.locator('dt').evaluateAll(nodes => Object.fromEntries(
        nodes.map(n => [n.textContent, n.nextElementSibling.textContent])
      ));
      fields.name = await modal.getByRole('heading').innerText();
      await click('Close', modal);
      return fields;
    }

    async function saveAndReopen(n) {
      const warnsOnClose = () => page.evaluate(() =>
        !window.dispatchEvent(new Event('beforeunload', { cancelable: true })));
      const [download] = await Promise.all([page.waitForEvent('download'), click('Save a copy')]);
      assert.ok(await warnsOnClose());
      assert.equal(download.suggestedFilename(), 'KPI-dashboard.html');
      const file = path.join(tmp, 'browser-copy-' + n + '.html');
      await download.saveAs(file);
      assert.equal(await download.failure(), null);
      assert.ok(await page.locator('#unsaved').isVisible());
      await click('I checked my copy');
      assert.equal(await warnsOnClose(), false);
      assert.equal(await page.locator('#unsaved').count(), 0);
      await open(file);
      assert.equal(await title(), 'Morning review');
      assert.equal(await page.locator('.note').innerText(), attack);
      assert.equal(await page.locator('img').count(), 0);
      assert.equal(await page.evaluate(() => window.injected), undefined);
      assert.equal(await page.locator('#unsaved').count(), 0);
    }

    const original = await fs.readFile(asset, 'utf8');
    await open(asset);
    assert.equal(await title(), 'Daily staffing review');
    assert.deepEqual(await numbers(), ['2', '6', '1']);
    await overflow('cards');
    const baseline = {};
    for (const [id, check, result] of [['W2', 'Match', '2'], ['W1', 'Difference', '6'], ['S1', 'Unverified', '1']]) {
      const info = baseline[id] = await details(id, id === 'W2');
      assert.equal(info['Original value · ' + check], result);
      assert.equal(info['Rule decision'], 'Pending');
      assert.ok(info['Source and check'] && info['Counting rule'] && info.Period && info.Unit);
    }

    await click('Edit dashboard');
    await overflow('editor');
    await field('Dashboard title').fill(' ');
    await click('Apply changes');
    assert.match(await status(), /title/i);
    await field('Dashboard title').fill('Discard this title');
    const w2 = box('W2');
    const entered = field('My value', w2);
    await entered.fill('1'.repeat(25));
    await click('Apply changes');
    assert.match(await status(), /24/);
    assert.equal(await entered.inputValue(), '1'.repeat(25));
    await entered.fill('12 requests');
    await click('Apply changes');
    assert.match(await status(), /number/i);
    await entered.fill('');
    for (const id of ['W1', 'W2', 'S1']) await field('Show', box(id)).uncheck();
    await click('Apply changes');
    assert.match(await status(), /at least 1/i);
    await click('Cancel');
    assert.equal(await title(), 'Daily staffing review');
    assert.deepEqual(await numbers(), ['2', '6', '1']);

    await click('Edit dashboard');
    await field('Dashboard title').fill('Morning review');
    await page.getByRole('combobox').selectOption({ label: 'Rows' });
    assert.ok(await button('Move up', w2).isDisabled());
    await entered.fill('0');
    await field('Display label', w2).fill('Incoming work');
    await field('Note', w2).fill(attack);
    await click('Move down', w2);
    await field('Show', box('S1')).uncheck();
    await click('Apply changes');
    assert.equal(await title(), 'Morning review');
    assert.ok(await page.locator('#unsaved').isVisible());
    await overflow('rows');
    for (const pass of [0, 1]) {
      if (pass) await saveAndReopen(pass);
      assert.deepEqual(await numbers(), ['6', '0']);
      assert.equal(await page.locator('.metrics.rows').count(), 1);
      assert.equal(await cards.nth(1).locator('h2').innerText(), 'Incoming work');
      assert.match(await cards.nth(1).innerText(), /My value · Unverified/);
      assert.deepEqual(await details('W2'), { ...baseline.W2, 'My value · Unverified': '0' });
    }

    await click('Edit dashboard');
    assert.equal(await field('Show', box('S1')).isChecked(), false);
    await field('Show', box('S1')).check();
    await entered.fill('');
    await click('Move up', w2);
    await click('Apply changes');
    await saveAndReopen(2);
    assert.deepEqual(await numbers(), ['2', '6', '1']);
    for (const [id, info] of Object.entries(baseline)) assert.deepEqual(await details(id), info);
    assert.equal(await fs.readFile(asset, 'utf8'), original);

    const empty = path.join(tmp, 'browser-empty.html');
    await fs.writeFile(empty, original.replace(/"value"\s*:\s*"2"/, '"value":"No eligible records"'));
    await open(empty);
    assert.equal((await numbers())[0], 'No eligible records');
    await click('Edit dashboard');
    assert.ok(await entered.isDisabled());
    await click('Cancel');
    const versions = path.join(tmp, 'versions.html');
    await fs.writeFile(versions, original.replace('"W1", "version": "1"', '"W2", "version": "2"'));
    await open(versions);
    assert.match(await cards.first().innerText(), /Version 1/);
    assert.match(await cards.nth(1).innerText(), /Version 2/);
    await click('Edit dashboard');
    assert.equal(await box('W2 · Version 2').count(), 1);
    await click('Cancel');
    assert.deepEqual(errors, []);
    console.log('Offline browser checks passed for 4 widths, edits, rule versions, and 2 saved copies.');
    console.log('No network requests, console errors, or page errors detected.');
  } finally {
    if (errors.length) console.error(errors);
    await browser.close();
    for (const file of ['browser-copy-1.html', 'browser-copy-2.html', 'browser-empty.html', 'versions.html'])
      await fs.rm(path.join(tmp, file), { force: true });
    await fs.rmdir(tmp);
  }
}

run().catch(error => { console.error(error); process.exitCode = 1; });
