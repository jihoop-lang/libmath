# libmath for Jihoop Lambda 0.32

[한국어](LAMBDA.ko.md) · [Public root](mod.jhl) · [Proof files](tests/) · [Examples](examples/)

## Install

This preserved edition uses the separate [Jihoop Lambda](https://github.com/jihoop-lang/jihoop-lambda) compiler. The original package targets Jihoop 0.33; see [its guide](ORIGINAL.md). Keep the two toolchains separate.

Get the historical [Jihoop Lambda 0.32.0 release](https://github.com/jihoop-lang/jihoop/releases/tag/v0.32.0)
for Linux x86-64 or ARM64, Windows x64 or macOS on Apple Silicon. Unpack
the archive, keep `lib` next to `bin` and put `bin` on your `PATH`.
The default branch contains the native `.jhl` library. From a new directory
run the following commands. Only the clone needs a network connection.

```sh
jihoop --version
git clone https://github.com/jihoop-lang/libmath.git
cd libmath
jihoop run
jihoop prove mod.jhl
jihoop test
```

`jihoop run` reads [jihoop.project](jihoop.project) and runs
[the switch example](examples/switches.jhl). It prints `false true false`.
The public root covers 403 theorems in 174 files. The fast tests check
two valid examples and two claims the compiler must reject.
The complete library contains 1,646 modules and 321 additional proof files.
Keep the directory structure when copying files.

## Run all seven examples

| Command | Result | What it checks |
| --- | --- | --- |
| `jihoop run examples/switches.jhl` | `false true false` | Two flips restore the light |
| `jihoop run examples/vote.jhl -- 1011 1110 0010` | `1010` | Majority over three binary words |
| `printf 1011 \| jihoop run examples/parity.jhl` | `odd` | Counting ones modulo two |
| `jihoop run examples/libmath-circle.jhl` | `false true false` | Transport around a circle |
| `jihoop run examples/libmath-fold.jhl` | `six` | Folding a list of natural numbers |
| `printf blue \| jihoop run examples/libmath-sheets.jhl` | `blue red blue` | Double cover |
| `printf 1 \| jihoop run examples/libmath-grove.jhl` | `gold` | Mutual induction on trees and forests |

In PowerShell replace `printf 1011` with `'1011'` and likewise for the
other two inputs. [Vote](examples/vote.jhl) uses the ring solver over
F₂ to prove recovery when any two copies agree. Try the claim that
[one correct copy suffices](checks/vote-two.reject).
`jihoop check checks/vote-two.reject` reports a counterexample.

## Use one module in another project

Create a sibling directory to `libmath` and put this in `toggle.jhl`.

```jhl
import "@libmath/algebra/f2.jhl" { xor2, xorSelf }
theorem cancel(b: Bool): Path(Bool, xor2(b, b), false) = xorSelf(b)
def main(): Bytes = if xor2(true, false) then "on\n" else "off\n"
```

Try `jihoop run --package libmath ../libmath toggle.jhl` from that
directory. It prints `on`. To keep the mapping, save this as `jihoop.project`.

```text
entry "toggle.jhl"
package libmath "../libmath"
```

```sh
jihoop path libmath
jihoop lock
jihoop prove --locked
jihoop run --locked
```

The lock records the imported sources and their hashes. Keep the Git
revision of the dependency as well so you can restore the same files.

## Check the proofs

```sh
jihoop check algebra/f2.jhl
jihoop check tests/intremainders.jhl
jihoop check tests/ring_tactic.jhl
jihoop test switch
```

[CI](.github/workflows/test.yml) runs all 1,967 modules and proof files
in a single invocation. To reproduce it from the checkout on Linux with
Bash 4.4 or later and several GiB of free memory, run

```bash
mapfile -d '' -t files < <(git ls-files -z -- '*.jhl' ':!examples/' ':!checks/')
jihoop prove -- "${files[@]}"
```

The current graph contains 2,962 theorems. `jihoop test` uses the
[checks](checks/) folder so that it can run independently of the older
test harness and intentionally invalid `.jhp` files under `tests/`.

## Entry points

Each count includes the entry file and all transitive imports, counting
each file once per entry. Different entries share dependencies.

| Module | Files | Check |
| --- | ---: | --- |
| [affine](affine.jhl) | 127 | `jihoop check affine.jhl` |
| [algebra](algebra.jhl) | 62 | `jihoop check algebra.jhl` |
| [cardinal](cardinal.jhl) | 77 | `jihoop check cardinal.jhl` |
| [category](category.jhl) | 104 | `jihoop check category.jhl` |
| [cech](cech.jhl) | 80 | `jihoop check cech.jhl` |
| [charts](charts.jhl) | 104 | `jihoop check charts.jhl` |
| [circlecovers](circlecovers.jhl) | 188 | `jihoop check circlecovers.jhl` |
| [classifying](classifying.jhl) | 85 | `jihoop check classifying.jhl` |
| [closed](closed.jhl) | 79 | `jihoop check closed.jhl` |
| [cohomology](cohomology.jhl) | 59 | `jihoop check cohomology.jhl` |
| [commutative](commutative.jhl) | 59 | `jihoop check commutative.jhl` |
| [constructive](constructive.jhl) | 69 | `jihoop check constructive.jhl` |
| [coverings](coverings.jhl) | 173 | `jihoop check coverings.jhl` |
| [data](data.jhl) | 22 | `jihoop check data.jhl` |
| [deck](deck.jhl) | 214 | `jihoop check deck.jhl` |
| [delooping](delooping.jhl) | 97 | `jihoop check delooping.jhl` |
| [derham](derham.jhl) | 69 | `jihoop check derham.jhl` |
| [derived](derived.jhl) | 124 | `jihoop check derived.jhl` |
| [descent](descent.jhl) | 105 | `jihoop check descent.jhl` |
| [differential](differential.jhl) | 52 | `jihoop check differential.jhl` |
| [families](families.jhl) | 20 | `jihoop check families.jhl` |
| [firstcohomology](firstcohomology.jhl) | 94 | `jihoop check firstcohomology.jhl` |
| [foundations](foundations.jhl) | 27 | `jihoop check foundations.jhl` |
| [geometry](geometry.jhl) | 112 | `jihoop check geometry.jhl` |
| [gluing](gluing.jhl) | 107 | `jihoop check gluing.jhl` |
| [hit](hit.jhl) | 25 | `jihoop check hit.jhl` |
| [inductive](inductive.jhl) | 9 | `jihoop check inductive.jhl` |
| [line](line.jhl) | 59 | `jihoop check line.jhl` |
| [mod](mod.jhl) | 174 | `jihoop check mod.jhl` |
| [polynomial](polynomial.jhl) | 67 | `jihoop check polynomial.jhl` |
| [projective](projective.jhl) | 93 | `jihoop check projective.jhl` |
| [reduced](reduced.jhl) | 63 | `jihoop check reduced.jhl` |
| [rezk](rezk.jhl) | 65 | `jihoop check rezk.jhl` |
| [secondcohomology](secondcohomology.jhl) | 147 | `jihoop check secondcohomology.jhl` |
| [sheaves](sheaves.jhl) | 61 | `jihoop check sheaves.jhl` |
| [suspension](suspension.jhl) | 113 | `jihoop check suspension.jhl` |
| [topology](topology.jhl) | 58 | `jihoop check topology.jhl` |
| [twist](twist.jhl) | 99 | `jihoop check twist.jhl` |
| [universe](universe.jhl) | 138 | `jihoop check universe.jhl` |

## Source and scope

The library, proof files and switch example were converted with
[`jihoop port`](https://github.com/jihoop-lang/jihoop/blob/v0.32.0/docs/port.md)
from [libmath 0.2.2](https://github.com/jihoop-lang/libmath/tree/830b61fcb6c80f5858cd5980074711e5a130b9af).
The other six examples come from the [compiler examples](https://github.com/jihoop-lang/jihoop/tree/3d16853d03179176a1cede2fe7a58d7fb6aa27d1/lambda/examples)
with local import paths. Four of them were converted from pure Jihoop.
The port changes syntax, names reserved by Lambda and import paths.
A transparent proof in the original language becomes a `lemma`.
The `.jhp` files remain the primary Jihoop 0.33 package; they are not replaced by this edition. The runtime harnesses,
19 programs using `fn main` in `tests/`, and 13 intentionally invalid
proof files are excluded from the positive Lambda checks. The separate
[`.jihoop` lamp proofs](algebra/lamps.jihoop) and [lamp program](examples/lamps.jihoop)
use the original checked dialect.

Distributed under [Apache 2.0](LICENSE).
