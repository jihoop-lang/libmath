# Archived libmath Lambda sources

[한국어](LAMBDA.ko.md) · [Public root](mod.jhl) · [Proof files](tests/) · [Examples](examples/)

This checkout preserves 1,646 Lambda modules and 321 proof files for reference.
The build and CI use the [Jihoop main package](README.md). The tables below
document the archived source tree and the results of its examples.

## Examples

| Source | Input | Result | What it checks |
| --- | --- | --- | --- |
| [switches.jhl](examples/switches.jhl) | — | `false true false` | Two flips restore the light |
| [vote.jhl](examples/vote.jhl) | `1011 1110 0010` | `1010` | Majority over three binary words |
| [parity.jhl](examples/parity.jhl) | `1011` | `odd` | Counting ones modulo two |
| [libmath-circle.jhl](examples/libmath-circle.jhl) | — | `false true false` | Transport around a circle |
| [libmath-fold.jhl](examples/libmath-fold.jhl) | — | `six` | Folding a list of natural numbers |
| [libmath-sheets.jhl](examples/libmath-sheets.jhl) | `blue` | `blue red blue` | Double cover |
| [libmath-grove.jhl](examples/libmath-grove.jhl) | `1` | `gold` | Mutual induction on trees and forests |

## Entry points

Each count includes the entry file and all transitive imports, counting
each file once per entry. Different entries share dependencies.

| Module | Files |
| --- | ---: |
| [affine](affine.jhl) | 127 |
| [algebra](algebra.jhl) | 62 |
| [cardinal](cardinal.jhl) | 77 |
| [category](category.jhl) | 104 |
| [cech](cech.jhl) | 80 |
| [charts](charts.jhl) | 104 |
| [circlecovers](circlecovers.jhl) | 188 |
| [classifying](classifying.jhl) | 85 |
| [closed](closed.jhl) | 79 |
| [cohomology](cohomology.jhl) | 59 |
| [commutative](commutative.jhl) | 59 |
| [constructive](constructive.jhl) | 69 |
| [coverings](coverings.jhl) | 173 |
| [data](data.jhl) | 22 |
| [deck](deck.jhl) | 214 |
| [delooping](delooping.jhl) | 97 |
| [derham](derham.jhl) | 69 |
| [derived](derived.jhl) | 124 |
| [descent](descent.jhl) | 105 |
| [differential](differential.jhl) | 52 |
| [families](families.jhl) | 20 |
| [firstcohomology](firstcohomology.jhl) | 94 |
| [foundations](foundations.jhl) | 27 |
| [geometry](geometry.jhl) | 112 |
| [gluing](gluing.jhl) | 107 |
| [hit](hit.jhl) | 25 |
| [inductive](inductive.jhl) | 9 |
| [line](line.jhl) | 59 |
| [mod](mod.jhl) | 174 |
| [polynomial](polynomial.jhl) | 67 |
| [projective](projective.jhl) | 93 |
| [reduced](reduced.jhl) | 63 |
| [rezk](rezk.jhl) | 65 |
| [secondcohomology](secondcohomology.jhl) | 147 |
| [sheaves](sheaves.jhl) | 61 |
| [suspension](suspension.jhl) | 113 |
| [topology](topology.jhl) | 58 |
| [twist](twist.jhl) | 99 |
| [universe](universe.jhl) | 138 |

## Source and scope

The original `jihoop port` tool converted the library, proofs and switch
example from [libmath 0.2.2](https://github.com/jihoop-lang/libmath/tree/830b61fcb6c80f5858cd5980074711e5a130b9af).
The other six examples come from the [compiler examples](https://github.com/jihoop-lang/jihoop/tree/3d16853d03179176a1cede2fe7a58d7fb6aa27d1/lambda/examples)
with local import paths. Four of them were converted from pure Jihoop.
The port changes syntax, names reserved by Lambda and import paths.
A transparent proof in the original language becomes a `lemma`.
The `.jhp` files remain the primary Jihoop package. The port excluded the runtime harnesses,
19 programs using `fn main` in `tests/`, and 13 intentionally invalid
proof files. The separate
[`.jihoop` lamp proofs](algebra/lamps.jihoop) and [lamp program](examples/lamps.jihoop)
use the original checked dialect.

Distributed under [Apache 2.0](LICENSE).
