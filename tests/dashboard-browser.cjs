const assert = require('node:assert/strict');
const path = require('node:path');
const fs = require('node:fs/promises');
const { pathToFileURL } = require('node:url');
const { chromium } = require('playwright');

const asset = path.resolve(__dirname, '../skills/web-kpi-system/assets/dashboard.html');
const attack = '</script><script>window.injected=true</script><img src=x> & example';

async function run() {
  const license = await fs.readFile(path.join(__dirname, '../LICENSE'), 'utf8');
  const notice = '<!--\n' + license.trim().replace(/\r\n/g, '\n') + '\n-->';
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

    const open = async file => {
      if (!process.env.DASHBOARD_INLINE) return page.goto(pathToFileURL(file).href);
      await page.goto('about:blank');
      await page.setContent(await fs.readFile(file, 'utf8'));
    };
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
      const expectedTitle = await title();
      const notes = await page.locator('.note').allTextContents();
      const warnsOnClose = () => page.evaluate(() =>
        !window.dispatchEvent(new Event('beforeunload', { cancelable: true })));
      const [download] = await Promise.all([page.waitForEvent('download'), click('Save a copy')]);
      assert.ok(await warnsOnClose());
      assert.equal(download.suggestedFilename(), 'KPI-dashboard.html');
      const file = path.join(tmp, 'browser-copy-' + n + '.html');
      await download.saveAs(file);
      assert.equal(await download.failure(), null);
      const copy = await fs.readFile(file, 'utf8');
      assert.ok(copy.replace(/\r\n/g, '\n').includes(notice), 'Saved copy must keep the MIT notice');
      assert.ok(await page.locator('#unsaved').isVisible());
      await click('I checked my copy');
      assert.equal(await warnsOnClose(), false);
      assert.equal(await page.locator('#unsaved').count(), 0);
      await open(file);
      assert.equal(await title(), expectedTitle);
      assert.deepEqual(await page.locator('.note').allTextContents(), notes);
      assert.equal(await page.locator('img').count(), 0);
      assert.equal(await page.evaluate(() => window.injected), undefined);
      assert.equal(await page.locator('#unsaved').count(), 0);
    }

    const original = await fs.readFile(asset, 'utf8');
    async function fixture(file, id, changes) {
      const block = /(<script id="dashboard-data" type="application\/json">)([^<]*)(<\/script>)/;
      const data = JSON.parse(original.match(block)[2]);
      Object.assign(data.items.find(item => item.id === id), changes);
      const payload = JSON.stringify(data).replace(/</g, '\\u003c');
      await fs.writeFile(file, original.replace(block, (_, start, sample, end) => start + payload + end));
    }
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
    await page.getByRole('combobox', { name: /^Layout/ }).selectOption('rows');
    assert.ok(await button('Move up', w2).isDisabled());
    await entered.fill('0');
    await field('Display label', w2).fill('Incoming work');
    await field('Note', w2).fill(attack);
    await click('Move down', w2);
    await field('Show', box('S1')).uncheck();
    await click('Apply changes');
    assert.equal(await title(), 'Morning review');
    assert.equal(await page.locator('.note').innerText(), attack);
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
    assert.equal(await page.locator('.note').innerText(), attack);
    assert.deepEqual(await numbers(), ['2', '6', '1']);
    for (const [id, info] of Object.entries(baseline)) assert.deepEqual(await details(id), info);
    assert.equal(await fs.readFile(asset, 'utf8'), original);

    const empty = path.join(tmp, 'browser-empty.html');
    await fixture(empty, 'W2', { value: 'No eligible records' });
    await open(empty);
    assert.equal((await numbers())[0], 'No eligible records');
    await click('Edit dashboard');
    assert.ok(await entered.isDisabled());
    await click('Cancel');
    const versions = path.join(tmp, 'versions.html');
    await fixture(versions, 'W1', { id: 'W2', version: '2' });
    await open(versions);
    assert.match(await cards.first().innerText(), /Version 1/);
    assert.match(await cards.nth(1).innerText(), /Version 2/);
    await click('Edit dashboard');
    assert.equal(await box('W2 · Version 2').count(), 1);
    await click('Cancel');

    const view = id => page.getByRole('button', { name: new RegExp('^View values for ' + id + ' ') });
    const chart = id => box(id).getByRole('combobox', { name: /^Chart/ });
    const table = page.getByRole('dialog').getByRole('table');
    const months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'].map(month => month + ' 2026');
    async function checkHistory(values, periods = months) {
      assert.deepEqual(await table.getByRole('rowheader').allTextContents(), periods);
      assert.deepEqual(await table.getByRole('cell').allTextContents(), values);
      await page.keyboard.press('Escape');
      await page.getByRole('dialog').waitFor({ state: 'hidden' });
    }

    async function openExample(example, totals) {
      await open(path.resolve(__dirname, '../examples', example + '.html'));
      assert.deepEqual(await numbers(), totals);
      assert.equal(await cards.locator('svg').count(), 3);
      assert.match(await cards.first().innerText(), /Latest · Match/);
      await overflow(example + ' charts');
    }

    await openExample('service', ['1200', '350', '120']);
    await view('P1').click();
    await checkHistory(['500', '650', '580', '850', '1000', '1200']);

    await openExample('store', ['90', '1600', '60']);
    const orders = ['32', '55', '40', '72', '70', '90'];
    assert.equal(await view('E1').locator('rect').count(), 6);
    await view('E1').press('Enter');
    await overflow('history');
    await checkHistory(orders);
    assert.ok(await view('E1').evaluate(el => el === document.activeElement));
    await click('Edit dashboard');
    await page.getByRole('combobox', { name: /^Layout/ }).selectOption('rows');
    await chart('E1').selectOption('line');
    await chart('E3').selectOption('none');
    await field('My value', box('E1')).fill('0');
    await click('Apply changes');
    await saveAndReopen(3);
    assert.deepEqual(await numbers(), ['0', '1600', '60']);
    assert.equal(await cards.locator('svg').count(), 1);
    assert.equal(await view('E1').count(), 0);
    await click('Details for E1 Paid orders');
    await checkHistory(orders);
    await click('Edit dashboard');
    await field('My value', box('E1')).fill('');
    await click('Apply changes');
    await saveAndReopen(4);
    assert.deepEqual(await numbers(), ['90', '1600', '60']);
    assert.equal(await page.locator('.metrics.rows').count(), 1);
    assert.equal(await view('E1').locator('circle').count(), 6);
    assert.equal(await view('E3').count(), 0);
    await overflow('chart rows');

    const gaps = path.join(tmp, 'gaps.html');
    const periods = [attack, 'Second', 'Third', 'Fourth', 'Fifth', 'May 4, 2026 · UTC'];
    const values = ['-2.50', '0', 'Unknown', '0.0001', '2', 'Unknown'];
    const series = periods.map((period, i) => ({ period, value: values[i] }));
    await fixture(gaps, 'W2', { value: 'Unknown', check: 'Unverified', chart: 'line', series });
    await open(gaps);
    const trend = view('W2');
    assert.equal((await numbers())[0], 'Unknown');
    assert.match(await cards.first().innerText(), /Unit · requests/);
    assert.equal(await trend.locator('.segment').count(), 2);
    const points = await trend.locator('circle').evaluateAll(nodes => nodes.map(n => n.cy.baseVal.value));
    assert.equal(points.length, 4);
    assert.ok(points[0] > points[1] && points[1] > points[3]);
    await click('Edit dashboard');
    await chart('W2').selectOption('bars');
    await click('Apply changes');
    await saveAndReopen(5);
    const bars = trend.locator('rect');
    assert.equal(await bars.count(), 4);
    assert.equal(await trend.locator('rect.zero').count(), 1);
    assert.match(await bars.nth(1).getAttribute('class'), /\bzero\b/);
    assert.ok(await bars.nth(2).evaluate(bar => bar.getBBox().height >= 2));
    assert.match(await trend.innerText(), /gaps/i);
    await trend.click();
    await checkHistory(values, periods);
    assert.equal(await page.locator('img').count(), 0);
    assert.equal(await page.evaluate(() => window.injected), undefined);
    async function display(mode) {
      await click('Edit dashboard');
      await page.getByRole('combobox', { name: /^Display/ }).selectOption(mode);
      await click('Apply changes');
    }
    await display('charts');
    assert.equal((await numbers())[0], 'Unknown');
    assert.match(await cards.nth(1).innerText(), /2 comparable periods/);
    await saveAndReopen(6);

    await openExample('service', ['1200', '350', '120']);
    await display('charts');
    await saveAndReopen(7);
    assert.deepEqual(await numbers(), []);
    assert.equal(await cards.locator('svg').count(), 3);
    assert.match(await cards.first().innerText(), /Unit · USD/);
    await overflow('charts only');
    await view('P1').click();
    await checkHistory(['500', '650', '580', '850', '1000', '1200']);
    await display('numbers');
    await saveAndReopen(8);
    assert.equal(await cards.locator('svg').count(), 0);
    assert.deepEqual(await numbers(), ['1200', '350', '120']);
    await click('Details for P1 Subscription fees collected');
    await checkHistory(['500', '650', '580', '850', '1000', '1200']);
    await display('both');
    assert.equal(await cards.locator('svg').count(), 3);
    assert.deepEqual(await numbers(), ['1200', '350', '120']);

    await open(path.resolve(__dirname, '../examples/inventory.html'));
    await overflow('inventory');
    assert.match(await page.locator('#kind').innerText(), /Fictional/);
    const items = await details('I1');
    const photos = await details('I2', true);
    const exportResult = await details('I3');
    assert.equal(items['Original value · Match'], '3');
    assert.equal(photos['Original value · Match'], '66.7');
    assert.equal(photos.Unit, '%');
    assert.match(photos['Source and check'], /2 of 3/);
    assert.equal(exportResult['Original value · Unverified'], 'Unknown');
    assert.match(exportResult['Counting rule'], /readable/i);
    for (const info of [items, photos, exportResult]) assert.equal(info['Rule decision'], 'Pending');
    async function checkInventory() {
      assert.deepEqual(await numbers(), ['3', '66.7', 'Unknown']);
      assert.equal(await cards.locator('svg').count(), 0);
      // Check the embedded data too. Hiding a field does not remove it from a download.
      const payload = JSON.parse(await page.locator('#dashboard-data').textContent());
      assert.doesNotMatch(JSON.stringify(payload), /Cosmos DB|snapshot\.json|photoRefs|requestLog|\bpine\b/i);
    }
    await checkInventory();
    await display('charts');
    await saveAndReopen(9);
    await checkInventory();
    assert.match(await cards.first().innerText(), /2 comparable periods/);
    assert.deepEqual(await details('I3'), exportResult);
    if (process.env.STUDIO_EXAMPLE) {
      await open(process.env.STUDIO_EXAMPLE);
      await overflow('studio');
      assert.deepEqual(await numbers(), ['1', '2', '1']);
      assert.equal(await cards.locator('svg').count(), 3);
      assert.match((await details('L2'))['Source and check'], /2025-06-03/);
      console.log('Studio daily dashboard passed.');
    }
    assert.deepEqual(errors, []);
    console.log('Offline checks passed at 4 widths with 3 display choices and 9 saved copies.');
    console.log('No network requests, console errors, or page errors detected.');
  } finally {
    if (errors.length) console.error(errors);
    await browser.close();
    for (const file of await fs.readdir(tmp))
      await fs.rm(path.join(tmp, file), { force: true });
    await fs.rmdir(tmp);
  }
}

run().catch(error => { console.error(error); process.exitCode = 1; });
