// Browser smoke test against a local preview or the published Pages site.
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { createRequire } from 'node:module'

const { chromium } = createRequire(import.meta.url)('playwright-core')

const base = process.env.BASE || process.env.FOLIO_URL || 'http://127.0.0.1:4179/'
const browser = await chromium.launch(process.env.CHROME ? {executablePath: process.env.CHROME} : {channel: 'chrome'})
const errors = []
try {
  const p = await browser.newPage({
    locale: 'en-US', colorScheme: 'light', viewport: {width: 1440, height: 960},
    permissions: ['clipboard-write', 'clipboard-read']
  })
  p.setDefaultTimeout(30000)
  const find = sel => p.locator(sel)
  const requests = []
  p.on('pageerror', e => errors.push(e.message))
  p.on('response', r => { if (r.status() >= 400) errors.push(r.url() + ' ' + r.status()) })
  p.on('request', r => requests.push(r.url()))
  async function visit(path) {
    const r = await p.goto(base + path)
    if (r) assert.equal(r.status(), 200, path)
    await p.evaluate(() => document.fonts.ready)
    assert(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), path)
  }
  async function activate(block, result = 'success') {
    await block.locator('.folio-go').click()
    const el = block.locator('.folio-output[aria-busy="false"]')
    await el.waitFor({state: 'visible'})
    const out = await el.innerText()
    assert.equal(await el.getAttribute('data-state'), result, out)
    return out
  }

  const first = find('[data-mode=run]').first()
  const proof = find('[data-mode=check]').first()
  await visit('docs/cardinal/')
  assert.equal(await activate(first), '10')
  assert.match(await activate(find('[data-mode=check]').last()), /Type check passed/)
  await visit('?example=cardinal#playground')
  await p.waitForFunction(() => document.querySelector('#status')?.textContent === 'exit 0')
  assert.match(await find('#output').innerText(), /missing +1011/)
  console.log('Cardinal diagonal, iterated limit and playground example passed')

  await visit('docs/yoneda/')
  await find('.theme').click()
  await find('.folio-locale').click()
  await p.waitForURL('**/docs/ko/yoneda/**')
  assert.equal(await find('html').getAttribute('data-theme'), 'dark')
  assert.equal(await find('html').getAttribute('lang'), 'ko')
  assert.match(await activate(proof), /통과/)
  await p.keyboard.press('/')
  const search = find('.folio-query input')
  await search.fill('요네다 보조정리')
  const selected = find('.folio-results .selected')
  await selected.waitFor()
  assert.match(await selected.getAttribute('href'), /yoneda\//)
  await p.keyboard.press('ArrowDown')
  await p.keyboard.press('ArrowUp')
  await p.keyboard.press('Enter')
  await p.waitForURL('**/docs/ko/yoneda/**')
  await p.keyboard.press('Control+k')
  await search.fill('yonedaBeta')
  await selected.waitFor()
  await p.waitForFunction(() => document.querySelector('.folio-results .selected strong')?.textContent === 'yonedaBeta')
  await p.keyboard.press('Enter')
  await p.waitForURL('**/docs/ko/api/libmath/category/yoneda/#yonedabeta')
  await p.waitForFunction(() => document.querySelector('.folio-rail [aria-current]')?.textContent === 'yonedaBeta')
  assert.match(await find('#yonedabeta .folio-source').getAttribute('href'), /category\/yoneda.jhp#L\d+$/)
  await find('.folio-locale').click()
  await p.waitForURL('**/docs/api/libmath/category/yoneda/#yonedabeta')
  await find('.folio-search').click()
  await search.fill('noSuchDocument839564')
  await p.waitForFunction(() => document.querySelector('dialog p').textContent.startsWith('No matches'))
  await p.keyboard.press('Escape')
  await find('dialog').waitFor({state: 'hidden'})
  console.log('Locale, translated anchors, theme, keyboard search, API and source links passed')

  await p.setViewportSize({width: 390, height: 844})
  await visit('docs/ko/api/libmath/charts/')
  const nat = find('.folio-imports li').filter({hasText: '@libmath/data/nat.jhp'})
  assert(await nat.isVisible())
  assert.deepEqual(await nat.locator('code').allTextContents(), ['pub', '{ Nat, suc, zero }'])
  await nat.locator('a').click()
  await p.waitForURL('**/docs/ko/api/libmath/data/nat/')
  assert.equal(await find('.folio-block code').first().textContent(), 'import "@libmath/data/nat.jhp" *')
  await visit('docs/ko/derived/')
  assert(await find('.folio-menu nav').isHidden())
  assert(await find('span.folio-math').first().evaluate(node => node.getBoundingClientRect().height < 45))
  await find('.folio-menu summary').click()
  await find('.folio-menu a[href="../math/"]').click()
  await p.waitForURL('**/docs/ko/math/')
  await visit('docs/ko/derived/')
  assert.match(await activate(proof), /통과/)
  await find('.folio-brand').click()
  await p.waitForURL(base)
  assert.equal(await find('html').getAttribute('lang'), 'ko')
  await find('#language').click()
  await visit('?example=yoneda#playground')
  await p.waitForFunction(() => document.querySelector('#status')?.textContent === 'exit 0')
  assert.equal(await find('#filename').innerText(), 'yoneda.jhp')
  assert.match(await find('#output').innerText(), /^identity +on +off/)
  await find('#language').click()
  assert((await find('.hero .primary').getAttribute('href')).includes('docs/ko/math/'))
  await find('.hero .primary').click()
  await p.waitForURL('**/docs/ko/math/')
  console.log('Mobile navigation, derived proof and homepage playground passed')

  const plain = await browser.newPage({javaScriptEnabled: false, viewport: {width: 375, height: 810}})
  await plain.goto(base + 'docs/ko/yoneda/')
  const chapter = readFileSync(new URL('../docs/ko/yoneda.md', import.meta.url), 'utf8')
  const formulas = Array.from(chapter.matchAll(/\$\$([\s\S]*?)\$\$|\$([^\n$]+)\$/g),
    ([, display, inline]) => (display ?? inline).trim())
  const proofs = Array.from(chapter.matchAll(/^```jihoop check\n([\s\S]*?)^```$/gm), match => match[1])
  assert(formulas.length > 0 && proofs.length > 0)
  const annotations = plain.locator('.katex math annotation[encoding="application/x-tex"]')
  assert.deepEqual((await annotations.allTextContents()).map(text => text.trim()), formulas)
  assert.equal(await plain.locator('textarea').count(), 0)
  assert.deepEqual(await plain.locator('.folio-block[data-mode=check] code').allTextContents(), proofs)
  assert(await plain.locator('.folio-menu nav').isVisible())
  assert(await plain.locator('.theme').isHidden())
  for (const chapter of ['math', 'cardinal', 'monad', 'hit', 'nested']) {
    await plain.goto(base + 'docs/ko/' + chapter + '/')
    assert(await plain.locator('article .folio-block').first().isVisible(), chapter)
    assert.equal(await plain.locator('.folio-diagram, [data-lang="diagram"]').count(), 0, chapter)
  }
  assert.deepEqual(errors, [])
  console.log('Static reading, proofs, math and navigation work without JavaScript')
} finally {
  if (errors.length) console.log('Browser errors', errors)
  await browser.close()
}
