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
your browser or check it locally with Jihoop. The [lesson](docs/math.md)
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
project containing `project.jhp`, run the following commands.

```sh
jihoop add libmath git https://github.com/jihoop-lang/libmath.git branch main
jihoop fetch
```

With a current Jihoop build from `main`, the shorter `jihoop add libmath`
selects the same Git URL and branch as the explicit `jihoop add` above.

For the 0.2.1 source release, replace `branch main` with `tag v0.2.1`.
Commit `project.jhp` and `jihoop.lock` with your project. Existing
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
use `path("libmath", "..")` so they see local changes immediately.

```sh
jihoop run examples/switches.jhp
jihoop check foundations/univalence.jhp
jihoop run examples/winding.jhp
jihoop run examples/yoneda.jhp
JIHOOP_DOCS=docs jihoop doc math
JIHOOP_DOCS=docs/ko jihoop search 요네다
```

Use a Jihoop compiler with native `project.jhp` support. `jihoop build`
checks the root module. `jihoop ci` also runs the default tests,
the proof generators and the checks for all five targets.
See [build.jhp](build.jhp), [ci.jhp](ci.jhp) and the [test guide](docs/tests.md).

List the [default](tests/main.jhp) and [optional](tests/optional.jhp) groups
with `jihoop test --groups`. Use `jihoop test --list` for names and locations
or `jihoop test --show programs/winding` to read a case. Run it with
`jihoop test programs/winding` or run its group with `jihoop test programs`.

| Command | Coverage | Additional tools |
| --- | --- | --- |
| `jihoop test` | Modules one at a time and together, examples, diagnostics and bilingual proofs | Git for the local package fixture |
| `jihoop test replay/switches` | Check both light switch proofs against their exported goals | Matching `jproof` on `PATH` |
| `jihoop test targets/cross` | Compile a winding-number client and inspect the output for all five targets | None |
| `jihoop test cross` | Run Linux and WASI clients and compiler hosts on Linux | Node, QEMU, Git for fetching the toolchain |
| `jihoop test generators` | Proof generators and independent finite calculations | None |
| `jihoop test agda` | Independent Cubical Agda translations | Agda |
| `jihoop ci site` | [Website](site/README.md), reference and playground | Node, Git |

The original modules and their documentation were split from
[jihoop](https://github.com/jihoop-lang/jihoop). The history records
the source revision in `Source-commit`. Distributed under [Apache-2.0](LICENSE).
