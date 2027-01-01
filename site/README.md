# libmath website

[Website](https://jihoop-lang.github.io/libmath/) ·
[Manual](https://jihoop-lang.github.io/libmath/docs/) ·
[Korean manual](https://jihoop-lang.github.io/libmath/docs/ko/)

## Share a playground example

Open the light switch in [English](https://jihoop-lang.github.io/libmath/?lang=en&example=switches#playground)
or [Korean](https://jihoop-lang.github.io/libmath/?lang=ko&example=switches#playground).
The link sets the language for that visit. Without a valid `lang`, the
playground uses the reader's saved choice or the browser language.
Choose a language or example and copy the updated address to share it.
When you use Back and Forward between sections, the playground follows
the restored address. Moving between sections of the same example keeps
your current output.
The address contains the example name. Edits stay in the current tab.
The playground restores each draft after a reload while the published
example is unchanged. It waits for **Run** before executing a draft.
**Reset example** discards that example's edits. If storage is blocked,
full or the edit exceeds 65,536 UTF-16 code units, the editor keeps the
draft in memory and asks you to copy it before leaving.

When compilation fails, click the underlined file and position in the
output or focus it and press Enter. The editor selects the identifier or
places the caret at the reported position. Only errors in the open example
link back to the editor. Program output stays plain text.

## Build and test

This website intentionally retains the earlier Wasm compiler and Aleph `.jihoop`
playground examples. The primary library source tests use recovered Jihoop 0.33;
the online playground still demonstrates the historic 0.30-era toolchain.

Run from the repository root on Linux with
[Jihoop 0.30.0](https://github.com/jihoop-lang/jihoop/releases/tag/v0.30.0),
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
Run `jihoop test site/sources -- --built` or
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
  List each chapter in its `README.md` for the sidebar and offline reader.
- Link to a module by its relative GitHub path. Folio uses
  `library_strip` in [folio.toml](folio.toml) to map links to API pages.
  Source links point to the actual file and line in this repository.
- Put `jihoop check` on proof fences and `jihoop run` on runnable programs.
  The [worker test](../tests/playground.mjs) runs the playground examples
  with the WebAssembly compiler.
- [library.jhp](../scripts/library.jhp) enumerates the package modules.
  [assets.jhp](assets.jhp) stages them under `lib/libmath/` for Folio and the in-memory
  filesystem used for proofs. Readers can use `@libmath/` paths both online
  and in a [project with the dependency installed](../docs/math.md).
- Folio converts the [TeX subset](https://jihoop-lang.github.io/folio/writing/#formulas)
  to MathML and includes Gori Math for display. The
  [build](publish.jhp) runs `folio verify` on the staged manual before
  publication. The [site test](../tests/checks/site.jhp) checks that the worker
  includes the current library sources.

The layout and rabbit icon come from the [jihoop website](https://github.com/jihoop-lang/jihoop/tree/v0.31.0/site).
The snowy landscape was generated with ImageGen. Folio bundles
[Jihoop Gori and Gori Mono](https://github.com/jihoop-lang/fonts) for text and
code. The published site includes their SIL Open Font License at `folio/gori/OFL.txt`.
