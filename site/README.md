# libmath website

[Website](https://jihoop-lang.github.io/libmath/) ·
[Manual](https://jihoop-lang.github.io/libmath/docs/) ·
[한국어 문서](https://jihoop-lang.github.io/libmath/docs/ko/)

## Build and test

Run from the repository root on Linux with Git, Jihoop Script, gzip and a recent
Node.js. The first build downloads the [locked versions](builder/jihoop.lock)
of jihoop and Folio. Set `JIHOOP` to use an existing compiler or `FOLIO_DIR`
to try a local checkout of Folio.

```sh
jbuild test site
# Install the current Folio CLI with jpm install folio to preview the site.
FOLIO_PORT=4179 folio serve out/libmath-site/dist
```

Open [the preview](http://127.0.0.1:4179/). The [Pages workflow](../.github/workflows/pages.yml)
checks both manuals and deploys `out/libmath-site/dist/` on `main`. Keep
asset URLs relative to support the `/libmath/` deployment path.

To test in Chrome, run the following in another terminal. Set `CHROME` to
a Chromium binary or `BASE` to a different URL ending in `/`.

`jbuild test browser` starts a temporary Folio server and closes it when the check finishes.

```sh
npm install --prefix out/browser --no-save playwright-core
NODE_PATH="$PWD/out/browser/node_modules" jbuild test browser
```

## Write a chapter or add a module

- Add matching Markdown files in [docs](../docs/) and [docs/ko](../docs/ko/).
  Keep headings in the same order for language switching. Add each chapter
  to both `README.md` files for the sidebar and offline reader.
- Link to a module by its relative GitHub path. [assets.jhps](assets.jhps)
  maps links to API pages in the web manual. Source links point to the
  actual file and line in this repository.
- Put `jihoop check` on proof fences and `jihoop run` on runnable programs.
  The [worker test](../tests/playground.mjs) compares both translations with
  the Markdown and checks the code with the WebAssembly compiler.
- [library.jhps](../scripts/library.jhps) enumerates the package modules.
  The build stages them under `lib/libmath/` for Folio and the in-memory
  filesystem used for proofs. Readers can use `@libmath/` paths both online
  and in a [project with the dependency installed](../docs/math.md).
- Folio uses its bundled KaTeX to render math in advance. The
  [site test](builder/test.jhps) checks formulas, module and declaration
  coverage, search, links and translated anchors.

The layout and rabbit icon come from the [jihoop website](https://github.com/jihoop-lang/jihoop/tree/main/site).
The snowy landscape was generated with ImageGen. Font licenses are included
in [public/assets](public/assets/).
