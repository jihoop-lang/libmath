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
When every `S(A)` is a proposition, `propertyIdentity` simplifies the
answer to an equivalence of the carriers alone.
