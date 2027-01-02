const $ = selector => document.querySelector(selector)
const parameter = name => new URLSearchParams(location.search).get(name)
const editor = $('#editor')
const output = $('#output')
const run = $('#run')
const examples = document.querySelectorAll('#examples button')
const moreExamples = $('#more-examples')
const drafts = new Map()
const draftLimit = 65536
const runner = FolioJihoop.runner('worker.js')
const guides = [...document.querySelectorAll('a[href^="docs/"], a[data-ko-href]')].map(link => [link, link.getAttribute('href')])
let sources, current, running, korean, awaitingRun

const t = (en, ko) => korean ? ko : en
const runHint = () => t('Run to see the new output.', '실행하면 결과가 표시됩니다.')

// Opening a shared example selects its language for this visit only.
function linkedLanguage() {
  const requested = parameter('lang')
  if (requested === 'en' || requested === 'ko') return requested
  try {
    const saved = localStorage.getItem('jihoop-lang')
    if (saved === 'en' || saved === 'ko') return saved
  } catch {}
  return navigator.language.startsWith('ko') ? 'ko' : 'en'
}

// Only the language and example name belong in the shared address.
function updateAddress(example) {
  const url = new URL(location.href)
  url.searchParams.set('lang', document.documentElement.lang)
  if (example) {
    url.searchParams.set('example', example)
    url.hash = 'playground'
  }
  history.replaceState(history.state, '', url)
}

function controls() {
  $('#run use').setAttribute('href', running ? '#stop' : '#play')
  $('#run span').textContent = running ? t('Stop', '중지') : t('Run', '실행')
}

function translate(language) {
  korean = language === 'ko'
  document.documentElement.lang = language
  for (const [link, path] of guides) {
    link.href = t(path, link.dataset.koHref || path.replace('docs/', 'docs/ko/'))
  }
  document.querySelectorAll('[data-ko]').forEach(el => {
    el.dataset.en ??= el.textContent
    el.textContent = t(el.dataset.en, el.dataset.ko)
  })
  $('#language span').textContent = t('EN', 'KO')
  $('#language').ariaLabel = t('EN · 한국어로 전환', 'KO · Switch to English')
  for (const [selector, en, ko] of [
    ['#restore', 'Reset example', '예제 초기화'],
    ['[data-copy=editor]', 'Copy code', '코드 복사'],
    ['[data-copy=commands]', 'Copy commands', '명령어 복사'],
    ['#menu', 'Menu', '메뉴']
  ]) {
    const el = $(selector)
    el.title = el.ariaLabel = t(en, ko)
  }
  editor.ariaLabel = t('jihoop source code', 'jihoop 소스 코드')
  $('#examples').ariaLabel = t('Examples', '예제')
  moreExamples.ariaLabel = t('More examples', '예제 더 보기')
  draftNote()
  if (awaitingRun) output.textContent = runHint()
  const jump = output.querySelector('button')
  if (jump) labelError(jump)
  controls()
}

// Keep the button directly before its links so Tab follows the document order.
const menu = $('#menu')
const nav = $('#nav')
const expanded = () => menu.getAttribute('aria-expanded') === 'true'
const closeMenu = () => menu.setAttribute('aria-expanded', 'false')
menu.onclick = () => menu.setAttribute('aria-expanded', String(!expanded()))
document.addEventListener('click', e => {
  if (expanded() && !menu.contains(e.target)) closeMenu()
})
document.addEventListener('focusin', e => {
  if (expanded() && !menu.contains(e.target) && !nav.contains(e.target)) closeMenu()
})
document.addEventListener('keydown', e => {
  if (e.key === 'Escape' && expanded()) {
    closeMenu()
    menu.focus()
  }
})
matchMedia('(max-width: 800px)').addEventListener('change', closeMenu)
menu.hidden = false
$('#language').hidden = false
$('#language').onclick = () => {
  const language = t('ko', 'en')
  translate(language)
  try { localStorage.setItem('jihoop-lang', language) } catch {}
  updateAddress()
}

translate(linkedLanguage())

for (const button of document.querySelectorAll('[data-copy]')) {
  button.onclick = async () => {
    const value = button.dataset.copy === 'editor' ? editor.value : $('#commands').textContent
    try {
      await navigator.clipboard.writeText(value)
      const icon = button.querySelector('use')
      icon.setAttribute('href', '#tick')
      setTimeout(() => icon.setAttribute('href', '#copy'), 1500)
    } catch {
      window.prompt(t('Copy the following text', '다음 내용을 복사하세요'), value)
    }
  }
}

function scrollSource() {
  $('#lines').scrollTop = $('#colors').scrollTop = editor.scrollTop
  $('#colors').scrollLeft = editor.scrollLeft
}

function highlight() {
  const text = editor.value
  FolioJihoop.highlight(text + '\n', $('#colors'))
  $('#lines').textContent = text.split('\n').map((_, i) => i + 1).join('\n')
  scrollSource()
}
editor.onscroll = scrollSource

// Each example has its own draft in this tab. Keep a memory copy for
// browsers that disallow storage or run out of space during an edit.
function draftKey() {
  return 'libmath:example:' + location.pathname + ':' + current
}

function draftNote() {
  const draft = drafts.get(current)
  const note = $('#draft')
  const text = !draft ? '' : draft.saved ? t('Draft saved in this tab', '이 탭에 저장됨')
    : t('Unsaved · copy before leaving', '저장 안 됨 · 이동 전 코드를 복사하세요')
  if (note.textContent !== text) note.textContent = text
  note.classList.toggle('unsaved', draft?.saved === false)
}

function clearDraft() {
  drafts.delete(current)
  try { sessionStorage.removeItem(draftKey()) } catch {}
}

function saveDraft(source) {
  const original = sources[current].trimEnd()
  if (source === original) return clearDraft()
  const draft = {source, saved: false}
  if (source.length <= draftLimit) {
    try {
      sessionStorage.setItem(draftKey(), JSON.stringify({original, source}))
      draft.saved = true
    } catch {}
  }
  // Never restore a stale partial edit after a failed write.
  if (!draft.saved) clearDraft()
  drafts.set(current, draft)
}

function readDraft() {
  const cached = drafts.get(current)
  if (cached && !cached.saved) return cached.source
  let text
  try { text = sessionStorage.getItem(draftKey()) } catch {
    if (cached) cached.saved = false
    return cached?.source
  }
  drafts.delete(current)
  if (text === null) return
  try {
    const {original, source} = JSON.parse(text)
    if (original === sources[current].trimEnd() && source !== original &&
        typeof source === 'string' && source.length <= draftLimit) {
      drafts.set(current, {source, saved: true})
      return source
    }
  } catch {}
  clearDraft()
}

function labelError(button) {
  const line = button.dataset.line
  button.title = t('Go to error on line ' + line, line + '행 오류로 이동')
  button.ariaLabel = button.textContent + ', ' + button.title
}

function showError(message, location) {
  const {index, label, line} = location
  const jump = document.createElement('button')
  jump.type = 'button'
  // On a phone, wrap at directory boundaries before splitting line numbers.
  const parts = label.split('/')
  jump.append(parts.shift())
  for (const part of parts) jump.append('/', document.createElement('wbr'), part)
  jump.dataset.line = line
  labelError(jump)
  jump.onclick = () => {
    FolioJihoop.revealError(editor, $('#colors'), location)
    scrollSource()
  }
  output.replaceChildren(message.slice(0, index), jump, message.slice(index + label.length))
  output.scrollTop = 0
  // Leave the page alone if the reader moved on during compilation.
  const active = document.activeElement
  if (active === run || active === editor) {
    const box = active.getBoundingClientRect()
    if (box.bottom > 0 && box.top < innerHeight) jump.scrollIntoView({block: 'nearest'})
  }
}

function finish(message, status = '', error = false, location) {
  running = false
  awaitingRun = false
  controls()
  if (location) showError(message, location)
  else output.textContent = message
  output.classList.toggle('error', Boolean(error))
  $('#status').textContent = status
}

function promptRun() {
  // Avoid repeating a live announcement on every keystroke.
  if (awaitingRun) return
  finish(runHint())
  awaitingRun = true
}

function execute() {
  if (running) return runner.stop()
  finish(t('Compiling…', '컴파일 중…'))
  running = true
  controls()
  runner.start({source: editor.value, name: current}, data => {
    if (data.stopped) return finish(t('Stopped.', '중지했습니다.'))
    if (data.timeout) return finish(t('Stopped after 10 seconds.', '10초가 지나 중지했습니다.'), '', true)
    const status = data.status == null ? '' : 'exit ' + data.status
    const message = data.output || (data.error ? t('Could not start the compiler.', '컴파일러를 시작할 수 없어요.') : '')
    // Program output may also contain file names, even on a nonzero exit.
    const location = data.error && FolioJihoop.errorLocation?.(editor.value, message, current)
    finish(message, status, data.error || data.status, location)
  })
}
run.onclick = execute
editor.onkeydown = e => {
  if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
    e.preventDefault()
    execute()
  }
}
editor.oninput = () => {
  runner.stop()
  saveDraft(editor.value)
  draftNote()
  highlight()
  promptRun()
}

function select(button, navigating = false) {
  if (!sources) return
  examples.forEach(el => el.setAttribute('aria-pressed', String(el === button)))
  if (button) moreExamples.value = ''
  const id = button?.dataset.file ?? moreExamples.value
  const filename = id + '.jhp'
  // Visiting another section with the same example must leave the cursor,
  // active run and output alone.
  if (navigating && current === 'examples/' + filename) return
  current = 'examples/' + filename
  $('#filename').textContent = filename.split('/').pop()
  loadSource()
}
function loadSource(restoring = false) {
  const draft = readDraft()
  const source = draft ?? sources[current].trimEnd()
  draftNote()
  if (restoring && editor.value === source) return
  runner.stop()
  editor.value = source
  editor.scrollTop = editor.scrollLeft = 0
  highlight()
  if (draft === undefined && !restoring) execute()
  else promptRun()
}
// A cached page may predate a later edit or reset in the same tab.
addEventListener('pageshow', event => {
  if (event.persisted && current) loadSource(true)
})
function choose(button) {
  if (!sources) return
  select(button)
  updateAddress(button?.dataset.file ?? moreExamples.value)
}
examples.forEach(button => { button.onclick = () => choose(button) })
moreExamples.onchange = () => choose()
$('#restore').onclick = () => {
  if (!current) return
  clearDraft()
  loadSource()
}
function linkedExample() {
  const example = parameter('example')
  const requested = example === 'lamps.jihoop' ? 'lamps' : example
  const option = [...moreExamples.options].find(o => o.value === requested && !o.disabled)
  if (option) {
    moreExamples.value = option.value
    select(null, true)
  } else {
    select([...examples].find(b => b.dataset.file === requested) || examples[0], true)
  }
}
// The language and example can differ between same-page section links.
addEventListener('popstate', () => {
  const language = linkedLanguage()
  if (language !== document.documentElement.lang) translate(language)
  if (sources) linkedExample()
})
fetch('examples.json').then(r => r.json()).then(files => {
  sources = files
  editor.disabled = run.disabled = moreExamples.disabled = false
  linkedExample()
}).catch(() => finish(t('Could not load examples. Reload to retry.', '예제를 불러올 수 없어요. 새로고침해 주세요.'), '', true))
