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
