# Mathematics library

This manual uses the original Jihoop 0.30 syntax. To work with the `.jhl`
modules, use the [Jihoop 0.32 guide](https://github.com/jihoop-lang/libmath/blob/main/LAMBDA.md).

libmath is a collection of mathematical structures and proofs written in
Jihoop. Try the examples in your browser or [set up a local project](#run-locally).

## First proof

What happens when you flip a light switch twice? Press **Run** to see
the starting state and the result of each flip.

```jihoop run
import "@libmath/algebra/f2.jhp" { xor2 }

def toggle(light: Bool) = xor2(light, true)
theorem twice(light: Bool) ->
    toggle(toggle(light)) == light by decide

let start = false
let once = toggle(start)
println(start, once, toggle(once))
```

The output is `false true false`. [`xor2`](../algebra/f2.jhp) adds two bits
modulo two. Adding `true` flips the light. Change `start` to `true` and
predict the three values before you run it again.

Open the [full switch example](https://jihoop-lang.github.io/libmath/?lang=en&example=switches#playground)
to share it. Choosing a language or another example updates the address.
When you use **Back** or **Forward** between sections, the playground
shows the language and example in the restored address.
The link shares the original example. When you see **Draft saved in this tab**,
you can reload or switch examples and come back to your edits.
Press **Run** to try a restored draft. **Reset example** discards only
the current draft. If saving is unavailable, copy your code before leaving.

The theorem `twice` covers **both** starting states. The `==` in its
conclusion asks for a proof of `Path(Bool, toggle(toggle(light)), light)`.
The tactic `decide` checks each possible input.

1. Replace `by decide` with `by ?`. Jihoop shows the unfinished goal and
   suggests `by decide`. In the playground output, select the underlined
   file name and position to return to the error in the editor. Restore
   `by decide` to finish the proof.
2. Change `toggle(toggle(light))` to `toggle(light)` in the theorem.
   Jihoop finds a counterexample before running the program. When
   `light : Bool = true`, one flip leaves the light off.

## Why two flips cancel

What if we add the same bit `y` twice to a starting bit `x`?
When `y` is `false`, neither step changes `x`. When `y` is `true`,
we get the switch from the first proof. Here is one argument for both.

```jihoop check
import "@libmath/algebra/f2.jhp" { xor2, xorAssoc, xorSelf, xorZero }

theorem cancel(x: Bool, y: Bool) -> xor2(xor2(x, y), y) == x by {
    rw xorAssoc(x, y, y)
    rw xorSelf(y)
    exact xorZero(x)
}
```

Each `rw` rewrites part of the equation with a library theorem.
`xorAssoc` groups the two copies of `y` together. `xorSelf` replaces their
sum with `false`. The goal is now `xor2(x, false) == x`, exactly the
statement of `xorZero(x)`.

## A panel of 64 lights

[Select a group of lights](https://jihoop-lang.github.io/libmath/?lang=en&example=lamps.jihoop#playground)
by putting a 1 in each matching bit of a 64-bit mask.
With the last three lights in state `101` and mask `011`, flipping the two
rightmost switches gives `110`. Flip the same switches again to restore `101`.
In decimal, the program prints 5, 6 and 5.

The [checked module](../algebra/lamps.jihoop) uses bitwise exclusive or
to add in each copy of the two-element group. `bv_decide` proves cancellation
for every pair of words. It also proves that unselected lights stay unchanged.
Replace the second mask in `twice` with `1u64` to see why the masks must agree.
Run `jihoop test --offline lamps` in the checkout to test both claims.

## Run locally

Install [Jihoop 0.30.0](https://github.com/jihoop-lang/jihoop/releases/tag/v0.30.0).
Skip the first two commands if you already have a project.

```sh
jihoop init switches
cd switches
jihoop add libmath git https://github.com/jihoop-lang/libmath.git branch main
jihoop fetch
```

The shorter `jihoop add libmath` selects the same Git URL and branch.

Save the first program as `switches.jhp` next to `project.jhp` and run
`jihoop run --offline switches.jhp`. To pin libmath 0.2.2, replace
`branch main` with `tag v0.2.2` above. Commit `project.jhp` and
`jihoop.lock` together.

## Is minus one odd?

Save this proof as `odd.jhp` and run `jihoop check odd.jhp`. The first
import supplies parity. The next two bring the integer and natural
number constructors into scope.

```jihoop check
import "@libmath/algebra/parity.jhp" { oddInt }
import "@libmath/data/integer.jhp" { Below }
import "@libmath/data/nat.jhp" { zero }

theorem minusOneIsOdd : Path(Bool, oddInt(Below(zero)), true) { refl }
```

## Add one with two lemmas

Try the
[`simp` tactic](https://jihoop-lang.github.io/jihoop/docs/tactics/#equations)
with two lemmas from [the natural numbers module](../data/nat.jhp).
`plusSucRight` moves the successor outside the sum. Then `plusZeroRight`
reduces `plusNat(n, zero)` to `n` under the successor.

```jihoop check
import "@libmath/data/nat.jhp" { Nat, zero, suc, plusNat, plusSucRight, plusZeroRight }

theorem addOne(n: Nat) -> Path(Nat, plusNat(n, suc(zero)), suc(n)) by {
    simp only [plusSucRight, plusZeroRight]
}
```

Remove `plusZeroRight` from the list after `only` and check again to see
the remaining goal.

## What's new in 0.2.2

On the [playground](https://jihoop-lang.github.io/libmath/?lang=en#playground),
switch between examples without losing edits. Use Back and Forward to revisit
a draft. A diagnostic can take you to its source location in the editor.

## What's new in 0.2.1

The switch example runs a function and proves a law
about the same code. The [test guide](tests.md#replay-the-cubical-proof-files)
shows how to replay both the finite proof and the proof by rewriting
with the matching `jproof`. Existing imports and proofs still work.

From 0.2.0, follow the [degree of a sphere](algebra.md) to compute
π₂(S²) ≅ ℤ or classify [maps of connected circle covers](covermaps.md).
The [Kan extension](kan.md) and [Rezk completion](rezk.md) chapters
develop universal properties. For a calculation with dual numbers,
follow the coefficient of ε from the [cotangent complex](cotangent.md)
through the first three [derived Hodge pages](hodge.md).

## Find a module

For more practice, try [Boolean negation](https://jihoop-lang.github.io/jihoop/docs/tactics/). If you
already know groups, follow [winding numbers](hit.md#winding-numbers) into
[fundamental groups](algebra.md). For geometry, compare the
[point with a nilpotent](geometry.md#a-point-with-a-nonzero-nilpotent)
with its [derived self-intersection](derived.md#a-derived-self-intersection).

| Subject | Example import path | Further reading |
| --- | --- | --- |
| [Foundations](../foundations/) | `@libmath/foundations/cubical.jhp` | [Paths and univalence](https://jihoop-lang.github.io/jihoop/docs/cubical/), [quotients](quotients.md) |
| [Data](../data/) | `@libmath/data/integer.jhp` | [Vectors](families.md), [lists](nested.md), [typed syntax](inductive.md) |
| [Cardinals](../cardinal/) | `@libmath/cardinal.jhp` | [Countability, alephs, beths and limits](cardinal.md) |
| [Algebra](../algebra/) | `@libmath/algebra/group.jhp` | [Groups, rings and fields](algebra.md), [quotient groups](quotients.md) |
| [Algebraic geometry](../geometry/) | `@libmath/geometry.jhp` | [Ideals, spectra and schemes](geometry.md) |
| [Radicals and reduction](../reduced.jhp) | `@libmath/reduced.jhp` | [Nilpotents and quotients](affine.md) |
| [Prime separation](../descent/) | `@libmath/descent.jhp` | [Detecting a power](affine.md) |
| [Affine coordinates](../affine/) | `@libmath/affine.jhp` | [Global and principal sections](affine.md) |
| [Closed immersions](../closed/) | `@libmath/closed.jhp` | [Equations and factorization](affine.md) |
| [Gluing schemes](../gluing/) | `@libmath/gluing.jhp` | [Two open immersions](gluing.md) |
| [Polynomial algebras](../polynomial.jhp) | `@libmath/polynomial.jhp` | [Formal differentiation and substitution](differential.md) |
| [Kähler differentials](../differential/) | `@libmath/differential.jhp` | [Derivations, tangent spaces and exact sequences](differential.md) |
| [Cochain complexes](../cohomology/) | `@libmath/cohomology.jhp` | [Quotients and filtered complexes](derham.md) |
| [Differential forms](../derham/) | `@libmath/derham.jhp` | [De Rham cohomology and the Hodge filtration](derham.md) |
| [Čech cohomology](../cech/) | `@libmath/cech.jhp` | [Matching sections and total complexes](projective.md) |
| [The projective line](../projective/) | `@libmath/projective.jhp` | [Laurent polynomials, forms and residues](projective.md) |
| [Sheaves of modules](../sheaves/) | `@libmath/sheaves.jhp` | [Frames and reconstruction](bundles.md) |
| [Line bundles](../line/) | `@libmath/line.jhp` | [Gluing with a transition function](bundles.md) |
| [Chart coordinates](../charts/) | `@libmath/charts.jhp` | [Global sections and matching polynomials](bundles.md) |
| [Twists](../twist/) | `@libmath/twist.jhp` | [Twist cohomology and duality](twists.md) |
| [Derived algebraic geometry](../derived/) | `@libmath/derived/core.jhp` | [Derived affines, homotopy and examples](derived.md) |
| [Polynomial resolutions](../resolution/) | `@libmath/resolution/diagonal.jhp` | [Simplicial polynomial algebras](resolution.md) |
| [Simplicial modules](../simplicial/) | `@libmath/simplicial/normalized.jhp` | [Normalized chains and homology](cotangent.md) |
| [Cotangent complexes](../cotangent/) | `@libmath/cotangent/complex.jhp` | [Differentials and relations](cotangent.md) |
| [Derived Hodge pages](../hodge/) | `@libmath/hodge/term.jhp` | [Differentials and higher rows](hodge.md) |
| [Topology](../topology/) | `@libmath/topology/winding.jhp` | [The circle and torus](hit.md), [the Hopf family](hit.md#lift-a-square-through-the-hopf-family), [the figure eight](eight.md) |
| [Category theory](../category/) | `@libmath/category/yoneda.jhp` | [Presheaves](yoneda.md), [monads](monad.md) |

Use `@libmath/algebra.jhp` for the group, ring, field and quotient
libraries together. The collection `@libmath/commutative.jhp` supplies
ring homomorphisms, modules, split square-zero extensions, ideals,
quotient rings and localization. The geometry collection
`@libmath/geometry.jhp` re-exports these names. Use `@libmath/topology.jhp` for fundamental groups
and their computations. Use `@libmath/classifying.jhp` for
[presentation complexes and group torsors](algebra.md#the-classifying-space-of-a-group)
and [classification by monodromy](classifying.md). Use
`@libmath/firstcohomology.jhp` to compute [first cohomology](classifying.md#first-cohomology).
Use `@libmath/delooping.jhp` for [the construction of K(A, 2)](delooping.md).
Use `@libmath/secondcohomology.jhp` for [H² of the sphere](delooping.md#second-cohomology-of-the-sphere) and [the torus](delooping.md#second-cohomology-of-the-torus).
Use `@libmath/suspension.jhp` for [H² of suspensions](delooping.md#second-cohomology-of-suspensions).
Use `@libmath/universe.jhp` for [universe loops and double covers](universe.md).
Use `@libmath/coverings.jhp` for [coverings and frame torsors](coverings.md).
Use `@libmath/circlecovers.jhp` to [detect coverings by degree](cyclic.md#when-a-circle-map-is-a-covering),
[compute deck groups](cyclic.md#deck-transformations-of-a-circle-map) and
[lift one circle map through another](cyclic.md#lifting-one-circle-map-through-another).
Use `@libmath/deck.jhp` for [path families and universal covers](deck.md)
and [paths of cyclic covers](cyclic.md#paths-of-cyclic-covers).
The collections `@libmath/hit.jhp`,
`@libmath/families.jhp` and `@libmath/inductive.jhp` group examples
by the type of inductive definition they use.

For the other subject interfaces use `@libmath/foundations.jhp`,
`@libmath/data.jhp` and `@libmath/category.jhp`. These explicitly
[re-export names](https://jihoop-lang.github.io/jihoop/docs/modules/#publish-an-interface). Importing a single
module gives you its own public declarations and keeps the set of
proofs to check smaller. To compute the parity of a loop's winding
number, import both the loop and the construction that acts on it.

```jihoop check
import "@libmath/topology/circle.jhp" { loop }
import "@libmath/topology/loopparity.jhp" { loopParity }

theorem oneTurnIsOdd : Path(Bool, fst(loopParity)(loop), true) { refl }
```

The [total work limit](https://jihoop-lang.github.io/jihoop/docs/compiler/#cubical-work-limits) includes imports.
Each of `@libmath/geometry.jhp`, `@libmath/derived/core.jhp`,
`@libmath/derived/spec.jhp` and `@libmath/derived.jhp` fits the
default limit on its own. The last file includes the complete derived
self-intersection. For individual constructions see the
[derived import guide](derived.md#choose-an-import). If `proof.jhp`
needs both `geometry.jhp` and `derived.jhp`, run
`jihoop check --cubical-total 32000000 proof.jhp` to give that invocation
more room.

## Reuse a construction

Choose the module that defines the concept. For example, a proof about
natural numbers can import [nat.jhp](../data/nat.jhp).
[natset.jhp](../data/natset.jhp) adds the proof that any two
paths between the same numbers agree. [integer.jhp](../data/integer.jhp)
and [intset.jhp](../data/intset.jhp) follow the same split.

| If you need | Start with | Also used by |
| --- | --- | --- |
| `One` and `star` | [foundations/unit](../foundations/unit.jhp) | Empty environments and the whole open |
| `IsProp`, `IsSet` and subtypes | [foundations/sets](../foundations/sets.jhp) | Structures, sections and hom-sets |
| Products of sets | [foundations/product](../foundations/product.jhp) | Writer and direct products of groups |
| Binary operations and their preservation | [algebra/operation](../algebra/operation.jhp) | Group and ring homomorphisms |
| Associativity, identity and their laws | [algebra/monoid](../algebra/monoid.jhp) | Writer, groups and rings |
| Group homomorphisms | [algebra/grouphom](../algebra/grouphom.jhp) | Ring maps and group isomorphisms |
| Modules and linear maps | [algebra/module](../algebra/module.jhp) | Square-zero extensions and the π₀ action on πₙ |
| Linear isomorphisms | [algebra/moduleiso](../algebra/moduleiso.jhp) | Coordinates on the homotopy modules of derived affines |
| A commutative ring from operations and laws | [algebra/commlaws](../algebra/commlaws.jhp) | Localization and rings of sections |
| A category of structure-preserving maps | [category/structured](../category/structured.jhp) | Groups and rings |
| [Structure identity](univalence.md#structure-identity) | [foundations/structure](../foundations/structure.jhp) | Equivalences with a dependent path of structures |
| [Univalent categories](univalence.md#univalent-categories) | [category/univalent](../category/univalent.jhp) | Paths of sets and groups, cores and opposite categories |
| A diagram of rings | [category/ringcategory](../category/ringcategory.jhp) | Simplicial rings and restriction of sections |

The same definitions work at different [universe levels](https://jihoop-lang.github.io/jihoop/docs/cubical/#universe-parameters).
For example, a ring of sections lives in `Type1`. At each point a germ
lives in `Type`. The general theorem `mapZero` about ring homomorphisms
applies directly to evaluation between them.

```jihoop check
import "@libmath/algebra/ring.jhp" { ringZero }
import "@libmath/algebra/ringhom.jhp" { mapZero }
import "@libmath/geometry/ringsheaf.jhp" { RingSections, RingSheaf, ringsAt, sectionZero }
import "@libmath/geometry/sectionring.jhp" { sectionEvaluation, sectionRing }
import "@libmath/geometry/sheaf.jhp" { fiber }
import "@libmath/geometry/space.jhp" { Open, Points, Space }

theorem evaluateZero(T: Space, O: RingSheaf(T), U: Open(T), x: Points(T), u: fst(U)(x))
    -> Path(fiber(T, fst(O), x), fst(sectionZero(T, O, U))(x, u), ringZero(fst(ringsAt(T, O, x)))) {
    mapZero[RingSections(T, O, U), fiber(T, fst(O), x)](
        sectionRing(T, O, U), ringsAt(T, O, x), sectionEvaluation(T, O, U, x, u))
}
```

## Updating existing proofs

- Update the compiler and this package separately. Use `jihoop update libmath`
  to advance the dependency and commit the updated `jihoop.lock`.
- Import modules you use directly. For instance, add `data/integer.jhp`
  for `Int` when using vectors, `algebra/product.jhp` for products of
  groups when using Writer, and `foundations/univalence.jhp` for the
  univalence theorem when using sets. All three paths start at `@libmath/`.
  Use `@libmath/algebra/hom.jhp` when a proof needs `GroupIso`.
- Some proofs, including `propLine`, `homUnit` and `homInverse`, are now
  opaque. Their path endpoints still compute. A proof that unfolded a
  body at a variable dimension should use the stated path instead.
- `EnvUnit`, `startEnv`, `IsProp1`, `IsSet1` and `CommRingLaws1` still
  work. New code can use `One`, `star`, `IsProp`, `IsSet` and `CommRingLaws`.
- If you built `Coordinates` from pointwise proofs, call `makeCoordinates`.
  The stored proof now compares whole sections. Use `evaluateAt` for
  the map into a stalk.
- If you assembled `SimplicialRing` or `SimplicialHom` with nested pairs,
  use `makeSimplicialRing` and `makeSimplicialHom` with the same pointwise
  laws. Read the laws with `actId`, `actCompose` and `simplicialNatural`.
  The stored proofs now compare whole ring homomorphisms.
