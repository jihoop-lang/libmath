# Checking the proofs

This manual uses the original Jihoop 0.30 syntax. To work with the `.jhl`
modules, use the [Jihoop 0.32 guide](https://github.com/jihoop-lang/libmath/blob/main/LAMBDA.md).

Run these commands from the libmath checkout with
[Jihoop 0.30.0](https://github.com/jihoop-lang/jihoop/releases/tag/v0.30.0).
The projects under `examples/` and `tests/` point back to this checkout.
For a new file with `@libmath/` imports, save it under `examples/` or
[add the package to your own project](math.md).

Browse the [default groups](../tests/main.jhp) and
[optional groups](../tests/optional.jhp) in Jihoop. `jihoop test --groups`
gives an overview. `jihoop test --list` shows names and locations.
Select optional tests by name or use `jihoop test --all` with their
external tools installed.

```sh
jihoop check foundations/univalence.jhp
jihoop run examples/winding.jhp
jihoop test --show programs/winding
jihoop test programs/winding
jihoop test programs
jihoop test
```

## Modules and integration tests

`jihoop test` runs example programs and checks that invalid proofs fail.
Independent calculations cover [126 winding numbers](../tests/checks/hit.jhp) and
[120 indexed transports](../tests/checks/families.jhp).

Each library module is checked on its own with the default
limits. Two additional checks load all modules together in opposite
orders to catch name collisions and order dependencies. Those checks
use a combined `--cubical-total` of 500,000 times the number of modules
and a five-minute timeout. The per-declaration limit stays fixed.
Joint checks such as [the reduction of six projective points](../tests/projectivelocal.jhp)
and [the global functions calculation](../tests/projectiverecovery.jhp) use
`--cubical-total 32000000` and a 30-second timeout.
The [projective line comparison](../tests/laurentcomparison.jhp) combines
the exterior complexes, the chart maps and the Laurent computation in
one proof. It uses `--cubical-total 48000000` and a 30-second timeout.
The [line bundle calculation](../tests/projectivelinebundle.jhp) loads
the glued scheme, local frames, coordinate recovery and the formulas
for all twists. Its combined limit is `--cubical-total 64000000` with
the same 30-second timeout.

The [cotangent complex](cotangent.md) has separate checks for normalized
chains, degree zero and polynomial algebras. Run `jihoop test imports/simplicialmodule`
to check that the [boundary on normalized edges](../tests/simplicialmodule.jhp)
reuses the last face's proofs of additivity and compatibility with scalar
multiplication. The [split quotient
comparison](../tests/cotangentone.jhp) and [dual-number
calculation](../tests/cotangentdual.jhp) each use `--cubical-total 32000000`.
Run `jihoop test imports/cotangentone imports/cotangentdual` to check them.

The [derived Hodge calculations](hodge.md) combine the polynomial
resolution with differential forms. The [affine line](../tests/hodgeline.jhp)
distinguishes exact and nonexact forms, and the [split quotient](../tests/hodgesecond.jhp)
detects a nonzero conormal class over $\mathbf F_2$. The third page uses
three successive homology quotients. The larger cases have individual
limits in [the plan](../tests/checks/imports.jhp).

| Case | Work per declaration | Total work | Timeout |
| --- | ---: | ---: | ---: |
| `imports/hodgeline` | 16,000,000 | 150,000,000 | 90 s |
| `imports/hodgesecond` | 40,000,000 | 280,000,000 | 120 s |
| `imports/hodgetransgression` | 235,000,000 | 510,000,000 | 240 s |
| `imports/hodgecollapse` | 180,000,000 | 380,000,000 | 180 s |

The individual library modules retain the default limits. To compare
a nonzero second differential with the calculation for split quotients,
run `jihoop test imports/second imports/hodgetransgression`.

## Generated proofs and cross-compilation

Tests use the compiler that ran `jihoop test`. `jihoop ci` runs the root build,
the default tests, the proof generators and `targets/cross`.

`jihoop test programs/switches library/switch_goal library/switch_once`
runs the [light switch lesson](math.md#first-proof), checks the hint for
`by ?` and asks for a counterexample to the one-flip claim.

`jihoop test programs/winding programs/cubical rejected/algebra` runs native
examples and checks a rejected proof. The executable checks cover ELF on
Linux x86-64 and AArch64, Mach-O on Apple Silicon and PE32+ on Windows x64.

`jihoop test targets/cross` compiles the winding example for those four
targets and WASI Preview 1. It inspects the outputs without running them.

`jihoop test generators` runs the [Jihoop generators](../tests/checks/generators.jhp).
On Linux, `jihoop test cross` uses Node.js and QEMU to run examples on x86-64,
AArch64 and WASI and check key proofs with each compiler host. For just
the WASI clients, run `jihoop test cross/clients -- wasm32`. Host checks
use the [pinned compiler source](../site/builder/jihoop.lock) or a local
checkout specified by `JIHOOP_CORE`.

[Tactic tests](../testing/tactics.jhp) check associativity and commutativity
against all 16 truth tables for binary operations on booleans. They also
check the inputs printed for failed proofs. The [cross-target program](../tests/tactics.jhp)
computes with paths built by `rw` and `trans`.

[Algebra tests](../testing/algebra.jhp) compare 525 calculations of sums,
negation, transport and loop parity with independent results. [Torus tests](../testing/torusgroup.jhp)
compare both coordinates of 169 walks with independent signed counts,
using the torus proof directly and via the general product theorem.
[Cardinal tests](../testing/cardinal.jhp) check pairing, interleaving and
natural number comparisons, exercise inequalities between finite stages
and run the diagonal program on all 530 binary squares of sides one to
three. The [client](../tests/cardinal.jhp) also checks iterated limits
and the hypotheses of classical results.

[Geometry tests](../testing/geometry.jhp) enumerate all 16 subsets of
𝔽₂ × 𝔽₂ to find its primes and compare 98 computations of basic opens,
fractions, chart pullbacks and arithmetic on glued sections.
They repeat the enumeration for the dual numbers, which have just
one prime, and check 36 computations of section arithmetic and residues.
[Differential tests](../tests/checks/differential.jhp) enumerate derivations of
two finite algebras, compare closed forms and boundaries by enumerating
cosets, and generate 484 coordinate checks and four rejected claims.
They compute the expected tangent vectors by multiplying dual numbers
and the expected projective line residues from the exponents on the two charts.
The [derived affine tests](../tests/checks/derived.jhp) check 96 bar substitutions,
16 scalar actions and a class in degree 100. They compare 92 calculations
in a square-zero extension with vertex coordinates, and 16 induced maps
on π₁ with the two coordinate projections.
The [scheme client](../tests/scheme.jhp) also checks a quotient map,
localization at zero divisors and an open subscheme on all three hosts.
[Yoneda tests](../testing/yoneda.jhp) enumerate all 256 endomaps of the
four functions on booleans. They compare the four natural ones and
their composites with the results of the Yoneda equivalence.
[Monad tests](../testing/monad.jhp) compare both ways of grouping all 27
sequences of three button presses with direct execution. They also
reject violations of naturality and each unit law. A [separate
example](../tests/monad_bad.jhp) satisfies both unit laws but fails
associativity.
[Figure eight tests](../testing/eightgroup.jhp) compare 156 based loops
with reduced words and torus degrees. They also run the native stack
on 1,371 words with and without optimization.
[Quotient tests](../testing/quotient.jhp) check 588 equations for signed
division, residues, sums and witnesses of equality of classes.
[Nested recursion tests](../testing/rose.jhp)
fold 120 generated trees in two ways and check 36 Ackermann values.
The negative cases include functions that consume a recursive value
in the first or a later argument. The Jihoop [list of branching
functions](https://jihoop-lang.github.io/jihoop/?lang=en&example=branch_lists#playground)
uses a positive result and requires a compiler that supports that form.
The [group and field proofs](../tests/algebra.jhp)
and [nested proofs](../tests/rose.jhp) run on all compiler hosts.

[Inductive-inductive tests](../testing/inductive.jhp) check variable
lookup in every bit environment through five bindings and generate
up to thirteen families indexed by earlier members of a single block.
[The example proofs](../tests/inductive.jhp) also test moving indices,
parameter transport and nested recursion.

## Replay the cubical proof files

Build the compiler and `jproof` from the same Jihoop checkout.
From the libmath root, start with the two light switch proofs.

```sh
(cd ../jihoop && ./bootstrap/stage1)
export PATH="$PWD/../jihoop/out:$PATH"
jihoop -C ../jihoop build jproof
jihoop test replay/switches
```

`jproof` checks two theorems against their exported goals. The first
uses `decide`. The second uses associativity and two other laws of XOR.
Run `jihoop test replay replay_errors` for both optional groups.

The [replay tests](../tests/checks/replay.jhp) check natural number induction,
lists, vectors, path laws, truncation, the circle, the torus and the sphere.
The [rose tree proofs](../data/rose.jhp) start at a tree or at its
list of children. The [nested client](../tests/rose.jhp) also changes
the container to a vector, nests a list twice and constructs children
on the boundary of a path. Selecting the tree motive for a forest
is rejected even when the two traversals have the same methods.
For [typed syntax](../data/context.jhp), the reader reconstructs the
interpretations of contexts, types and terms in one induction. Removing
the argument from the extended environment breaks the codomain in the
beta law. In [World](../topology/world.jhp), a path over the loop
exchanges two states. Fixing the far endpoint to the original state
breaks the boundary of the interpretation.
The [set laws](../foundations/sets.jhp) and the
[comparison of sheets and colors](../topology/sheets.jhp) use opaque
lemmas. The exported declarations include each used lemma's body.
The reader checks it once, then keeps the lemma opaque.
The [two tracks of Sheet](../topology/sheetcircle.jhp) form a circle.
The [degree two cover](../topology/doublingcover.jhp) uses this equivalence
to rule out a continuous choice of a half angle. The standalone reader
checks both statements and the bodies of the lemmas they use.
The [projection](../topology/sheetdegree.jhp) doubles winding.
The induced map on [fundamental groups](../topology/sheetloops.jhp)
does the same. The [deck involution](../topology/coverdeck.jhp) acts
twice as the identity on every fiber. [Freeness](../topology/deckfree.jhp)
uses connectedness of the total space. These proofs exercise shared
closed terms under different binders.
The [double cover classification](../tests/coverclasses.jhp) includes
sections and the action of negative winding. The [cover maps](../tests/covermaps.jhp)
example identifies maps over a connected base with maps commuting with
the loop action. It checks composition and the image of a marked label.
Changing just this image in the proof breaks a path endpoint.
The [lifting example](../tests/coverlifting.jhp) identifies the fundamental
group of a cover with a stabilizer. Its map to the base group computes by
projection. Lifting a representative back uses the supplied right inverse.
Substituting the left inverse breaks that computation. The group lemma
`inversePreserves` now unfolds to an opaque proof about the two operations,
so checking it does not require specializing unrelated group laws.
The [permutation group example](../topology/permutationtorsor.jhp)
checks that the equivalence sends the reference set to the regular
torsor. This case exercises shared substitutions and universe instances
under the default limits.
The [mapping client](../tests/map_induction.jhp) proves both composition laws
using `induction xs` and `simp`. It also maps a vector along a path between
lengths. Reversing the index path puts the vector in the wrong starting
fiber, which fails independently of the tactics used. For the
[torus](../topology/torus.jhp), the independent reader checks the four
edges of the square and both round trips used by univalence. Swapping
the axes preserves the corners but fails that check.

The [basepoint proofs](../topology/basechange.jhp) and
[universe squares](../topology/universecenter.jhp) test the action of
maps on loops and transport along a row. [Signed division](../algebra/intdivision.jhp)
checks the quotient equation and strict remainder bound. The two
[parity comparisons](../algebra/intremainders.jhp) use uniqueness of
division to compare the general algorithm with division by two.
The [periodic function](quotients.md#periodic-functions) checks cover
evaluation on representatives. The [fixed point checks](cyclic.md#fixed-points-of-several-turns)
cover addition of turns and evaluation of the reconstructed map. The
[cyclic cover proof](../topology/cyclicfinite.jhp) reads the actual
fiber point from a finite index. The [loop computation](../topology/cyclicpaths.jhp)
checks that transporting zero gives the translation code of a family loop.
The [translation checks](../tests/cyclicsymmetries.jhp) replay both
directions of transport on arbitrary fibers and the addition law.
Changing the result of the integer translation −1 + 2 from 1 to 0
in a certificate must fail.
For [path families](deck.md) the checks include uniqueness of marked
paths and reversal when moving the source.
The [fiber map proofs](deck.md#maps-from-the-fibers-of-a-function)
check evaluation and transport. At [period zero](cyclic.md#higher-fibers)
the checks recover the extra loop, prove the exact condition for
forgetting it and distinguish the components for a constant circle.

The [deck transformation proofs](deck.md#the-order-of-deck-transformations)
include the prefix law, composition of integer shifts and the two
noncommuting shifts on the figure eight.

For [cyclic cover recognition](circleclassification.md) the proof
reader checks transport of pointed families, both winding coordinates,
uniqueness of the period up to sign and the sheet read from each
path of families.

For [finite covers](circleclassification.md#the-space-of-finite-covers)
the checks include divisibility by the first positive return, the
exclusion of zero sheets, transport after forgetting a marking and
sethood of the path spaces.

For [subgroups of ℤ](circlesubgroups.md) the reader checks closure
under integer scaling, reconstruction of the marked cover and the
action of each coset representative on the family.
For [unmarked covers](circlemoduli.md) it also checks that the stabilizer
determines the component, that the sheets carry the quotient action and
that each positive sheet count gives K(ℤ/nℤ, 1).
The [period tests](circleperiod.md) recover the generator 2 from
the witness 6, replay the equivalence with excluded middle and
compute the periods of both conditional covers.
For [maps of covers](covermaps.md) the reader checks composition
of marked maps, rules out a map from the trivial circle family to
the double cover and identifies both cyclic map classifiers.

The generated `.jgoals` data in these tests checks the export workflow.
To bind a proof to a previously reviewed statement, keep the approved
goals and use `jproof proof.jcube approved.jgoals`.

## Independent mathematical checks

Run the optional translations with Agda 2.8.0 on `PATH`, or set
`AGDA` to the path to its executable.

```sh
jihoop test agda
```

The driver copies the modules into a fresh temporary directory, checks
[CheckAll.agda](../tests/CheckAll.agda) and removes the generated
interfaces. The files use `--safe --cubical` and Agda's built-in
modules. They cover univalence, the circle, torus, mutual and indexed
families, group univalence, fundamental groups and products, the
2-sphere, the free group on two generators, the figure eight as a
pushout, its universal cover and abelianization, the two-element
field, [the two-point spectrum and its stalks](geometry.md#independent-check),
[point-free compactness](../tests/CheckZariski.agda),
[normalized localization and its degree-one example](../tests/CheckLocalization.agda),
[the universal property of Kähler differentials](../tests/CheckDifferential.agda),
[the normalized bar and shifted module](derived.md#checking-and-computation),
the Yoneda lemma and full faithfulness, Kleisli composition,
the Writer monad, [cardinal equality, countable bijections and
diagonals](../tests/CheckCardinal.agda), [induction and the diagonal
on order types](../tests/CheckHartogs.agda), set truncation,
set quotients, the first isomorphism theorem for surjections, signed
parity, nested recursion and inductive-inductive interpretation.

These are hand translations of the arguments. The jihoop checker,
its computation rules and the generated binaries remain unverified.
For a difference in how the two systems compute transport, see the
[higher cell example](inductive.md#higher-cells).
