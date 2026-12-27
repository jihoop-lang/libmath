# libmath 0.2.1

[The Jihoop Project](https://jihoop-lang.github.io/) · [Contributing](https://github.com/jihoop-lang/.github/blob/main/CONTRIBUTING.md)

A library of machine-checked mathematics for [jihoop](https://github.com/jihoop-lang/jihoop).
The modules cover cubical foundations, data types, transfinite cardinals,
algebra, topology, categories, algebraic geometry and derived geometry.

[Try a proof](https://jihoop-lang.github.io/libmath/docs/math/) ·
[English manual](https://jihoop-lang.github.io/libmath/docs/) ·
[한국어 문서](https://jihoop-lang.github.io/libmath/docs/ko/) ·
[API](https://jihoop-lang.github.io/libmath/docs/api/)

In 0.2.1, [flip a light switch twice](https://jihoop-lang.github.io/libmath/?example=switches#playground)
and prove that the light returns to its starting state. Run the code in
your browser or use Jihoop 0.19.0 locally. The [lesson](docs/math.md)
explains both proofs and shows how to ask for a hint.

The library computes [π₂(S²) ≅ ℤ](docs/algebra.md), classifies
[maps of connected circle covers](docs/covermaps.md) and constructs
[pointwise left Kan extensions](docs/kan.md). Explore the
[cotangent complex](docs/cotangent.md) and the first three
[derived Hodge pages](docs/hodge.md). You can
[recheck selected proofs](docs/tests.md#replay-the-cubical-proof-files)
using the standalone `jproof` executable.

## Use the package

[Install jihoop](https://jihoop-lang.github.io/jihoop/#install). From a
project containing `jihoop.jihoop`, run the following commands.

```sh
jihoop add libmath git https://github.com/jihoop-lang/libmath.git branch main
jihoop fetch
```

For the 0.2.1 source release, replace `branch main` with `tag v0.2.1`.
Commit `jihoop.jihoop` and `jihoop.lock` with your project. Existing
`@libmath/` and `import libmath` paths keep working. Save the following as
`switches.jhp` beside the project manifest.

```jihoop
import "@libmath/algebra/f2.jhp" { xor2 }

def toggle(light: Bool) = xor2(light, true)
theorem twice(light: Bool) ->
    toggle(toggle(light)) == light by decide

let start = false
let once = toggle(start)
println(start, once, toggle(once))
```

Run `jihoop run --offline switches.jhp` to see `false true false`. Change
`start` to `true` and try again. The theorem checks both starting states.
Replace `by decide` with `by ?` to see the goal. If you track `main`, use
`jihoop update libmath` to advance the pinned dependency.

## Explore this checkout

The package root is [mod.jhp](mod.jhp). The example and test projects
use `dep libmath path ".."` so they see local changes immediately.

```sh
jihoop run examples/switches.jhp
jihoop check foundations/univalence.jhp
jihoop run examples/winding.jhp
jihoop run examples/yoneda.jhp
JIHOOP_DOCS=docs jihoop doc math
JIHOOP_DOCS=docs/ko jihoop search 요네다
```

[jbuild 0.3.0](https://github.com/jihoop-lang/jbuild) checks the root module
with `jbuild build`. The default Linux toolchain uses the bundled seed from
[Jihoop 0.19.0](site/builder/jihoop.lock), the same revision used by the
proof playground. On macOS with Apple Silicon or Windows x64, set `JIHOOP`
to the absolute path of the native Jihoop 0.19.0 compiler.
Run `jbuild test targets/cross` to check all five targets.
[The test guide](docs/tests.md) explains the suites.

Use `jbuild test --list` to see every case and its location in the [test plan](build.jbuild).
Read the setup and expectations with `jbuild test --show programs/winding`.
Run `jbuild test programs/winding` for just that case or `jbuild test programs` for the group.

| Command | Coverage | Additional tools |
| --- | --- | --- |
| `jbuild test` | Modules one at a time and together, examples, diagnostics and bilingual proofs | Jihoop Script |
| `jbuild test replay/switches` | Check both light switch proofs against their exported goals | Matching `jproof` on `PATH` |
| `jbuild test targets/cross` | Compile a winding-number client and inspect the output for all five targets | Current Jihoop and Jihoop Script |
| `jbuild test cross` | Run Linux and WASI clients and compiler hosts on Linux | Jihoop Script, Node, QEMU |
| `jbuild test script` | Proof generators and independent finite calculations | [Jihoop Script](https://github.com/jihoop-lang/jihoop-script) |
| `jbuild test agda` | Independent Cubical Agda translations | Agda |
| `jbuild test site` | [Website](site/README.md), reference and playground | Jihoop Script, Node, Git |

The original modules and their documentation were split from
[jihoop](https://github.com/jihoop-lang/jihoop). The history records
the source revision in `Source-commit`. Distributed under [Apache-2.0](LICENSE).
