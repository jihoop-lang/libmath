# libmath for Jihoop Lambda

[한국어](LAMBDA.ko.md) · [Native library](mod.jhl) · [Proof files](tests/) · [Examples](examples/)

This branch contains 1,646 library modules, 321 proof files and seven runnable
programs in Jihoop Lambda. Each native import is relative to its source file.
The `.jhl` tree can be used offline independently of the original sources.

## Build the driver

Start in the root of a `lambda` checkout of this repository on x86-64 or
AArch64 Linux. If you already have [the tested compiler](https://github.com/jihoop-lang/jihoop/tree/3d16853d03179176a1cede2fe7a58d7fb6aa27d1),
put its `out` directory on your path and skip the clone. The following
commands assume a fresh sibling directory named `jihoop`. Only the clone
needs network access.

```sh
git clone --branch Lambda --single-branch https://github.com/jihoop-lang/jihoop.git ../jihoop
git -C ../jihoop checkout --detach 3d16853d03179176a1cede2fe7a58d7fb6aa27d1
(cd ../jihoop && ./bootstrap/jihoop-"$(uname -m)"-linux build jhl --offline -O3)
export PATH="$(cd ../jihoop && pwd)/out:$PATH"
```

Keep `jhl` and `jihoop-lambda` together. The driver finds the compiler
beside its own executable.

## Run a program

```sh
jhl check mod.jhl
jhl run examples/switches.jhl
printf '1011' | jhl run examples/parity.jhl
jhl run examples/vote.jhl -- 1011 1110 0010
```

A successful check is silent. The programs print `false true false`, `odd`
and `1010`, respectively. [Switches](examples/switches.jhl) proves that
two toggles cancel. [Parity](examples/parity.jhl) counts ones modulo two.
[Vote](examples/vote.jhl) chooses the majority bit at each position.
Its three proofs use the [F₂ laws](algebra/f2.jhl)
and [ring solver](algebra/ringsolver.jhl) to handle any one incorrect copy
per position. Two equal incorrect copies at a position give the wrong bit.

| Command | Result | Subject |
| --- | --- | --- |
| `jhl run examples/libmath-circle.jhl` | `false true false` | Transport around a circle |
| `jhl run examples/libmath-fold.jhl` | `six` | Folding a list of natural numbers |
| `printf blue \| jhl run examples/libmath-sheets.jhl` | `blue red blue` | Double cover |
| `printf 1 \| jhl run examples/libmath-grove.jhl` | `gold` | Mutual induction on trees and forests |

## Use a library module

To write your own program, save this as `toggle.jhl` outside the repository.

```jhl
import "@math/algebra/f2.jhl" { xor2, xorSelf }

theorem cancel(b: Bool): Path(Bool, xor2(b, b), false) = xorSelf(b)

def main(): Bytes = if xor2(true, false) then "on\n" else "off\n"
```

From the directory containing that file, point `math` at this checkout.
For a sibling directory called `libmath`, run
`jhl run --package math ../libmath toggle.jhl`. It prints `on`.
When copying native sources, preserve the relative directory structure.

## Check proofs

```sh
jhl check algebra/f2.jhl
jhl check tests/intremainders.jhl
jhl check tests/ring_tactic.jhl
```

For a negative example, copy [switches](examples/switches.jhl) to a new file
in `examples/` and change `toggle(toggle(light))` to `toggle(light)`.
Checking that copy should reject the new claim. The original example stays valid.

The root imports 174 files including itself. To check all 1,967 library
and proof files, run this from the repository root with the sibling compiler
checkout used above. The checker needs several GiB for the full graph.

```sh
math_root="$PWD"
(cd ../jihoop && ./bootstrap/jihoop-"$(uname -m)"-linux run --offline scripts/lambda-libmath.jhp -- "$math_root" --check-all-native --with-tests)
```

## Entry points

Each count includes the entry file and all transitive imports, counting
each file once per entry. Different entries share dependencies.

| Module | Files | Check |
| --- | ---: | --- |
| [affine](affine.jhl) | 127 | `jhl check affine.jhl` |
| [algebra](algebra.jhl) | 62 | `jhl check algebra.jhl` |
| [cardinal](cardinal.jhl) | 77 | `jhl check cardinal.jhl` |
| [category](category.jhl) | 104 | `jhl check category.jhl` |
| [cech](cech.jhl) | 80 | `jhl check cech.jhl` |
| [charts](charts.jhl) | 104 | `jhl check charts.jhl` |
| [circlecovers](circlecovers.jhl) | 188 | `jhl check circlecovers.jhl` |
| [classifying](classifying.jhl) | 85 | `jhl check classifying.jhl` |
| [closed](closed.jhl) | 79 | `jhl check closed.jhl` |
| [cohomology](cohomology.jhl) | 59 | `jhl check cohomology.jhl` |
| [commutative](commutative.jhl) | 59 | `jhl check commutative.jhl` |
| [constructive](constructive.jhl) | 69 | `jhl check constructive.jhl` |
| [coverings](coverings.jhl) | 173 | `jhl check coverings.jhl` |
| [data](data.jhl) | 22 | `jhl check data.jhl` |
| [deck](deck.jhl) | 214 | `jhl check deck.jhl` |
| [delooping](delooping.jhl) | 97 | `jhl check delooping.jhl` |
| [derham](derham.jhl) | 69 | `jhl check derham.jhl` |
| [derived](derived.jhl) | 124 | `jhl check derived.jhl` |
| [descent](descent.jhl) | 105 | `jhl check descent.jhl` |
| [differential](differential.jhl) | 52 | `jhl check differential.jhl` |
| [families](families.jhl) | 20 | `jhl check families.jhl` |
| [firstcohomology](firstcohomology.jhl) | 94 | `jhl check firstcohomology.jhl` |
| [foundations](foundations.jhl) | 27 | `jhl check foundations.jhl` |
| [geometry](geometry.jhl) | 112 | `jhl check geometry.jhl` |
| [gluing](gluing.jhl) | 107 | `jhl check gluing.jhl` |
| [hit](hit.jhl) | 25 | `jhl check hit.jhl` |
| [inductive](inductive.jhl) | 9 | `jhl check inductive.jhl` |
| [line](line.jhl) | 59 | `jhl check line.jhl` |
| [mod](mod.jhl) | 174 | `jhl check mod.jhl` |
| [polynomial](polynomial.jhl) | 67 | `jhl check polynomial.jhl` |
| [projective](projective.jhl) | 93 | `jhl check projective.jhl` |
| [reduced](reduced.jhl) | 63 | `jhl check reduced.jhl` |
| [rezk](rezk.jhl) | 65 | `jhl check rezk.jhl` |
| [secondcohomology](secondcohomology.jhl) | 147 | `jhl check secondcohomology.jhl` |
| [sheaves](sheaves.jhl) | 61 | `jhl check sheaves.jhl` |
| [suspension](suspension.jhl) | 113 | `jhl check suspension.jhl` |
| [topology](topology.jhl) | 58 | `jhl check topology.jhl` |
| [twist](twist.jhl) | 99 | `jhl check twist.jhl` |
| [universe](universe.jhl) | 138 | `jhl check universe.jhl` |

## Source and scope

The library, proof files and switch example were converted with
[`jhl port`](https://github.com/jihoop-lang/jihoop/blob/3d16853d03179176a1cede2fe7a58d7fb6aa27d1/lambda/port.md)
from [libmath 0.2.2](https://github.com/jihoop-lang/libmath/tree/830b61fcb6c80f5858cd5980074711e5a130b9af).
The other six examples come from the [compiler examples](https://github.com/jihoop-lang/jihoop/tree/3d16853d03179176a1cede2fe7a58d7fb6aa27d1/lambda/examples)
with local import paths. Four of them were converted from pure Jihoop.
The port changes syntax, names reserved by Lambda and import paths.
A transparent proof in the original language becomes a Lambda `lemma`.
The existing `.jhp` files remain available for Jihoop. The runtime harnesses,
19 programs using `fn main` in `tests/`, and 13 intentionally invalid
proof files are excluded from the positive Lambda checks. The separate
[`.jihoop` lamp proofs](algebra/lamps.jihoop) and [lamp program](examples/lamps.jihoop)
use the original checked dialect.

Distributed under [Apache 2.0](LICENSE).
