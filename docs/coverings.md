# Coverings and frame torsors

An unordered pair of elements has two possible labelings by Booleans.
The labelings form a torsor for the permutation group. Choosing a
labeling picks an origin and forgetting it restores the symmetry.

The [coverings module](../coverings.jhp) gives this construction for any
small set A. Its component in the universe consists of types X merely
equivalent to A. A frame of X is an equivalence from A to X. Permutations
act on [frames](../topology/permutationtorsor.jhp) by precomposition.

```jihoop check
import "@libmath/coverings.jhp" *

theorem names(A: Type) -> IsContr(Sigma(X: TypeComponent(A), Equiv(A, fst(X)))) {
    framedTypesContr(A)
}

theorem classify(A: Type, s: IsSet(A)) -> Equiv(TypeComponent(A), K1(Equiv(A, A), permutationGroup(A, s))) {
    permutationDelooping(A, s)
}
```

## Why the frame construction is an equivalence

Univalence turns a frame into a path from the reference type. The total
space of types with a frame therefore contracts to A with the identity
frame. The [criterion for torsor families](../topology/torsorcriterion.jhp)
then proves the equivalence with K(Sym A, 1).

```jihoop check
import "@libmath/coverings.jhp" *

theorem criterion(X: Type1, A: Type, G: Group(A), f: X -> K1(A, G))
    -> Equiv(BiInv(X, K1(A, G), f), IsContr(Sigma(x: X, torsorSet(G, f(x))))) {
    torsorCriterion.{1}[X, A](G, f)
}
```

In detail, a map is an equivalence exactly when all its
[fibers are contractible](../foundations/fibers.jhp). The codomain K(G, 1)
is connected, so it suffices to inspect the fiber over the regular torsor.
An identification with the regular torsor is the choice of a point,
which makes this fiber equivalent to the total space of the family.

## Double covers of the circle

For A = Bool the permutation group has two elements. Changing groups
along this isomorphism [identifies unordered pairs](../topology/covertorsors.jhp)
with K(ℤ/2, 1). Thus the [space of double covers](universe.md#symmetries-of-double-covers)
has two components, each a copy of K(ℤ/2, 1). The second coordinate is
the bit describing the monodromy around the circle.

```jihoop check
import "@libmath/coverings.jhp" *

theorem two : Equiv(TwoElement, K1(Bool, fst(f2Add))) { twoElementDelooping }

theorem covers : Equiv(DoubleCover, Prod(K1(Bool, fst(f2Add)), Bool)) { doubleCoverDelooping }

theorem code(F: DoubleCover) -> Path(Bool, snd(fst(doubleCoverDelooping)(F)), coverCode(F)) { refl }
```

## Covers over a connected base

Fix a point a of a small type X. A witness of `BasedConnected(X, a)`
gives a mere path from a to each x. To specify an
[unmarked cover](../topology/coverclass.jhp) with sheets modeled on A,
give a family and a mere equivalence from its fiber at a to A.
Connectedness propagates this condition to every fiber. Taking frames
then gives a map from X to K(Sym A, 1), and this construction is an
equivalence of spaces.

A [marked cover](../topology/coverrepresentation.jhp) carries a path
from the fiber at a to A. This choice of labels turns the monodromy
into a homomorphism from π₁(X, a) to Sym A. A loop p followed by q
acts by the permutation for p followed by the permutation for q.

```jihoop check
import "@libmath/coverings.jhp" *

theorem families(X: Type, a: X, c: BasedConnected(X, a), A: Type, s: IsSet(A))
    -> Equiv(UnmarkedFamily(X, a, A), X -> K1(Equiv(A, A), permutationGroup(A, s))) {
    classifyCovers(a, c, A, s)
}

theorem marked(X: Type, a: X, c: BasedConnected(X, a), A: Type, s: IsSet(A))
    -> Equiv(MarkedCover(X, a, A), GroupHom(Pi1(X, a), Equiv(A, A), fundamentalGroup(X, a), permutationGroup(A, s))) {
    classifyMarkedCovers(a, c, A, s)
}
```

The [action on labels](../topology/coveraction.jhp) has a direct
calculation. Take the label back to the fiber, transport around the
loop, then read off the label. For the color cover a single turn sends
false to true.

```jihoop check
import "@libmath/coverings.jhp" *

def action : CoverRepresentation(Circle, base, Bool, boolSet) {
    coverRepresentation(base, circleConnected, Bool, boolSet, (Color, refl))
}

theorem turn : Path(Bool, fst(fst(action)(loopClass(Circle, base, loop)))(false), true) {
    coverAction(base, circleConnected, Bool, boolSet, (Color, refl), loop, false)
}
```

`coverFromRepAction` computes this transport for the cover built from
any representation. Equal actions give a path of marked covers by
`coverExt`, and `coverPull` identifies pullback with precomposition on
the fundamental group. When labels are forgotten, `coverClassForget`
gives the simultaneous conjugacy class of the representation.
`coverUniversal` shows that every set-valued invariant of unmarked
covers factors uniquely through this class.
