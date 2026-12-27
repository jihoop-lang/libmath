# libmath website

[Website](https://jihoop-lang.github.io/libmath/) ·
[Manual](https://jihoop-lang.github.io/libmath/docs/) ·
[한국어 문서](https://jihoop-lang.github.io/libmath/docs/ko/)

## Build and test

Run from the repository root on Linux with
[Jihoop 0.20.1 or later](https://jihoop-lang.github.io/jihoop/#install),
Git, gzip and a recent Node.js. The first build downloads the [locked versions](builder/jihoop.lock)
of Jihoop and Folio. Set `FOLIO_DIR` to try a local checkout of Folio.

```sh
jihoop ci site
FOLIO_PORT=4179 out/libmath-site/folio serve out/libmath-site/dist
```

Open [the preview](http://127.0.0.1:4179/). The [Pages workflow](../.github/workflows/pages.yml)
checks both manuals and deploys `out/libmath-site/dist/` on `main`. Keep
asset URLs relative to support the `/libmath/` deployment path.

For a preview without the package and worker tests, run `jihoop build site`.
The [build target](../build.jhp) publishes the preview and its Folio
executable together after verification. A failed job keeps the previous
preview available.
Run `jihoop test site/manual -- --built` or
`jihoop test site/playground -- --built` to check an existing preview.
Omit `-- --built` to generate a new one first.

To test in Chrome, set `CHROME` to a Chromium binary if needed.
`jihoop test browser` starts a temporary Folio server and closes it when the check finishes.

```sh
npm install --prefix out/browser --no-save playwright-core
NODE_PATH="$PWD/out/browser/node_modules" jihoop test browser
```

## Write a chapter or add a module

- Add matching Markdown files in [docs](../docs/) and [docs/ko](../docs/ko/).
  Keep headings in the same order for language switching. Add each chapter
  to both `README.md` files for the sidebar and offline reader.
- Link to a module by its relative GitHub path. Folio uses
  `library_strip` in [folio.toml](folio.toml) to map links to API pages.
  Source links point to the actual file and line in this repository.
- Put `jihoop check` on proof fences and `jihoop run` on runnable programs.
  The [worker test](../tests/playground.mjs) compares both translations with
  the Markdown and checks the code with the WebAssembly compiler.
- [library.jhp](../scripts/library.jhp) enumerates the package modules.
  [assets.jhp](assets.jhp) stages them under `lib/libmath/` for Folio and the in-memory
  filesystem used for proofs. Readers can use `@libmath/` paths both online
  and in a [project with the dependency installed](../docs/math.md).
- Folio uses its bundled KaTeX to render math in advance. The
  [build](publish.jhp) runs `folio verify` on the staged manual before
  publication. The [site test](builder/test.jhp) checks the exact worker
  sources and searches both languages for selected chapters and declarations.

The layout and rabbit icon come from the [jihoop website](https://github.com/jihoop-lang/jihoop/tree/main/site).
The snowy landscape was generated with ImageGen. Font licenses are included
in [public/assets](public/assets/).
