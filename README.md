# libmath

[Jihoop 0.32 guide](LAMBDA.md) · [한국어 사용법](LAMBDA.ko.md) · [Module index](LAMBDA.md#entry-points) · [Proof checks](https://github.com/jihoop-lang/libmath/actions/workflows/test.yml)

Machine-checked mathematics for [Jihoop](https://github.com/jihoop-lang/jihoop),
from cubical foundations and algebra to topology and derived geometry.
The default branch includes 1,646 native `.jhl` modules, 321 proof
files and seven runnable programs.

## Try a proof

Install [Jihoop 0.32.0](https://github.com/jihoop-lang/jihoop/releases/tag/v0.32.0)
and put its `bin` directory on your `PATH`.

```sh
git clone https://github.com/jihoop-lang/libmath.git
cd libmath
jihoop run
jihoop run examples/vote.jhl -- 1011 1110 0010
jihoop prove mod.jhl
jihoop test
```

The [first program](examples/switches.jhl) prints `false true false`.
It proves that two flips restore the original light. The
[second](examples/vote.jhl) prints `1010` and proves that any two
matching bits determine the majority. Change one of the three words
to explore what happens when two copies are wrong.

The [public root](mod.jhl) checks 403 theorems in 174 files.
`jihoop test` checks the [example claims and counterexamples](checks/).
[CI](.github/workflows/test.yml) also checks all 2,962 theorems in the
library and proof files together.

## Use the library

For a sibling project, add `package libmath "../libmath"` to
`jihoop.project` and import the definitions you need.

```jhl
import "@libmath/algebra/f2.jhl" { xor2, xorSelf }

theorem cancel(b: Bool): Path(Bool, xor2(b, b), false) = xorSelf(b)
```

The [guide](LAMBDA.md#use-one-module-in-another-project) includes a
complete executable and instructions for checking a locked dependency.

## Earlier releases

The [0.2.2 release](https://github.com/jihoop-lang/libmath/releases/tag/v0.2.2)
and the original `.jhp` sources remain available. The
[interactive manual](https://jihoop-lang.github.io/libmath/docs/),
[한국어 문서](https://jihoop-lang.github.io/libmath/docs/ko/) and
[original playground](https://jihoop-lang.github.io/libmath/?example=switches#playground)
use the earlier toolchain. For its project format, `jproof` and proof
generators, see the [original package guide](ORIGINAL.md).

[The Jihoop Project](https://jihoop-lang.github.io/) · [Contributing](https://github.com/jihoop-lang/.github/blob/main/CONTRIBUTING.md) · [Apache 2.0](LICENSE)
