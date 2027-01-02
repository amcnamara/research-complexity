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
  const cardIds = () => page.$$eval('.focus-card .map-heading', links =>
    links.map(a => a.hash.split('/').pop()));
  const programs = await cardIds();
  const expected = await page.evaluate(() => {
    const visible = library.programs.filter(p => ['active', 'paused', 'stopped'].includes(p.status));
    const latest = p => {
      const runs = library.runs.filter(r => r.program === p.id && r.run);
      const active = runs.filter(r => ['accepting', 'draining'].includes(r.status));
      return (active.length ? active : runs).map(r => r.stopped_at || r.as_of).sort().at(-1);
    };
    const ids = group => group.sort((a, b) => latest(b).localeCompare(latest(a))).map(p => p.id);
    return [...ids(visible.filter(p => p.status === 'active')), ...ids(visible.filter(p => p.status !== 'active'))];
  });
  assert.deepEqual(programs, expected);
  assert.deepEqual(await page.$$eval('#research-program option', options =>
    options.map(o => o.value)), ['', ...programs]);
  assert.equal(await count('.program-tabs, .graph-window, a[href^="#connections"]'), 0);
  assert.ok(await page.$$eval('.focus-card', cards =>
    cards.every(card => card.querySelectorAll('.quick-branch').length <= 5)));
  assert.match(await page.$eval('.program-badge.paused', el => getComputedStyle(el, '::before').content), /⏸/);
  const stopped = await page.$$eval('.focus-card .program-badge.stopped', badges =>
    badges.map(b => b.closest('.focus-card').querySelector('.map-heading').hash.split('/').pop()).sort());
  assert.deepEqual(stopped, ['algebraic-complexity', 'ppad', 'uniformity-logic']);
  // A stopped program can have a completed sprint after an older blocked one.
  const currentBlocked = await page.evaluate(ids => ids.filter(id => library.runs
    .filter(r => r.program === id && r.run)
    .sort((a, b) => (b.stopped_at || b.as_of).localeCompare(a.stopped_at || a.as_of))[0]?.status === 'blocked'), stopped);
  assert.equal(await count('.focus-card:has(.program-badge.stopped) .run-blocked'), currentBlocked.length);
  await page.select('#research-program', 'nonmonotone-computation');
  await page.waitForSelector('.branch-grid');
  assert.ok(await page.$$eval('.branch-grid ul', rows =>
    rows.length > 0 && rows.every(list => list.children.length <= 5)));
  const branch = await page.$eval('.branch-grid .map-heading', a => a.hash);
  await open(branch.replace('#investigation/', '#connections/nonmonotone-computation/'), '#investigation-work');
  assert.equal(await page.evaluate(() => location.hash), branch);
  await open('#connections', '.focus-grid');
  assert.equal(await page.evaluate(() => location.hash), '#tree');
  assert.deepEqual(await cardIds(), programs);
  await open('#connections/nonmonotone-computation', '.branch-grid');
  assert.equal(await page.evaluate(() => location.hash), '#tree/nonmonotone-computation');
  await page.select('#research-program', '');
  await page.waitForSelector('.focus-grid');
  assert.deepEqual(await cardIds(), programs);
  await page.select('#research-program', 'nonmonotone-computation');
  await page.waitForSelector('.branch-grid');
  await open('#tree/all', '.focus-grid');
  assert.deepEqual(await cardIds(), programs);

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

  await open('#connections/representation-complexity', '.archive-page .program-badge.archived');
  assert.equal(await page.evaluate(() => location.hash), '#tree/representation-complexity');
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
  await open('#tree/uniformity-logic', '.program-set');
  assert.equal(await count('.program-set .run-blocked'), Number(currentBlocked.includes('uniformity-logic')));
  assert.equal(await count('.program-set a[href="#archive/sprint/logic3-dec28"]'), 1);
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
  assert.equal(await count('.hl-feature .hl-star'), 5);
  assert.ok(await count('.hl-card:not(.hl-feature) .hl-star') > 0);
  assert.ok(await page.$eval('.hl-grid', grid => {
    const cards = [...grid.children];
    return cards.every((card, i) => i < 5 ? card.offsetWidth === grid.clientWidth :
      card.offsetWidth < grid.clientWidth / 2 &&
      (i % 2 || card.offsetTop === cards[i - 1].offsetTop));
  }));
  await page.setViewport({ width: 390, height: 844 });
  assert.ok(await page.$eval('.hl-grid', grid =>
    [...grid.children].every(card => card.offsetWidth === grid.clientWidth)));
  for (const [id, ticket, paper] of [
    ['unique-disjointness', 'mixtures-jan01/om-check-partition', 'UniqueDisjointness'],
    ['maximal-binary-matrices', 'mixtures-jan01/om-check-count', 'MaximalBinaryMatrices'],
    ['simultaneous-readings', 'query-lower-dec31/ql-check-build', 'SimultaneousReadings'],
    ['objective-mixtures', 'clique-cut-jan02/cc-check', null],
  ]) {
    await open('#highlights/' + id, '.hl-detail a[href="#work/' + ticket + '"]');
    assert.equal(await count('.hl-detail a[href$="dashboard.rank-attribution.md"]'), 1);
    if (paper) {
      assert.equal(await count('.hl-actions .hl-paper:not(.hl-draft)[href$="preprints/' + paper + '.pdf"]'), 1);
    } else {
      assert.equal(await count('.hl-actions .hl-paper'), 0);
      assert.equal(await page.$eval('.hl-actions', e => e.textContent), 'Evidence only');
    }
    assert.ok(await page.evaluate(() => document.body.scrollWidth <= innerWidth), id);
  }
  await open('#proof-paths/uniformity-logic/decision', '.claim-focus');
  assert.equal(await count('.claim-rail[open]'), 0);
  assert.ok(await page.evaluate(() => document.body.scrollWidth <= innerWidth));

  // Keep the concurrent sprint case reproducible after the public snapshots close.
  await page.evaluate(() => {
    programsById.get('geometric-complexity').status = 'active';
    library.runs.filter(r => r.program === 'geometric-complexity' && ['accepting', 'draining'].includes(r.status))
      .forEach(r => { r.status = 'ended'; });
    library.runs.find(r => r.run === 'cancellation-dec30').status = 'accepting';
    library.runs.find(r => r.run === 'mixed-faces-dec30').status = 'draining';
  });
  await open('#tree', '.focus-grid');
  const geometry = '.focus-card:has(.map-heading[href="#tree/geometric-complexity"])';
  assert.equal(await count(geometry), 1);
  assert.match(await page.$eval(geometry + ' .map-objective', el => el.textContent), /cost of mixed faces/i);
  const sprints = ['cancellation-dec30', 'mixed-faces-dec30'];
  for (const id of sprints) assert.equal(await count(geometry + ' a[href="#archive/sprint/' + id + '"]'), 1);
  await open('#tree/geometric-complexity', '.program-set');
  assert.deepEqual(await page.$$eval('.program-set h2', els => els.map(el => el.textContent)),
    ['Geometry and Topology of Computation']);
  for (const id of sprints) assert.ok(await count('.branch-grid a[href^="#investigation/' + id + '/"]'));
  await page.evaluate(() => { library.runs.find(r => r.run === 'mixed-faces-dec30').status = 'ended'; });
  await open('#tree', '.focus-grid');
  await open('#tree/geometric-complexity', '.program-set');
  assert.equal(await count('.program-set a[href="#archive/sprint/mixed-faces-dec30"]'), 1);
  assert.equal(await count('.branch-grid'), 1);
  assert.deepEqual(errors, []);
});
