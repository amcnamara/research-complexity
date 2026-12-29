// Optional browser checks for the assembled public atlas, including the frozen viewer.
const { test } = require('node:test');
const assert = require('node:assert/strict');
const { execFileSync } = require('node:child_process');
const { mkdtempSync, rmSync } = require('node:fs');
const { tmpdir } = require('node:os');
const { join } = require('node:path');
const { pathToFileURL } = require('node:url');
const puppeteer = require('puppeteer');

test('follow public atlas bookmarks, short lists and evidence links', async t => {
  const dir = mkdtempSync(join(tmpdir(), 'atlas-check-'));
  t.after(() => rmSync(dir, { recursive: true, force: true }));
  const html = join(dir, 'index.html');
  execFileSync('python3', ['-B', 'research/dashboard.py', html], { cwd: join(__dirname, '..') });
  const browser = await puppeteer.launch({ executablePath: process.env.CHROME_BIN });
  t.after(() => browser.close());
  const page = await browser.newPage();
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));
  const count = selector => page.$$eval(selector, rows => rows.length);
  async function open(hash, selector) {
    await page.evaluate(hash => { location.hash = hash; }, hash);
    await page.waitForSelector('#content ' + selector);
    assert.equal(await count('#content a a, #content [href*="undefined"]'), 0, hash);
  }

  const sha = 'd27f426d35af5163930612aee2e0b325535e9bec';
  await page.goto(pathToFileURL(html).href + '#work/rep-dec25/cr-late');
  await page.waitForSelector('.work-sources');
  const commits = await page.$$eval('.work-item a.commit-id', links =>
    links.map(a => [a.textContent, a.title, a.href]));
  assert.deepEqual(commits, Array(2).fill([
    sha.slice(0, 9), sha, 'https://github.com/amcnamara/research-complexity/commit/' + sha
  ]));
  assert.equal(await count('.evidence-files a[title]'), 7);

  await open('#tree', '.focus-grid');
  assert.ok(await page.evaluate(() => {
    const cards = [...document.querySelectorAll('.focus-card')];
    const live = cards.some(card => card.querySelector('.program-badge.active'));
    return cards.length && (live || cards.length <= 4) && cards.every(card =>
      card.querySelector(live ? '.program-badge.active' : '.program-badge.paused') &&
      card.querySelectorAll('.quick-branch').length <= 5);
  }));
  await open('#tree/all', '.focus-card .program-badge.stopped');
  assert.equal(await count('.focus-card .program-badge.archived'), 0);
  const stopped = await page.$$eval('.focus-card .program-badge.stopped', badges =>
    badges.map(b => b.closest('.focus-card').querySelector('.map-heading').hash.split('/').pop()).sort());
  assert.deepEqual(stopped, ['algebraic-complexity', 'ppad', 'uniformity-logic']);
  assert.equal(await count('.focus-card:has(.program-badge.stopped) .run-blocked'), 1);
  await page.select('#research-program', 'nonmonotone-computation');
  await page.waitForSelector('.branch-grid');
  assert.ok(await page.$$eval('.branch-grid ul', rows =>
    rows.length > 0 && rows.every(list => list.children.length <= 5)));

  await open('#proof-paths', '#claim-search');
  await page.type('#claim-search', 'complete spectrum');
  await page.click('#question-list a[href="#proof-paths/uniformity-logic/decision"]');
  await page.waitForSelector('.claim-focus');
  assert.equal(await count('.claim-focus'), 1);
  assert.equal(await count('.claim-rail a[aria-current]'), 1);
  assert.equal(await count('#claim-work li'), 5);
  await page.click('#claim-work .show-more');
  assert.equal(await count('#claim-work li'), 10);
  await open('#proof-history', '.route-list');
  assert.equal(await count('.route-list li'), 5);

  await open('#tree/representation-complexity', '.archive-page .program-badge.archived');
  await open('#connections/representation-complexity', '.graph-hub');
  assert.equal(await page.$eval('#research-program', e => e.value), 'representation-complexity');
  await open('#archive', '.archive-card');
  assert.equal(await count('.archive-card .program-badge.stopped'), stopped.length);
  for (const id of ['representation-complexity', 'information-transport', 'structural-barriers']) {
    assert.equal(await count(`.archive-card:has(a[href="#archive/program/${id}"]) .program-badge.archived`), 1);
  }
  await page.click('a[href="#archive?kind=Blocked&browse=1"]');
  await page.waitForSelector('#archive-rows a[href="#archive/sprint/dec19-rp-sampling"]');
  assert.equal(await count('#archive-rows a[href="#archive/sprint/logic3-dec28"]'), 1);
  await page.click('#archive-rows a[href="#archive/sprint/dec19-rp-sampling"]');
  await page.waitForSelector('.stop-details .commit-id');
  assert.equal(await page.$eval('.run-blocked', e => e.textContent), 'Blocked by model guardrails');
  await open('#archive/sprint/logic3-dec28', '.branch-grid');
  assert.match(await page.$eval('.stop-details', e => e.textContent), /21:42:26 UTC/);
  assert.equal(await count('.branch-grid .map-node.park'), 12);
  await open('#tree/uniformity-logic', '.program-set .run-blocked');
  assert.equal(await page.$eval('.program-set .program-badge', e => e.textContent), 'Stopped');
  await open('#archive', '.archive-card');
  await page.type('#treeq', 'cr-late');
  assert.equal(await count('#archive-rows a[href="#work/rep-dec25/cr-late"]'), 1);
  await open('#archive/sprint/iterations', '[data-iteration="37"]');
  await page.click('[data-iteration="37"]');
  assert.equal(await count('#archive-rows li'), 3);
  await open('#decision/physical-computation', '.live-card');
  assert.equal(await count('.live-card a[href^="#decision/"]'), 6);
  for (const [hash, selector] of [['#evidence/uniform-witness/0', '#passage'],
                                  ['#evidence/split-receiver-window/1', '#full-evidence']]) {
    await open(hash, selector);
    const href = await page.$eval('#content .sub .commit-id', a => a.href);
    const revision = href.split('/commit/')[1];
    assert.match(revision, /^[a-f0-9]{40}$/);
    assert.equal(await count('#content .sub a[href*="/blob/' + revision + '/"]'), 1);
  }
  await open('#archive/sprint/information-timing', '.featured-directions');
  await page.click('.featured-directions summary');
  await page.click('.featured-directions a');
  await page.waitForSelector('.crumb a[href="#archive/sprint/information-timing"]');

  await page.setViewport({ width: 1280, height: 900 });
  await open('#highlights', '.hl-grid');
  assert.deepEqual(await page.$$eval('.highlights h2', headings => headings.map(h => h.textContent)),
    ['Featured results']);
  assert.equal(await count('.hl-feature .hl-star'), 3);
  assert.ok(await count('.hl-card:not(.hl-feature) .hl-star') > 0);
  assert.ok(await page.$eval('.hl-grid', grid => {
    const cards = [...grid.children];
    return cards.every((card, i) => i < 3 ? card.offsetWidth === grid.clientWidth :
      card.offsetWidth < grid.clientWidth / 2 &&
      (i % 2 || card.offsetTop === cards[i - 1].offsetTop));
  }));
  await page.setViewport({ width: 390, height: 844 });
  assert.ok(await page.$eval('.hl-grid', grid =>
    [...grid.children].every(card => card.offsetWidth === grid.clientWidth)));
  await open('#proof-paths/uniformity-logic/decision', '.claim-focus');
  assert.equal(await count('.claim-rail[open]'), 0);
  assert.ok(await page.evaluate(() => document.body.scrollWidth <= innerWidth));
  assert.deepEqual(errors, []);
});
