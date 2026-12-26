# The second delooping of an abelian group

For a small abelian group A, the space K(A, 2) has a loop space equivalent
to [K(A, 1)](algebra.md#the-classifying-space-of-a-group). Looping once
more gives A with its original multiplication. The following proofs use
the [public entry](../delooping.jhp).

```jihoop check
import "@libmath/delooping.jhp" *

theorem first(A: Type, D: AbelianGroup(A))
    -> Equiv(Path(K2(A, D), k2Base(D), k2Base(D)), K1(A, fst(D))) {
    k2LoopEquiv(D)
}

theorem second(A: Type, D: AbelianGroup(A))
    -> GroupIso(DoubleLoop(K2(A, D), k2Base(D)), A, k2Group(D), fst(D)) {
    k2Pi2Iso(D)
}

theorem higher(A: Type, D: AbelianGroup(A), n: Nat)
    -> IsContr(fst(iteratedLoops(K2(A, D), k2Base(D), suc(suc(suc(n)))))) {
    k2Higher(D, n)
}
```

The elements of `K2Squares(D)` are actual squares with all four edges
constant. Their type is already a set by `k2SquaresSet`. The map
`k2Square` sends a group element to a square, and `k2Read` recovers the
element. The two round trips are `k2ReadBeta` and `k2SquareEta`.
The [client](../tests/k2.jhp) uses the first to separate the squares
labeled 1 and 0 over the integers.

```jihoop check
import "@libmath/delooping.jhp" *

theorem paste(A: Type, D: AbelianGroup(A), x: A, y: A)
    -> Path(K2Squares(D), k2Square(D, mul(fst(D), x, y)),
        concat(k2Square(D, x), refl(k2Base(D)), k2Square(D, y))) {
    k2Mul(D, x, y)
}
```

## Why label the loops?

Start with the groupoid K of A-torsors. The action of each g in A on a
torsor T commutes with the group action because A is abelian. It therefore
gives a [loop labeled g](../topology/klabels.jhp) at T. At the regular
torsor every loop has such a label. We keep these labels when forming the
component of K. This restricts the self-equivalences to those preserving
the labels.

A path from the labeled K to itself acts on torsors. Evaluate it at the
regular torsor. The proof that this gives an equivalence has two parts.

1. A comparison of two such actions at the regular torsor is invariant
   under all loops there. The labels give the required commuting squares.
   [Extension of invariant sections](../topology/ksections.jhp) transports
   the comparison out to every torsor. [Univalence](../topology/looplabels.jhp)
   then identifies the two paths.
2. For any torsor T, send Y to the torsor of equivariant maps T → Y
   with pointwise action. Any choice of t in T identifies this operation
   with the identity by evaluation at t. Invertibility and preservation
   of labels are propositions, so mere inhabitation of T suffices.
   The identity map of T gives a mark on the image of T. Thus the
   [inverse path](../topology/labeltranslation.jhp) sends the regular
   torsor to T.

## Universes and connectedness

The [component construction](../foundations/component.jhp) pairs each
point y with mere membership in the component of x. For X in `Type.{u}`,
`Mere(X)` can eliminate into any proposition in `Type.{u}` and itself
lives in `Type.{u + 1}`. Membership is a proposition, so projecting
away this witness induces an equivalence on path spaces.

The labeled groupoid lives in `Type2`. Its component K(A, 2) therefore
lives in `Type3`. [The construction](../topology/k2.jhp) records a path
`k2Model` to this pointed component, keeping the presentation abstract
when computing with concatenations. `k2Connected` extends a proof at the
basepoint to every point for proposition families in `Type2`.
`k2LoopsConnected` works for propositions at any level, using
`k2LoopEquiv` and connectedness of K(A, 1). Finally `k2Paths` shows
that every path space is a groupoid, proving 2-truncation at all points.

## Second cohomology of the sphere

The [sphere eliminator](../topology/sphere.jhp) works with targets in
any universe. A map S² → X is a point x of X together with a square
whose four edges stay at x. Fixing the point leaves precisely the
double loop space. The proof of [the pointed equivalence](../topology/sphereuniversal.jhp)
uses the path from the image of the pole to x to move the square to x.

```jihoop check
import "@libmath/secondcohomology.jhp" *

theorem based(X: Type3, x: X)
    -> Equiv(PointedMap.{0, 3}(Sphere, pole, X, x), DoubleLoop(X, x)) {
    pointedSphereEquiv(x)
}

theorem sphere(A: Type, D: AbelianGroup(A))
    -> GroupIso(SphereH2(D), A, sphereH2Group(D), fst(D)) {
    sphereH2Iso(D)
}
```

For X = K(A, 2) the pointed mapping space `SphereH2(D)` is itself a
set. Paste squares to add maps. The [group comparison](../topology/sphereh2.jhp)
proves H²(S², A) ≅ A and identifies the addition with the operation of A.
It uses [transfer of a group along an equivalence](../algebra/pullgroup.jhp),
which works even when the two carriers lie in different universes.

Forgetting the pointing gives the same cohomology classes.
`sphereH2Class(D, f)` assigns a value to an arbitrary map f.
`sphereH2Forget` shows that any path from f(pole) to the basepoint
gives the same value, because the loops at the basepoint are connected.
The [universal property](../topology/ordinaryh2.jhp) says that every
invariant with values in a small set B factors uniquely through A.
This states the result for ordinary cohomology without assuming
a small truncation of the entire function type.

```jihoop check
import "@libmath/secondcohomology.jhp" *

theorem ordinary(A: Type, B: Type, D: AbelianGroup(A), s: IsSet(B))
    -> Equiv(A -> B, (Sphere -> K2(A, D)) -> B) {
    sphereH2Universal[A, B](D, s)
}

theorem integral(n: Int) -> Path(Int,
    sphereH2Class(integerAbelian, fst(sphereH2Rep(integerAbelian, n))), n) {
    sphereH2ClassBeta(integerAbelian, n)
}
```
