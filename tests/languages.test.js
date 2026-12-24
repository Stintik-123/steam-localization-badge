const { test } = require('node:test');
const assert = require('node:assert/strict');
const vm = require('node:vm');
const fs = require('node:fs');
const context = vm.createContext({});
vm.runInContext(fs.readFileSync('languages.js', 'utf8'), context);
const evaluate = expression => vm.runInContext(expression, context);

test('includes the Decky languages and locale variants', () => {
  assert.equal(evaluate('Object.keys(SLB_LANGUAGES).length'), 30);
  assert.equal(evaluate("resolveLanguage('auto', 'pt-BR')"), 'pt-BR');
  assert.equal(evaluate("resolveLanguage('auto', 'es-MX')"), 'es-419');
  assert.equal(evaluate("resolveLanguage('auto', 'zh-Hant')"), 'zh-TW');
  assert.equal(evaluate("resolveLanguage('auto', 'en-US')"), 'uk');
  assert.equal(evaluate("resolveLanguage('auto', 'nb-NO')"), 'no');
  assert.equal(evaluate("resolveLanguage('auto', 'ru-RU')"), 'ru');
  assert.equal(evaluate("resolveLanguage('auto', 'ru')"), 'ru');
  assert.equal(evaluate("resolveLanguage('ru', 'uk-UA')"), 'ru');
});
test('each language has an included flag asset', () => {
  const flags = evaluate('Object.values(SLB_LANGUAGES).map(x => x.flag)');
  for (const flag of flags) assert.ok(fs.existsSync(`flags/${flag}.svg`), flag);
});

test('Russian is a regular language with the Russian flag asset', () => {
  assert.equal(evaluate("SLB_LANGUAGES.ru.name"), 'Русский');
  assert.equal(evaluate("SLB_LANGUAGES.ru.steam"), 'russian');
  assert.equal(evaluate("SLB_LANGUAGES.ru.flag"), 'ru');
});

test('covers https community portals for all non-Ukrainian, non-English languages without em-dashes', () => {
  const codes = evaluate('Object.keys(SLB_LANGUAGES)');
  const links = evaluate('SLB_COMMUNITY_LINKS');
  for (const code of codes) {
    if (code === 'uk' || code === 'en') continue;
    assert.ok(Array.isArray(links[code]) && links[code].length > 0, `missing SLB_COMMUNITY_LINKS for ${code}`);
    for (const [label, url] of links[code]) {
      assert.match(url, /^https:\/\//);
      assert.ok(!label.includes('\u2014'));
    }
  }
});
