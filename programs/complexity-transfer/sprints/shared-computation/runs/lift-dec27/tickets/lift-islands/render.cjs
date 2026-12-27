// Run from the repository root. Compare literal source with the dashboard
// Markdown and KaTeX builds, including expressions that a parser might skip.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const {md, context, check} = require(path.resolve('graph/github_math.cjs'));

function inspect(file) {
  const src = fs.readFileSync(path.join(__dirname, file), 'utf8');
  const title = src.split('\n')[0];
  assert.ok(title.startsWith('# '));
  assert.equal(src.split(title).length, 2, 'repeated title in ' + file);
  const prose = src.replace(/```(?!math)[a-z]+\n[\s\S]*?\n```/g, '');
  const lines = prose.split('\n').filter(s => s.length > 100 || s.startsWith('## '));
  assert.equal(new Set(lines).size, lines.length, 'repeated passage in ' + file);
  const pattern = /```math\n([\s\S]*?)\n```|\$`([^`$\n]+)`\$|\$([^$`\n]+)\$/g;
  const expected = [...prose.matchAll(pattern)].map(m => [!!m[1], m[1] || m[2] || m[3]]);
  assert.ok(!/[$\\]|``/.test(prose.replace(pattern, '')), 'stray TeX delimiters in ' + file);
  const html = md.render(src);
  const actual = [...html.matchAll(/<(span|div) data-tex>([\s\S]*?)<\/\1>/g)]
    .map(m => [m[1] === 'div', m[2].trim().replaceAll('&lt;', '<').replaceAll('&gt;', '>').replaceAll('&amp;', '&')]);
  assert.deepEqual(actual, expected, file);
  assert.equal(check(file, src), expected.length);
  const rendered = actual.map(([displayMode, tex]) =>
    context.katex.renderToString(tex, {displayMode, throwOnError: true,
      strict: 'ignore', output: 'mathml'})
      .split('<annotation')[0].replace(/<[^>]+>/g, '').replace(/\s/g, ''));
  assert.ok(rendered.every(Boolean));
  if (file === 'boxes.md') {
    assert.equal(src.split('On the centered lattice ').length, 2);
    assert.ok(src.split('\n')[6].startsWith(
      'On the centered lattice $`x\\equiv t\\pmod 2`$ with steps $`(\\pm1,1)`$, independently'));
    assert.deepEqual(rendered.slice(0, 2), ['x≡t(mod2)', '(±1,1)']);
    console.log('lattice and steps', ...rendered.slice(0, 2));
  }
  console.log(file, 'literal, parsed and rendered expressions', actual.length);
}

for (const file of fs.readdirSync(__dirname).sort()) {
  if (file.endsWith('.md')) inspect(file);
}
