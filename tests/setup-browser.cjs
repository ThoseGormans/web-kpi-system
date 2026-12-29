// Run with node tests/setup-browser.cjs [python executable]. All requests stay offline.
const assert = require('node:assert/strict');
const {spawnSync} = require('node:child_process');
const {readFile} = require('node:fs/promises');
const path = require('node:path');
const {pathToFileURL} = require('node:url');
const {chromium} = require('playwright');

function render(plan, value) {
  const result = spawnSync(process.argv[2] || 'python', [
    '-B', path.join(__dirname, 'setup_fixture.py'), value
  ], {input:plan, encoding:'utf8', timeout:10000, windowsHide:true});
  if (result.error) throw result.error;
  assert.equal(result.status, 0, result.stderr);
  return JSON.parse(result.stdout);
}

async function run() {
  const browser = await chromium.launch({executablePath:process.env.DASHBOARD_BROWSER, headless:true});
  try {
    const context = await browser.newContext({offline:true, acceptDownloads:true});
    const page = await context.newPage();
    page.setDefaultTimeout(6000);
    const errors = [];
    page.on('pageerror', error => errors.push(error.message));
    const click = name => page.getByRole('button', {name, exact:true}).click();
    const select = (name, label) => page.getByRole('combobox', {name}).selectOption({label});
    const readings = target => target.locator('.number').allTextContents();
    const sample = path.resolve(__dirname, '../skills/web-kpi-system/assets/dashboard.html');
    await page.goto(pathToFileURL(sample).href);
    await click('Add page');
    await page.getByLabel('Page name').fill('Support');
    await click('Create page');
    await click('Add KPI');
    await click('Move here Missing request');
    await click('Edit Missing request');
    const item = page.getByRole('group', {name:'Missing request'});
    await item.getByLabel('My value').fill('987654');
    await item.getByLabel('Note').fill('Offline-only reminder');
    await click('Apply changes');
    assert.deepEqual(await readings(page), ['987654']);

    await click('Set up live data');
    await select('Hosting', 'Vercel');
    await click('Next');
    await select('Who can see it', 'Only me');
    await click('Next');
    await select('Update schedule', 'When I open the dashboard');
    await click('Next');
    await select('Main source', 'Microsoft Azure');
    await page.getByText('Choose a different source for a KPI', {exact:true}).click();
    await select('Missing request', 'Activity logs');
    await click('Review plan');
    const [download] = await Promise.all([page.waitForEvent('download'), click('Save setup plan')]);
    assert.equal(download.suggestedFilename(), 'KPI-setup.json');
    const help = page.getByRole('dialog');
    assert.match(await help.innerText(), /Nothing has been published or connected/);
    assert.match(await help.innerText(), /using my current setup/);
    assert.doesNotMatch(await help.innerText(), /987654|Offline-only reminder|Missing request|Support/);
    const plan = await readFile(await download.path(), 'utf8');
    assert.doesNotMatch(plan, /987654|Offline-only reminder/);

    // Intercept the complete request. No server is listening and no network is needed.
    const url = 'https://dashboard.test/';
    let response = render(plan, '17');
    assert.equal(response.status, 200);
    assert.doesNotMatch(response.body, /987654|Offline-only reminder|shop-42/);
    const view = await context.newPage();
    view.on('pageerror', error => errors.push(error.message));
    await view.route(url, route => route.fulfill(response));
    const loaded = await view.goto(url);
    assert.match(loaded.headers()['cache-control'], /no-store/);
    assert.deepEqual(await readings(view), ['17', '21']);
    assert.equal(await view.getByRole('button', {name:/^(Edit|Add KPI|Set up live data)/}).count(), 0);
    const support = view.getByRole('button', {name:'Support', exact:true});
    await support.click();
    assert.deepEqual(await readings(view), ['0']);
    response = render(plan, '18');
    await Promise.all([view.waitForEvent('load'), view.getByRole('button', {name:'Refresh'}).click()]);
    assert.equal(await support.getAttribute('aria-current'), 'page');
    assert.deepEqual(await readings(view), ['0']);
    await view.getByRole('button', {name:'Overview', exact:true}).click();
    assert.deepEqual(await readings(view), ['18', '21']);

    const changed = JSON.parse(plan);
    changed.items.find(item => item.id === 'S1').source = 'gcp';
    response = render(JSON.stringify(changed), '18');
    assert.equal((await view.reload()).status(), 403);
    assert.deepEqual(await readings(view), []);
    assert.deepEqual(errors, []);
    console.log('Browser setup passed. Two pages, grouped reads, refreshed totals and denied source change.');
  } finally {
    await browser.close();
  }
}

run().catch(error => { console.error(error); process.exitCode = 1; });
