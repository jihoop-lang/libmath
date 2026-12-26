# Classifying pointed maps by monodromy

Fix a small group G and a connected pointed type (X, a). A pointed map
from X to [K(G, 1)](algebra.md#the-classifying-space-of-a-group) amounts
to a family of G-torsors on X with one chosen element in the fiber at a.
The [classification theorem](../topology/pointed.jhp) identifies this
entire space with the set of homomorphisms π₁(X, a) → G. The theorem
also applies to nonabelian groups.

```jihoop check
import "@libmath/classifying.jhp" *

theorem classify(X: Type, a: X, c: BasedConnected(X, a), A: Type, G: Group(A))
    -> Equiv(PointedMap.{0, 1}(X, a, K1(A, G), kBase(G)),
        GroupHom(Pi1(X, a), A, fundamentalGroup(X, a), G)) {
    classifyPointed(a, G, c)
}

theorem torusMaps(A: Type, G: Group(A))
    -> IsSet(PointedMap.{0, 1}(Torus, origin, K1(A, G), kBase(G))) {
    pointedMapsSet(origin, G, torusConnected)
}
```

`BasedConnected(X, a)` asks for `Trunc(Path(X, a, x))` at each x. Thus
we need no simultaneous choice of paths from a. The [connectedness
lemmas](../topology/connected.jhp) convert this hypothesis to and from
contractibility of `SetTrunc(X)`. The circle, sphere, torus, figure eight
and presentation complex all have proofs in that module.

## Read a loop

Let u be the chosen element at a. Transport u around a loop p and find
the unique g carrying u to the result under the left action. That g is
the [monodromy](../topology/monodromy.jhp) of p. Transport commutes with
the action, so traversing p and then q gives the product in the same
order. Since G is a set, this calculation descends to loop classes.
`monodromyNatural` proves that pulling back the family along f
precomposes the homomorphism with π₁(f).

## Reconstruct a family

Starting with a homomorphism h, use a path p from a to x as a coordinate
chart at x. The change from p to q is given by

```text
t(p, q) = h([p · q⁻¹])
f(q)    = f(p) · t(p, q)
```

An element of the fiber is a [compatible assignment](../topology/coordinates.jhp)
f to all these charts. Left multiplication acts on assignments because
changes of coordinates multiply on the right. The group laws give
t(p, p) = 1 and t(p, r) = t(p, q) · t(q, r). Evaluation at any chart
is an equivalence with G. Mere existence of a chart suffices to prove
that this makes the fiber a torsor.

[markedFromRep](../topology/representation.jhp) marks the assignment
given by the constant path at a. Prefixes of a loop provide a lift of
this mark. Reading its endpoint recovers h. Conversely, for a given
family, the coordinate of v in chart p is the unique group element
taking the lifted mark along p to v. These coordinates give an
equivariant equivalence in each fiber, preserving the mark. The inverse
laws compare the full marked families and the full homomorphisms.

## Check the order in a free group

In the [presentation complex](algebra.md#realizing-a-group-as-a-fundamental-group),
the canonical marking sends each generator to itself. The following
calculation checks the traversal order and the inverse on the return path.

```jihoop check
import "@libmath/classifying.jhp" *

def b : GroupComplex(Word, freeGroup) { groupPoint(Word, freeGroup) }
def read : ComplexPi1(freeGroup) -> Word {
    fst(monodromy(b, freeGroup, regularMarked(freeGroup)))
}

theorem word : Path(Word, read(complexClass(freeGroup, mulWord(generatorA, generatorB))),
    mulWord(generatorA, generatorB)) { refl }

theorem changeChart : Path(Word, pathTransition(b, freeGroup, fst(complexPi1Iso(freeGroup)),
    b, refl, groupLoop(Word, freeGroup, generatorA)), inverseWord(generatorA)) { refl }
```

[regularMonodromy](../topology/classifier.jhp) proves agreement with the
regular cover for every group. More generally, `classifyPresentation`
identifies pointed maps from the presentation complex of G into K(H, 1)
with homomorphisms G → H. See the [public client](../tests/monodromy.jhp)
for both inverse laws and naturality.

## Forgetting the mark

For an unpointed map X → K(G, 1) there is no preferred origin in the
fiber at a. If d takes one mark u to another v, their monodromies satisfy

```text
h_v(z) · d = d · h_u(z)
```

The **same** d works for every loop class z. The
[change of mark proof](../topology/conjugation.jhp) also runs in reverse.
A simultaneous conjugator of two representations gives a path between
their reconstructed families after forgetting the marks.

[`FreeClasses(a, G)`](../topology/unpointed.jhp) quotients representations
by this relation. For connected X, `unpointedUniversal` proves that this
small set is a set truncation of the large mapping space X → K(G, 1).
For every set B in any universe, precomposing with `unpointed` gives an
equivalence between functions out of this quotient and functions from
the mapping space to B.

On the [circle](../topology/freeclasses.jhp), the resulting classes
are conjugacy classes of elements of G. In the free group, ab and ba
are distinct, but (ab)a = a(ba) witnesses conjugacy.

```jihoop check
import "@libmath/classifying.jhp" *

def ab : Word { mulWord(generatorA, generatorB) }
def ba : Word { mulWord(generatorB, generatorA) }

theorem different : Path(Word, ab, ba) -> Empty {
    verdictFalse(decideWord(ab, ba), refl)
}

def rotation : Conjugate(freeGroup, ab, ba) { (generatorA, refl) }

theorem classifyTurns(A: Type, G: Group(A)) -> Equiv(FreeClasses(base, G), ConjugacyClasses(G)) {
    circleFreeClasses(G)
}
```

## First cohomology

For a small abelian group A, [`H1(a, c, D)`](../topology/h1.jhp) models
the reduced first cohomology of a connected pointed type (X, a).
Here `c` witnesses connectivity and `D` supplies the group structure on A.
The equivalence `h1Classes` takes a pointed map X → K(A, 1) to the
homomorphism that records its periods on loops. These homomorphisms form
an [abelian group](../algebra/characters.jhp) under pointwise addition.
The domain group π₁(X, a) can be nonabelian.

The [circle eliminator](../topology/circle.jhp) accepts a target in any
universe. For the circle, `turnFamily` takes values in K(A, 1) in
`Type1`. Its monodromy `circleCharacter` has the chosen period on the
positive generator. Reversing the loop changes its sign.

```jihoop check
import "@libmath/firstcohomology.jhp" *

def step : H1(base, circleConnected, integerAbelian) {
    circleCharacter(integerGroup, intOne)
}

theorem reverse : Path(Int, fst(step)(loopClass(Circle, base, sym(loop))), Below(zero)) {
    refl
}

theorem torusPeriods : Path(Prod(Int, Int),
    fst(fst(torusH1Iso(integerAbelian)))(extendSquare(integerAbelian,
        eightHom(integerGroup, intOne, Below(zero)))), (intOne, Below(zero))) {
    refl
}
```

The [computations](../topology/h1spaces.jhp) give isomorphisms of groups.

| Source X | H¹(X; A) | Proof |
| --- | --- | --- |
| Circle | A | `circleH1Iso` |
| Two-sphere | 0 | `sphereH1Iso` |
| Figure eight | A × A | `eightH1Iso` |
| Torus | A × A | `torusH1Iso` |
| Presentation complex of G | Hom(G, A) | `complexH1Iso` |

`pullH1` precomposes a character with π₁(f). The proofs `pullH1Id` and
`pullH1Compose` give the contravariant functor laws. `h1ClassesNatural`
identifies this pullback with precomposition of pointed maps.
For the [map attaching a square](eight.md), `attachH1Iso` proves that the
pullback itself is an isomorphism. The square makes the two generators
commute, a relation their images in A already satisfy. The inverse
`extendSquare` computes the two signed periods in the example.

For abelian A, conjugation fixes every character. The equivalence
[`ordinaryH1`](../topology/ordinaryh1.jhp) identifies the set of unpointed
classes with H¹. Thus the same group also computes ordinary first
cohomology for connected X. `periods` reads an unmarked family and
`periodsMark` agrees with every choice of mark. The [client](../tests/unpointed.jhp)
checks these laws and the change from marked to free classes in the
example above.

## Moving the basepoint and changing coefficients

For a map f from X to Y with a chosen point a in X, `pullH1` uses f(a)
as the point of Y. Use [`pullOrdinaryH1`](../topology/h1pullback.jhp)
when Y already has a point b. It first precomposes the reconstructed
family with f, then reads the periods at a. This construction needs no
path from b to f(a). Only the proof of additivity uses connectivity to
reduce to the case b = f(a).

`pullOrdinaryHomotopy` proves that homotopic maps induce the same
homomorphism. `h1AlongEquiv` sends any equivalence to a group
isomorphism. Applying it to the identity gives `changeH1Base`.

In the other direction, a [coefficient homomorphism](../topology/h1coefficients.jhp)
A → B sends each A-valued period to its image in B. The identity and
composition laws hold for whole homomorphisms. `pullH1Coefficients`
proves that changing coefficients commutes with the based pullback.
For example, doubling the integer coefficients doubles the period of
the generator of the circle.

```jihoop check
import "@libmath/firstcohomology.jhp" *

theorem arbitraryMap(f: Circle -> Circle, b: Circle, d: BasedConnected(Circle, b),
    A: Type, D: AbelianGroup(A))
    -> GroupHom(H1(b, d, D), H1(base, circleConnected, D),
        h1Group(b, d, D), h1Group(base, circleConnected, D)) {
    pullOrdinaryH1(f, base, b, circleConnected, d, D)
}

def double : GroupHom(Int, Int, integerGroup, integerGroup) {
    sumHom[Int, Int](integerGroup, integerAbelian, idHom(integerGroup), idHom(integerGroup))
}

theorem twice : Path(Int, fst(fst(changeH1Coefficients(base, circleConnected, integerAbelian,
    integerAbelian, double))(circleCharacter(integerGroup, intOne)))(circleGenerator), Above(suc(suc(zero)))) {
    refl
}
```

## Extending a torsor along a homomorphism

A group homomorphism k from G to H gives a pointed map K(G, 1) → K(H, 1).
The [construction](../topology/kmap.jhp) uses every point of a G-torsor
as a coordinate chart. The transition from u to v is k(d), where d is
the unique group element with d · v = u. For the regular torsor,
d = u · v⁻¹. Taking u = ab and v = b therefore cancels the final b.

`kMapPoint` sends a mark on the original torsor to the corresponding mark
on the extension. By [transport naturality](../foundations/cubical.jhp),
lifting a mark along a path commutes with applying this map. The square
below witnesses the effect on loops. Its vertical sides are the canonical
loop for k(g) and the image of the loop for g. Both horizontal sides
are the frame of the new mark.

```jihoop check
import "@libmath/classifying.jhp" *

def coord : Word {
    fst(kMapPoint(freeGroup, freeGroup, idHom(freeGroup), kBase(freeGroup),
        mulWord(generatorA, generatorB)))(generatorB)
}

theorem cancelLast : Path(Word, coord, generatorA) { wordExt(coord, generatorA, refl) }

theorem square(A: Type, B: Type, G: Group(A), H: Group(B), k: GroupHom(A, B, G, H), g: A)
    -> PathP(path i => Path(K1(B, H), kLoop(H, fst(k)(g), i), kMap(G, H, k, kLoop(G, g, i))),
        sym(snd(kMapPointed(G, H, k))), sym(snd(kMapPointed(G, H, k)))) {
    kMapSquare(G, H, k, g)
}
```

[Every equivariant map of torsors](../topology/equivariant.jhp) for
the same group is invertible. Applying this to evaluation on the
original charts yields [`kMapCompose`](../topology/kfunctor.jhp).
The proofs `mapMarkedId` and `mapMarkedCompose` include the marks.

For an arbitrary family, [`monodromyMap`](../topology/kmonodromy.jhp)
postcomposes the monodromy homomorphism with k and
[`unpointedMap`](../topology/kclasses.jhp) does the same on conjugacy
classes. For abelian groups, [`periodsMap`](../topology/h1kmap.jhp)
identifies this operation with the change of coefficients on H¹.
`pullOrdinaryCoefficients` proves that it commutes with pullback even
when the map moves the basepoint. See the [client](../tests/kfunctor.jhp).
