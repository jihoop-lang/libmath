const root = document.documentElement
const button = document.querySelector('.theme')
const ko = root.lang === 'ko'
function theme(dark) {
  root.dataset.theme = dark ? 'dark' : 'light'
  button.setAttribute('aria-label', dark ? (ko ? '밝은 테마' : 'Light theme') : (ko ? '어두운 테마' : 'Dark theme'))
}
theme(root.dataset.theme ? root.dataset.theme === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches)
button.hidden = false
button.onclick = () => {
  theme(root.dataset.theme !== 'dark')
  try { localStorage.setItem('jihoop-theme', root.dataset.theme) } catch {}
}

for (const link of document.querySelectorAll('.folio-locale')) {
  link.addEventListener('click', () => {
    try { localStorage.setItem('jihoop-lang', link.hreflang) } catch {}
  })
}

// The Markdown also lives on GitHub. In a built manual, open the matching
// playground beside that manual, including in a local preview or subdirectory.
const home = document.querySelector('.folio-brand')
for (const link of document.querySelectorAll('article a[href^="https://jihoop-lang.github.io/libmath/?"]')) {
  const target = new URL(link.search + link.hash, home.href)
  if (!target.searchParams.has('lang')) target.searchParams.set('lang', root.lang)
  link.href = target.href
}
