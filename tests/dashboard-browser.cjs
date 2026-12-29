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
    const inlineUrl = process.env.DASHBOARD_INLINE ? 'https://dashboard.invalid/' : null;
    page.on('request', request => {
      if (request.url() === inlineUrl && request.isNavigationRequest() && request.frame() === page.mainFrame()) return;
      if (!/^(file|blob|data):/.test(request.url())) errors.push(request.url());
    });
    page.on('pageerror', e => errors.push(e.message));
    page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
    page.on('websocket', socket => errors.push(socket.url()));

    const open = async file => {
      if (!inlineUrl) return page.goto(pathToFileURL(file).href);
      // Serve the local bytes offline in a secure context for crypto.randomUUID().
      const body = await fs.readFile(file);
      await page.route(inlineUrl, route => route.fulfill({ contentType:'text/html; charset=utf-8', body }), { times:1 });
      return page.goto(inlineUrl);
    };
    const button = (name, parent = page) => parent.getByRole('button', { name, exact: true });
    const click = (name, parent) => button(name, parent).click();
    const field = (name, parent = page) => parent.getByLabel(name, { exact: true });
    const names = { W2:'New requests', W1:'Website report', S1:'Missing request',
      P1:'Subscription fees collected', E1:'Paid orders', E3:'Paid checkout rate',
      I1:'Active items', I2:'Photo coverage', I3:'Export success', L2:'Accounts signing in' };
    const box = id => page.getByRole('group', { name:names[id] || id, exact:true });
    const show = id => box(id).getByRole('checkbox', {name:/^Show /});
    const expand = id => box(id).getByRole('button', {name:/^Edit /}).click();
    const warnsOnClose = () => page.evaluate(() =>
      !window.dispatchEvent(new Event('beforeunload', { cancelable: true })));
    const cards = page.locator('.card');
    const numbers = () => cards.locator('.number').allTextContents();
    const title = () => page.locator('h1').innerText();
    const status = () => page.getByRole('status').innerText();

    async function overflow(state) {
      for (const width of [320, 768, 1024, 1440]) {
        await page.setViewportSize({ width, height: 900 });
        const clipped = await page.evaluate(() => {
          const areas = document.querySelectorAll('html, main, .card, .next, fieldset, dialog[open]');
          return [...areas].filter(el => el.scrollWidth > el.clientWidth + 1).map(el => el.tagName);
        });
        assert.deepEqual(clipped, [], state + ' overflow at ' + width);
      }
    }

    async function details(id, inspectWidth = false, name = names[id]) {
      await click('Details for ' + name);
      const modal = page.getByRole('dialog');
      assert.equal(await page.evaluate(() => document.activeElement.id), 'detailTitle');
      const reference = modal.locator('details');
      assert.equal(await reference.evaluate(element => element.open), false);
      assert.ok(await modal.getByText('How we counted', { exact: true }).isVisible());
      assert.ok(await modal.getByText('What we checked', { exact: true }).isVisible());
      const result = await modal.locator('.detail-result').innerText();
      const more = reference.locator('summary');
      await more.press('Enter');
      assert.equal(await reference.evaluate(element => element.open), true);
      assert.ok((await reference.innerText()).includes(id));
      if (inspectWidth) await overflow('details');
      const fields = await modal.locator('dt').evaluateAll(nodes => Object.fromEntries(
        nodes.map(n => [n.textContent, n.nextElementSibling.textContent])
      ));
      fields.name = await modal.getByRole('heading').innerText();
      fields.result = result.replace(/\s+/g, ' ').trim();
      await click('Close', modal);
      return fields;
    }

    async function saveAndReopen(n) {
      const expectedTitle = await title();
      const notes = await page.locator('.note').allTextContents();
      const [download] = await Promise.all([page.waitForEvent('download'), click('Save a copy')]);
      assert.ok(await warnsOnClose());
      assert.equal(download.suggestedFilename(), 'KPI-dashboard.html');
      const file = path.join(tmp, 'browser-copy-' + n + '.html');
      await download.saveAs(file);
      assert.equal(await download.failure(), null);
      const copy = await fs.readFile(file, 'utf8');
      assert.ok(copy.replace(/\r\n/g, '\n').includes(notice), 'Saved copy must keep the MIT notice');
      assert.ok(await page.locator('#unsaved').isVisible());
      await click('Edit dashboard');
      await click('Cancel');
      assert.ok(await warnsOnClose());
      await click('I checked my copy');
      assert.equal(await warnsOnClose(), false);
      assert.equal(await button('Undo last edit').count(), 0);
      assert.equal(await page.locator('#unsaved').count(), 0);
      await open(file);
      assert.equal(await title(), expectedTitle);
      assert.deepEqual(await page.locator('.note').allTextContents(), notes);
      assert.equal(await page.locator('img').count(), 0);
      assert.equal(await page.evaluate(() => window.injected), undefined);
      assert.equal(await page.locator('#unsaved').count(), 0);
      assert.equal(await button('Undo last edit').count(), 0);
    }

    const original = await fs.readFile(asset, 'utf8');
    async function fixture(file, id, changes) {
      const block = /(<script id="dashboard-data" type="application\/json">)([^<]*)(<\/script>)/;
      const data = JSON.parse(original.match(block)[2]);
      const item = data.items.find(item => item.id === id);
      if ('value' in changes) delete item.meaning;
      Object.assign(item, changes);
      const payload = JSON.stringify(data).replace(/</g, '\\u003c');
      await fs.writeFile(file, original.replace(block, (_, start, sample, end) => start + payload + end));
    }
    await open(asset);
    assert.equal(await title(), 'How many requests came in?');
    assert.deepEqual(await numbers(), ['2', '6', '1']);
    assert.match(await cards.first().innerText(), /repair list/);
    assert.match(await cards.nth(1).innerText(), /5 times/);
    assert.match(await cards.nth(1).innerText(), /Numbers differ/);
    assert.match(await page.locator('#kind').innerText(), /Draft/);
    assert.equal(await page.getByText('Suggested rule', {exact:true}).count(), 0);
    const sample = JSON.parse(await page.locator('#dashboard-data').textContent());
    for (const [index, item] of sample.items.filter(item => !item.suggested).entries()) {
      const card = cards.nth(index);
      assert.equal(await card.locator('.next p').innerText(), item.action);
      assert.equal(await button('Details for ' + item.name, card).count(), 1);
    }
    const tops = await page.locator('.number').evaluateAll(nodes => nodes.map(node => node.getBoundingClientRect().top));
    assert.ok(Math.max(...tops) - Math.min(...tops) < 1, 'Keep values aligned in the desktop sample');
    await overflow('cards');
    const pending = page.getByRole('checkbox', {name:/Only show numbers to check/});
    await pending.focus();
    await page.keyboard.press('Space');
    assert.deepEqual(await numbers(), ['6', '1']);
    assert.equal(await cards.getByRole('button', {name:/^Details for /}).count(), 2);
    assert.equal(await cards.first().locator('.next p').innerText(), sample.items[1].action);
    assert.equal((await details('W1'))['Original value · Difference'], '6');
    assert.ok(await cards.first().locator('.next button').evaluate(button => button === document.activeElement));
    assert.equal(await button('Details for New requests').count(), 0);
    assert.match(await page.locator('.guidance').innerText(), /copies still include all/);
    await overflow('numbers to check');
    await click('Edit dashboard');
    assert.equal(await warnsOnClose(), false, 'Looking at settings must not trigger a warning');
    await click('Apply changes');
    assert.equal(await warnsOnClose(), false);
    assert.equal(await page.locator('#unsaved').count(), 0);
    assert.ok(await pending.isChecked());
    await click('Edit dashboard');
    const w2 = box('W2');
    const entered = field('My value', w2);
    assert.ok(await entered.isHidden());
    await button('Edit New requests', w2).press('Enter');
    assert.ok(await entered.isVisible());
    assert.equal(await warnsOnClose(), false);
    await entered.fill('0');
    assert.ok(await warnsOnClose());
    await entered.fill('');
    assert.equal(await warnsOnClose(), false);
    await show('S1').uncheck();
    assert.ok(await warnsOnClose());
    await click('Apply changes');
    assert.ok(await pending.isChecked());
    assert.deepEqual(await numbers(), ['6']);
    await click('Edit dashboard');
    await show('W1').uncheck();
    await click('Cancel');
    assert.ok(await pending.isChecked());
    await click('Edit dashboard');
    await click('Apply changes');
    await click('Undo last edit');
    assert.equal(await warnsOnClose(), false);
    assert.ok(await pending.isChecked());
    assert.deepEqual(await numbers(), ['6','1']);
    await click('Edit dashboard');
    for (const id of ['W1','S1']) await show(id).uncheck();
    await click('Apply changes');
    assert.equal(await pending.count(), 0);
    assert.deepEqual(await numbers(), ['2']);
    await click('Undo last edit');
    await pending.uncheck();
    assert.deepEqual(await numbers(), ['2','6','1']);
    for (const [width, height] of [[320,700],[390,844]]) {
      await page.setViewportSize({width, height});
      await click('Edit dashboard');
      for (const id of ['W2','S1']) {
        await expand(id);
        assert.ok(await field('My value', box(id)).evaluate(el => {
          const rect = el.getBoundingClientRect();
          return rect.top >= 0 && rect.bottom <= document.querySelector('form > .buttons').getBoundingClientRect().top;
        }), 'Opening ' + id + ' should reveal its input above the action buttons at ' + width);
        await click('Close ' + names[id], box(id));
      }
      await click('Cancel');
    }
    await page.setViewportSize({width:1440,height:900});
    const baseline = {};
    for (const [id, check, result] of [['W2', 'Match', '2'], ['W1', 'Difference', '6'], ['S1', 'Unverified', '1']]) {
      const info = baseline[id] = await details(id, id === 'W2');
      assert.equal(info['Original value · ' + check], result);
      assert.equal(info['Rule decision'], 'Pending');
      assert.ok(info['What we checked'] && info['How we counted'] && info.Unit);
    }
    assert.match(baseline.W2.result, /2 requests.*Checked/);
    assert.match(baseline.W1.result, /6 entries.*Numbers differ/);
    assert.match(baseline.S1.result, /1 task.*Needs a check/);

    await click('Edit dashboard');
    await overflow('editor');
    await field('Dashboard title').fill(' ');
    await click('Apply changes');
    assert.match(await status(), /title/i);
    await field('Dashboard title').fill('Discard this title');
    await expand('W2');
    await field('Display label', w2).fill('Website report');
    await click('Close Website report (New requests)', w2);
    assert.equal(await button('Edit Website report').count(), 1);
    await click('Edit Website report (New requests)', w2);
    await field('Display label', w2).fill('');
    await entered.fill('1'.repeat(25));
    await click('Close New requests', w2);
    await click('Apply changes');
    assert.match(await status(), /24/);
    assert.ok(await entered.isVisible());
    assert.ok(await entered.evaluate(el => el === document.activeElement));
    assert.equal(await entered.inputValue(), '1'.repeat(25));
    await entered.fill('12 requests');
    await click('Apply changes');
    assert.match(await status(), /number/i);
    await entered.fill('');
    for (const id of ['W1', 'W2', 'S1']) await show(id).uncheck();
    await click('Apply changes');
    assert.match(await status(), /at least 1/i);
    await click('Cancel');
    assert.equal(await title(), 'How many requests came in?');
    assert.deepEqual(await numbers(), ['2', '6', '1']);

    await click('Edit dashboard');
    await field('Dashboard title').fill('Morning review');
    await page.getByRole('combobox', { name: /^Layout/ }).selectOption('rows');
    await expand('W2');
    assert.ok(await button('Move up', w2).isDisabled());
    await entered.fill('0');
    await field('Display label', w2).fill('Incoming work');
    await field('Note', w2).fill(attack);
    await click('Move down', w2);
    await show('S1').uncheck();
    await click('Apply changes');
    assert.equal(await title(), 'Morning review');
    await click('Edit dashboard');
    await expand('W2');
    await entered.fill('67');
    await field('Note', w2).fill('Discard this note');
    await click('Move up', w2);
    await show('S1').check();
    await click('Apply changes');
    assert.deepEqual(await numbers(), ['67','6','1']);
    await click('Undo last edit');
    assert.ok(await warnsOnClose());
    assert.equal(await button('Undo last edit').count(), 0);
    assert.equal(await page.locator('.note').innerText(), attack);
    assert.ok(await page.locator('#unsaved').isVisible());
    await overflow('rows');
    for (const pass of [0, 1]) {
      if (pass) await saveAndReopen(pass);
      assert.deepEqual(await numbers(), ['6', '0']);
      assert.equal(await page.locator('.metrics.rows').count(), 1);
      assert.equal(await cards.nth(1).locator('h2').innerText(), 'Incoming work');
      assert.match(await cards.nth(1).innerText(), /My value · Unverified/);
      assert.doesNotMatch(await cards.nth(1).innerText(), /repair list/);
      assert.match(await cards.nth(1).locator('.next p').innerText(), /Compare your entry/);
      assert.doesNotMatch(await cards.nth(1).innerText(), /take these jobs/);
      const edited = await details('W2', false, 'Incoming work');
      assert.equal(edited['My value · Unverified'], '0');
      assert.equal(edited['Original value · Match'], '2');
      assert.match(edited.result, /Original.*2 requests.*Checked/);
    }

    await click('Edit dashboard');
    assert.equal(await show('S1').isChecked(), false);
    await show('S1').check();
    await expand('W2');
    await entered.fill('');
    await click('Move up', w2);
    await click('Apply changes');
    await saveAndReopen(2);
    assert.equal(await cards.first().locator('.next p').innerText(), sample.items[0].action);
    assert.equal(await page.locator('.note').innerText(), attack);
    assert.deepEqual(await numbers(), ['2', '6', '1']);
    for (const [id, info] of Object.entries(baseline))
      assert.deepEqual(await details(id, false, id === 'W2' ? 'Incoming work' : names[id]), info);
    assert.equal(await fs.readFile(asset, 'utf8'), original);

    const empty = path.join(tmp, 'browser-empty.html');
    await fixture(empty, 'W2', { value: 'No eligible records' });
    await open(empty);
    assert.equal((await numbers())[0], 'No eligible records');
    await click('Edit dashboard');
    await expand('W2');
    assert.ok(await entered.isDisabled());
    await click('Cancel');
    const versions = path.join(tmp, 'versions.html');
    await fixture(versions, 'W2', { approval:'Approved' });
    await open(versions);
    assert.doesNotMatch(await page.locator('#kind').innerText(), /Draft/);
    assert.equal(await cards.first().getByText('Suggested rule').count(), 0);
    assert.equal(await cards.getByText('Suggested rule').count(), 2);
    await fixture(versions, 'W1', { id: 'W2', version: '2' });
    await open(versions);
    assert.match(await cards.first().innerText(), /Version 1/);
    assert.match(await cards.nth(1).innerText(), /Version 2/);
    await click('Edit dashboard');
    assert.equal(await box('Website report · W2 · Version 2').count(), 1);
    await click('Cancel');

    await fixture(versions, 'W1', { name:'New  requests' });
    await open(versions);
    assert.match((await details('W1', false, 'New requests · W1')).result, /6 entries/);
    assert.match((await details('W2', false, 'New requests · W2')).result, /2 requests/);
    await fixture(versions, 'W1', { label:'  New   requests ' });
    await open(versions);
    assert.match((await details('W1', false, 'New requests · W1')).result, /6 entries/);
    assert.match((await details('W2', false, 'New requests · W2')).result, /2 requests/);
    await fixture(versions, 'W1', {label:'Stock\ncount', note:'First\r\nSecond'});
    await open(versions);
    await click('Edit dashboard');
    await expand('W1');
    assert.equal(await field('Display label', box('W1')).inputValue(), 'Stock count');
    assert.equal(await warnsOnClose(), false);
    await click('Apply changes');
    assert.equal(await warnsOnClose(), false);
    assert.equal(await button('Undo last edit').count(), 0);
    const view = id => button('View values for ' + names[id]);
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
      assert.match(await cards.first().innerText(), /Latest · Checked/);
      await overflow(example + ' charts');
      const tops = await cards.locator('svg').evaluateAll(charts => charts.map(chart => chart.getBoundingClientRect().top));
      assert.ok(Math.max(...tops) - Math.min(...tops) < 1, 'Align side-by-side charts for ' + example);
    }

    await openExample('service', ['1200', '350', '120']);
    await view('P1').click();
    await checkHistory(['500', '650', '580', '850', '1000', '1200']);

    await openExample('store', ['90', '1600', '60']);
    assert.equal(await pending.count(), 0);
    assert.match(await cards.first().innerText(), /Up 20 orders from May 2026/);
    assert.match(await cards.nth(2).innerText(), /Down 10 percentage points from May 2026/);
    const orders = ['32', '55', '40', '72', '70', '90'];
    assert.equal(await view('E1').locator('rect').count(), 6);
    await view('E1').press('Enter');
    await overflow('history');
    await checkHistory(orders);
    assert.ok(await view('E1').evaluate(el => el === document.activeElement));
    await click('Edit dashboard');
    await page.getByRole('combobox', { name: /^Layout/ }).selectOption('rows');
    await expand('E1');
    await expand('E3');
    await chart('E1').selectOption('line');
    await chart('E3').selectOption('none');
    await field('My value', box('E1')).fill('0');
    await click('Apply changes');
    await saveAndReopen(3);
    assert.deepEqual(await numbers(), ['0', '1600', '60']);
    assert.doesNotMatch(await cards.first().innerText(), /Up 20 orders/);
    assert.equal(await cards.locator('svg').count(), 1);
    assert.equal(await view('E1').count(), 0);
    await click('Details for Paid orders');
    await checkHistory(orders);
    await click('Edit dashboard');
    await expand('E1');
    await field('My value', box('E1')).fill('');
    await click('Apply changes');
    await saveAndReopen(4);
    assert.deepEqual(await numbers(), ['90', '1600', '60']);
    assert.match(await cards.first().innerText(), /Up 20 orders/);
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
    await expand('W2');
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
    await click('Details for Subscription fees collected');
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
    assert.match(photos['What we checked'], /2 of 3/);
    assert.equal(exportResult['Original value · Unverified'], 'Unknown');
    await click('Edit dashboard');
    await expand('I3');
    assert.match(await box('I3').innerText(), /Unit · %/);
    await click('Cancel');
    assert.match(exportResult['How we counted'], /readable/i);
    for (const info of [items, photos, exportResult]) assert.equal(info['Rule decision'], 'Pending');
    async function checkInventory() {
      assert.deepEqual(await numbers(), ['3', '66.7', 'Unknown']);
      assert.equal(await cards.locator('svg').count(), 0);
      // Check the embedded data too. Hiding a field does not remove it from a download.
      const payload = JSON.parse(await page.locator('#dashboard-data').textContent());
      assert.doesNotMatch(JSON.stringify(payload), /Cosmos DB|snapshot\.json|photoRefs|requestLog|\bpine\b/i);
    }
    await checkInventory();
    await pending.check();
    assert.deepEqual(await numbers(), ['Unknown']);
    assert.deepEqual(await details('I3'), exportResult);
    await pending.uncheck();
    await display('charts');
    await pending.check();
    await saveAndReopen(9);
    assert.equal(await pending.isChecked(), false);
    await checkInventory();
    assert.match(await cards.first().innerText(), /2 comparable periods/);
    assert.deepEqual(await details('I3'), exportResult);

    if (process.env.STUDIO_EXAMPLE) {
      await open(process.env.STUDIO_EXAMPLE);
      await overflow('studio');
      assert.deepEqual(await numbers(), ['1', '2', '1']);
      assert.equal(await cards.locator('svg').count(), 3);
      assert.match((await details('L2'))['What we checked'], /2025-06-03/);
      console.log('Studio daily dashboard passed.');
    }

    // Build a second page from the library and verify the saved copy contains the layout.
    await open(asset);
    await click('Add page');
    await field('Page name').fill(' overview ');
    await click('Create page');
    assert.match(await page.getByRole('alert').innerText(), /in use/);
    await field('Page name').fill('Repairs');
    await click('Create page');
    assert.equal(await cards.count(), 0);
    await click('Add KPI');
    await overflow('library');
    await click('Add Jobs waiting');
    assert.deepEqual(await numbers(), ['4']);
    await click('Edit Jobs waiting');
    const waiting = box('Jobs waiting');
    await waiting.getByRole('combobox', {name:/^Width/}).selectOption('wide');
    await chart('Jobs waiting').selectOption('line');
    await click('Apply changes');
    assert.equal(await cards.locator('circle').count(), 4);
    await click('Page options');
    await field('Page name').fill('Workshop');
    await page.getByLabel('Open this page first').check();
    await click('Apply changes');
    await saveAndReopen(10);
    assert.equal(await button('Workshop').getAttribute('aria-current'), 'page');
    assert.equal(await page.locator('.card.wide circle').count(), 4);
    await click('Edit Jobs waiting');
    await waiting.getByLabel('Remove from page').check();
    await click('Apply changes');
    assert.equal(await cards.count(), 0);
    await click('Add KPI');
    await click('Add Jobs waiting');
    assert.deepEqual(await numbers(), ['4']);
    await click('Page options');
    await page.locator('#picker summary').click();
    await click('Move numbers and remove page');
    assert.deepEqual(await numbers(), ['2','6','1','4']);
    await click('Undo last edit');
    assert.deepEqual(await numbers(), ['4']);
    await click('Overview');
    await click('Edit Website report');
    await box('W1').getByRole('combobox', {name:/^Page/}).selectOption('Workshop');
    await click('Apply changes');
    assert.deepEqual(await numbers(), ['6','4']);
    await click('Overview');
    await click('Edit New requests');
    await click('Move down', w2);
    await click('Apply changes');
    assert.deepEqual(await numbers(), ['1','2']);
    await click('Workshop');
    assert.deepEqual(await numbers(), ['6','4']);

    async function createKPI(name) {
      await click('Add KPI');
      await click('Create a KPI');
      await field('KPI name').fill(name);
      await field('Unit').fill('orders');
      await field('What should we count?').fill(attack);
      await field('Sample value (optional)').fill('zero');
      await click('Add to page');
      assert.match(await page.getByRole('alert').innerText(), /number/);
      await field('Sample value (optional)').fill('0');
      await click('Add to page');
      assert.equal((await numbers()).at(-1), '0');
      assert.equal(await page.evaluate(() => window.injected), undefined);
    }
    async function chooseSource() {
      await click('Set up live data');
      await page.getByRole('combobox', {name:/^Hosting/}).selectOption('gcp');
      for (let i = 0; i < 3; i++) await click('Next');
      await page.locator('#picker summary').click();
    }
    await createKPI('Phones');
    await chooseSource();
    await page.getByRole('combobox', {name:/^Phones/}).selectOption('logs');
    await page.keyboard.press('Escape');
    await click('Undo last edit');
    await createKPI('Shipments');
    await chooseSource();
    assert.equal(await page.getByRole('combobox', {name:/^Shipments/}).inputValue(), '');
    await page.getByRole('combobox', {name:/^Main source/}).selectOption('unsure');
    await click('Review plan');
    assert.match(await page.getByRole('dialog').innerText(), /draft/);
    await overflow('draft plan');
    const [draft] = await Promise.all([page.waitForEvent('download'), click('Save setup plan')]);
    assert.ok(JSON.parse(await fs.readFile(await draft.path(), 'utf8')).items.every(item => item.source === 'unsure'));
    const request = page.getByRole('dialog').locator('.prompt');
    assert.match(await request.innerText(), /one question at a time/);
    assert.doesNotMatch(await request.innerText(), /Shipments|Phones|window.injected/);
    await click('Back to dashboard');
    await chooseSource();
    await page.getByRole('combobox', {name:/^Main source/}).selectOption('endpoint');
    await click('Review plan');
    await page.getByText('Check each number', {exact:true}).click();
    assert.match(await page.getByRole('dialog').innerText(), /Shipments/);
    const [plan] = await Promise.all([page.waitForEvent('download'), click('Save setup plan')]);
    assert.match(await request.innerText(), /check one total against my records/);
    assert.doesNotMatch(await request.innerText(), /Shipments|Phones|window.injected/);
    await request.focus();
    assert.equal(await page.evaluate(() => window.getSelection().toString()), await request.innerText());
    await overflow('optional live dashboard help');
    const text = await fs.readFile(await plan.path(), 'utf8');
    assert.doesNotMatch(text, /window.injected|Phones|entered|note|series/);
    const setup = JSON.parse(text);
    assert.equal(setup.host, 'gcp');
    assert.equal(setup.items.length, 5);
    assert.ok(setup.items.every(item => item.source === 'endpoint'));
    assert.equal(setup.items.find(item => item.id === 'R1').chart, 'line');
    await click('Back to dashboard');
    await saveAndReopen(11);
    await click('Details for Shipments');
    assert.match(await page.getByRole('dialog').innerText(), /window.injected/);
    assert.equal(await page.evaluate(() => window.injected), undefined);
    await page.keyboard.press('Escape');

    await openExample('store', ['90', '1600', '60']);
    assert.match(await button('Add KPI').innerText(), /2 new/);
    await click('Add page');
    await field('Page name').fill('Customer care');
    await click('Create page');
    await click('Add KPI');
    const picker = page.getByRole('dialog');
    await overflow('new suggestions');
    await picker.getByText('How do I get suggestions for new pages?', {exact:true}).click();
    assert.match(await picker.locator('.prompt').innerText(), /whenever we change a page/);
    await overflow('continual page review help');
    assert.match(await picker.innerText(), /New suggestions[\s\S]*Returns[\s\S]*Ready to try[\s\S]*Needs setup[\s\S]*Other numbers/);
    await click('Add Returns awaiting refund');
    assert.deepEqual(await numbers(), ['3']);
    assert.match(await button('Add KPI').innerText(), /1 new/);
    await click('Undo last edit');
    assert.equal(await cards.count(), 0);
    assert.match(await button('Add KPI').innerText(), /2 new/);
    await click('Add KPI');
    await click('Add Returns awaiting refund');
    await saveAndReopen(12);
    assert.deepEqual(await numbers(), ['90', '1600', '60']);
    await click('Customer care');
    assert.equal((await details('R1', false, 'Returns awaiting refund'))['Rule decision'], 'Pending');
    await click('Add KPI');
    assert.equal(await button('Add Returns awaiting refund').count(), 0);
    await click('Add Average time to refund');
    assert.deepEqual(await numbers(), ['3', 'Unknown']);
    assert.doesNotMatch(await button('Add KPI').innerText(), /new/);
    assert.deepEqual(errors, []);
    console.log('Offline checks passed at 4 widths with 3 display choices, 12 saved copies, pages, new suggestions, KPI library and setup export.');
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
