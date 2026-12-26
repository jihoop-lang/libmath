# Proving univalence

Apply gluing and transport from the [kernel guide](https://jihoop-lang.github.io/jihoop/docs/cubical/) to a path between types.

```jihoop check
import "@libmath/foundations/cubical.jhp" { concatTypes, equiv, ua }
import "@libmath/foundations/univalence.jhp" { typePathExt }

def neg(x: Bool) -> Bool { !x }

theorem twice(x: Bool) -> Path(Bool, neg(neg(x)), x) {
    if x { refl } else { refl }
}

def flip : Equiv(Bool, Bool) { equiv(neg, neg, twice, twice) }

def toggle(x: Bool) -> Bool { transport(ua(flip), x) }

theorem computes : Path(Bool, toggle(true), false) { refl }

def flippedTwice : Path(Type, Bool, Bool) { concatTypes(ua(flip), Bool, ua(flip)) }

theorem orderTwo : Path(Path(Type, Bool, Bool), flippedTwice, refl(Bool)) {
    typePathExt(flippedTwice, refl(Bool), twice)
}
```

Try changing `false` in `computes` to `true`. Both endpoints are computed
before checking `refl`, so the compiler reports `false != true`.
Replacing `neg` with a constant also fails, this time in the proof of
`twice`. The compiler checks every logical declaration, even an unused one.

The flip path differs from the constant path. Transporting `true` along
them gives different answers. The theorem `orderTwo` proves that doing
the flip twice gives the constant path, up to a path between paths.
It uses `typePathExt` to reduce that question to `twice`, the proof that
the two transports agree on every input.

## What the proof establishes

Run `jihoop check foundations/univalence.jhp`. The theorem
`univalence` applies to any two types in the same universe.

```text
theorem univalence.{u}(A: Type.{u}, B: Type.{u}) -> Equiv(Path(Type.{u}, A, B), Equiv(A, B))
```

[The proof](../foundations/univalence.jhp) uses `pathToEquiv` as the forward map
and `ua` as both inverses. `uaRight` promotes pointwise computation to a
path between whole equivalences by showing that inverse witnesses form
a proposition. `uaEta` proves the other direction by filling squares.
The argument uses the primitive composition and gluing rules of this
compiler. There is no proof placeholder, axiom declaration, or automatic
identification of arbitrary paths.

### Independent check of the argument

[CheckUa.agda](../tests/CheckUa.agda) is a manual translation of the
two inverse laws and the boolean example. It proves that the two
inverse witnesses give the contractible fibers required by Agda's
`Glue`. The module enables `--safe` and `--cubical` and uses only
Agda's built-in modules. This checks the mathematics separately from
jihoop. The translation and the implementation of the checker remain
unverified.

This optional check was tested with Agda 2.8.0. Run it from the project
root to keep generated Agda files in `out/`.

```sh
mkdir -p out/agda
cp tests/CheckUa.agda out/agda/
(cd out/agda && agda --no-libraries --ignore-interfaces CheckUa.agda)
```

## Inverses across universes

A map between different universe levels can still be an equivalence.
The [fiber argument](../foundations/reindex.jhp) proves that its
inverse data form a proposition without forming a path between its
source and target types.

```jihoop check
import "@libmath/foundations/equivalence.jhp" { BiInv, reflectBiInv }
import "@libmath/foundations/proposition.jhp" { IsProp }
import "@libmath/foundations/reindex.jhp" { isBiInvProp }

theorem unique(A: Type, B: Type1, f: A -> B) -> IsProp(BiInv(A, B, f)) {
    isBiInvProp.{0, 1}[A, B](f)
}

theorem cancel(A: Type1, B: Type, C: Type2, f: A -> B, e: Equiv(B, C),
    h: BiInv(A, C, fn x => fst(e)(f(x)))) -> BiInv(A, B, f) {
    reflectBiInv[A, B, C](f, e, h)
}
```

`equivFiberContr` contracts each fiber of an equivalence by reindexing
the singleton of paths ending at a point. For an equivalence f, the left
and right inverse witnesses are the fibers over the identity of
`precomposeEquiv` and `postcomposeEquiv`. These witnesses can use
different inverse functions. [reflectBiInv](../foundations/equivalence.jhp)
uses each witness separately when cancelling an equivalence after f.

For a composite `composeEquiv(e, d)`, both inverse functions compute
by applying the corresponding inverse of d and then that of e. The
proofs of the inverse laws are opaque so using these functions avoids
normalizing the composition squares. The [cubical client](../tests/cubical.jhp)
checks both formulas with three different universe levels.

When replacing the forward map by a pointwise equal function,
[`homotopicEquiv`](../foundations/homotopy.jhp) keeps both inverse
functions unchanged. The two inverse laws follow by concatenating
the pointwise paths with the old laws. This lets the inverse keep
computing even when the pointwise paths are opaque.

```jihoop check
import "@libmath/foundations/homotopy.jhp" { homotopicEquiv }

theorem sameInverse.{u, v}[A: Type.{u}, B: Type.{v}](e: Equiv(A, B), f: A -> B,
    p: (x: A) -> Path(B, fst(e)(x), f(x)), y: B) -> {
    let d = homotopicEquiv[A, B](e, f, p)
    Path(A, fst(snd(snd(d)))(y), fst(snd(snd(e)))(y))
} { refl }
```

## Paths of set-valued families

For `F, G : X -> Type`, suppose every `G(x)` is a set.
[familyPathSet](../foundations/effective.jhp) proves that paths from
`F` to `G` form a set. It asks for no assumption on `X` or the fibers
of `F`. Function extensionality reduces the problem to a product of
path types between fibers. By univalence each path is determined by
its action on elements, and functions into a set form a set.
If a proposition on families ensures that every fiber is a set,
`familySubtypeGroupoid` proves that the families satisfying it form a
groupoid. The [unmarked circle covers](circlemoduli.md) give an example.

```jihoop check
import "@libmath/foundations.jhp" *

theorem intoBits(X: Type2, F: X -> Type)
    -> IsSet(Path(X -> Type, F, fn x => Bool)) {
    familyPathSet.{2, 0}[X](F, fn x => Bool, fn x => boolSet)
}
```

For [finite covers of the circle](circleclassification.md#the-space-of-finite-covers)
this gives a set of paths even when the numbering of the sheets is
available only under propositional truncation.

## Structure identity

A point of `Structured(S)` pairs a carrier `A` with a structure in
`S(A)`. The equivalence `structureIdentity(S, X, Y)` characterizes a path
from `X` to `Y` by two pieces of data. Choose an equivalence `e` of the
carriers and a dependent path from the first structure to the second
over `i ↦ S(ua(e, i))`. The pair has type `StructuredEquiv(S, X, Y)`.
The inverse `structurePath` pairs these two lines pointwise.

Take `S(A) = A` to mark a point. Negation sends the marked point
`false` to `true`. Transporting the other point along the resulting
path of pointed types computes the same negation.

```jihoop check
import "@libmath/foundations/cubical.jhp" { uaLine }
import "@libmath/foundations/structure.jhp" *
import "@libmath/topology/sheets.jhp" { colorSwap }

def Point(A: Type) -> Type { A }
def off : Structured(Point) { (Bool, false) }
def on : Structured(Point) { (Bool, true) }
def swap : StructuredEquiv(Point, off, on) { (colorSwap, uaLine(colorSwap, false)) }

theorem swapsOther : Path(Bool, transport(path i => fst(structurePath(Point, off, on, swap, i)), true), false) {
    structurePathBeta(Point, off, on, swap, true)
}
```

The [proof](../foundations/structure.jhp) separates a path of pairs
with `sigmaPathData`, then uses `reindexSigma` to change the base from
paths of types to equivalences. The carrier and structure can live in
different universes. The structure can have higher paths. For example,
[the circle test](../tests/structure_identity.jhp) recovers a winding of
one from a bundled loop whose carrier equivalence is the identity.
`pathStructure` extracts both components from an arbitrary path.
When every `S(A)` is a proposition, `propertyIdentity` simplifies the
answer to an equivalence of the carriers alone.

## Univalent categories

In any category `C`, `idToIso(C, x, y, p)` transports the identity of `x`
along an object path `p` from `x` to `y`. A witness `U : IsUnivalent(C)`
means that this map is an equivalence for every pair of objects.
`categoryUnivalence` returns that equivalence. Its inverse `isoToPath`
comes with the two laws `isoToPathBeta` and `isoToPathEta`.

The forward arrow computes by transport in the hom type.
`idToIsoTransport` identifies the whole isomorphism with transport of
the identity isomorphism. The inverse witness stays opaque so checking a
large presheaf category can skip normalizing both triangle proofs.

For instance, inversion of the additive group of integers gives a loop
of groups. Transporting 1 around the loop produces −1.

```jihoop check
import "@libmath/algebra/grouppath.jhp" { Groups }
import "@libmath/algebra/hom.jhp" { inversionIso }
import "@libmath/algebra/intgroup.jhp" { integerAbelian, integerGroup }
import "@libmath/category.jhp" { Iso, allGroups, allGroupsUnivalent, groupIsoAction, groupIsoToCat, isoToPath }
import "@libmath/data/integer.jhp" { Int, down, intZero, up }

def integers : Groups { (Int, integerGroup) }
def negate : Iso(allGroups, integers, integers) {
    groupIsoToCat(integers, integers, inversionIso(integerAbelian))
}
def sign : Path(Groups, integers, integers) {
    isoToPath(allGroups, allGroupsUnivalent, integers, integers, negate)
}
theorem signChange : Path(Int, transport(path i => fst(sign(i)), up(intZero)), down(intZero)) {
    groupIsoAction(integers, integers, negate, up(intZero))
}
```

`allSetsUnivalent.{u}` and `allGroupsUnivalent.{u}` apply to the
categories of all sets and groups with carriers in universe `u`.
The first uses `propertyIdentity` for sethood. The second uses
[group univalence](algebra.md#paths-of-groups). In each case
`univalentBy` proves the result for the canonical map by checking
that the concrete path equivalence sends reflexivity to the identity.
The inverse retains its computation rule, `setIsoAction` or `groupIsoAction`.

Object paths in a univalent category form sets by `objectPathSet`, so
two paths agree as soon as their induced forward arrows agree
(`objectPathExt`). Automorphisms can still give distinct loops. The
[Boolean test](../tests/univalent_categories.jhp) proves that the swap
loop differs from reflexivity. It also proves that indexing the same
set by two distinct labels can give a category that fails univalence.

`coreUnivalent` and `oppositeUnivalent` preserve univalence. Combining
it with [Yoneda](yoneda.md#isomorphic-representables) gives
`yonedaObjectIso`, an equivalence between object paths and natural
isomorphisms of representables.

### Objects over a fixed base

In the [slice category](../category/univalentslice.jhp) over $b$, objects
are arrows $f : X \to b$. To identify $f$ with $g : Y \to b$ by an
isomorphism, give an isomorphism $d : X \cong Y$ and a commuting triangle
$g \circ d = f$. The inverse triangle follows by cancellation.
`sliceIsoEquiv` proves that these data exactly describe isomorphisms
in the slice.

If the original category is univalent, `sliceUnivalent` converts this
isomorphism into a path of objects over $b$. The [predicate example](../tests/slice_univalence.jhp)
compares the identity and negation on `Bool` over the same base. Swapping
their domains gives a path that carries `false` to `true`. Using the
identity on the domains would violate the triangle.
