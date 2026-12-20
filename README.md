# libmath

[The Jihoop Project](https://jihoop-lang.github.io/) · [Contributing](https://github.com/jihoop-lang/.github/blob/main/CONTRIBUTING.md)

A library of machine-checked mathematics for [jihoop](https://github.com/jihoop-lang/jihoop).
The modules cover cubical foundations, data types, transfinite cardinals,
algebra, topology, categories, algebraic geometry and derived geometry.

[Try a proof](https://jihoop-lang.github.io/libmath/docs/math/) ·
[English manual](https://jihoop-lang.github.io/libmath/docs/) ·
[한국어 문서](https://jihoop-lang.github.io/libmath/docs/ko/) ·
[API](https://jihoop-lang.github.io/libmath/docs/api/)

## Use the package

[Install jihoop](https://jihoop-lang.github.io/jihoop/#install). From a
project containing `jihoop.jihoop`, run the following commands.

```sh
jihoop add libmath git https://github.com/jihoop-lang/libmath.git branch main
jihoop fetch
```

Commit `jihoop.jihoop` and `jihoop.lock` with your project. Existing
`@libmath/` and `import libmath` paths keep working. Save the following as
`odd.jhp` beside the project manifest.

```jihoop
import "@libmath/algebra/parity.jhp" { oddInt }
import "@libmath/data/integer.jhp" { Below }
import "@libmath/data/nat.jhp" { zero }

theorem minusOneIsOdd : Path(Bool, oddInt(Below(zero)), true) { refl }
```

Run `jihoop check --offline odd.jhp`. Change `true` to `false` and check
again to see which endpoints differ. Use `jihoop update libmath` to advance
the pinned dependency.

## Explore this checkout

The package root is [mod.jhp](mod.jhp). The example and test projects
use `dep libmath path ".."` so they see local changes immediately.

```sh
jihoop check foundations/univalence.jhp
jihoop run examples/winding.jhp
jihoop run examples/yoneda.jhp
JIHOOP_DOCS=docs jihoop doc math
JIHOOP_DOCS=docs/ko jihoop search 요네다
```

On Linux, `./dev` checks the root module. Set `JIHOOP` to select a compiler.
With no compiler installed, Git and the bundled seed of the pinned jihoop
revision supply one. [The test guide](docs/tests.md) explains the suites.

| Command | Coverage | Additional tools |
| --- | --- | --- |
| `./dev test` | Modules one at a time and together, examples, diagnostics and bilingual proofs | Jihoop Script, Python 3 |
| `./dev test --cross` | Native and WASI clients and compiler hosts | Python 3, Node, QEMU |
| `./dev test --script` | Proof generators and independent finite calculations | [Jihoop Script](https://github.com/jihoop-lang/jihoop-script) |
| `./dev test --agda` | Independent Cubical Agda translations | Agda |
| `./site/build` | [Website](site/README.md), reference and playground | Jihoop Script, Node, Git |

The original modules and their documentation were split from
[jihoop](https://github.com/jihoop-lang/jihoop). The history records
the source revision in `Source-commit`. Distributed under [Apache-2.0](LICENSE).
