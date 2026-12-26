# Maps of connected circle covers

Take two connected covers C and D of the circle. A map over the
circle sends each point of C to a point of D over the same base
point. It must commute with transport. If a sheet `x` returns
after `z` turns, its image must return too.

This gives an inclusion of [stabilizers](circlemoduli.md), from the
source to the target. It is the only condition. Given `x`, the
[map classification](../topology/circlecovermaps.jhp) records its
image in D and the proof of inclusion. The image computes by
evaluation.

```jihoop check
import "@libmath/deck.jhp" *

theorem maps(C: ConnectedCircleCovers, x: fst(C)(base), D: ConnectedCircleCovers)
    -> Equiv((t: Circle) -> fst(C)(t) -> fst(D)(t),
        Prod(fst(D)(base), SubgroupInclusion(integerGroup, circleStabilizer(C), circleStabilizer(D)))) {
    connectedCoverMaps(C, x, D)
}

theorem evaluate(C: ConnectedCircleCovers, x: fst(C)(base), D: ConnectedCircleCovers, f: CircleCoverMap(C, D))
    -> Path(fst(D)(base), fst(fst(connectedCoverMaps(C, x, D))(f)), f(base, x)) { refl }
```

## Specify the image

Write `CircleInclusion(C, D)` for the inclusion of the two
stabilizers. If the map must send `x` to `y`, this proposition
classifies the entire type of such marked maps. In particular,
any two solutions agree.

```jihoop check
import "@libmath/deck.jhp" *

theorem marked(C: ConnectedCircleCovers, x: fst(C)(base), D: ConnectedCircleCovers, y: fst(D)(base))
    -> Equiv(Sigma(f: CircleCoverMap(C, D), Path(fst(D)(base), f(base, x), y)), CircleInclusion(C, D)) {
    markedCircleMaps(C, x, D, y)
}

theorem unique(C: ConnectedCircleCovers, x: fst(C)(base), D: ConnectedCircleCovers, y: fst(D)(base))
    -> IsProp(PointedFamilyMap[Circle](base, fst(C), x, fst(D), y)) { markedCircleMapUnique(C, x, D, y) }
```

The inverse `mapByInclusion` takes a walk from `x` to the same
walk from `y`, including walks in the negative direction.
[Identity and composition](../topology/circlemaplaws.jhp)
follow by checking the chosen sheet. Composing maps amounts to
composing their inclusions when the markings match.

```jihoop check
import "@libmath/deck.jhp" *

theorem acts(C: ConnectedCircleCovers, x: fst(C)(base), D: ConnectedCircleCovers, y: fst(D)(base),
    h: CircleInclusion(C, D), z: Int)
    -> Path(fst(D)(base), mapByInclusion(C, x, D, y, h, base, turnOrbit(fst(C), x, z)), turnOrbit(fst(D), y, z)) {
    mapByInclusionTurns(C, x, D, y, h, z)
}
```

## Forget the sheets

The existence of a map is equivalent to inclusion even when
neither cover comes with a sheet. The proof uses mere existence
of points on each side, so its conclusion is truncated. Every
actual map is surjective on every fiber. One point belongs to
its image, and the total space of D is connected.

```jihoop check
import "@libmath/deck.jhp" *

theorem forget(C: ConnectedCircleCovers, D: ConnectedCircleCovers)
    -> Equiv(Trunc(CircleCoverMap(C, D)), CircleInclusion(C, D)) { connectedCoverMapExists(C, D) }

theorem onto(C: ConnectedCircleCovers, D: ConnectedCircleCovers, f: CircleCoverMap(C, D), t: Circle)
    -> Surjective(fst(C)(t), fst(D)(t), f(t)) { connectedCoverMapOnto(C, D, f, t) }
```

## Compare cyclic maps

For [cyclic covers](cyclic.md), inclusion mℤ ⊆ nℤ means that
`n` divides `m`. Reading the image of sheet zero gives the usual
offset. [cyclicInclusionComparison](../topology/cyclicinclusion.jhp)
identifies the two equivalences. In particular,
`cyclicBuildByInclusion` identifies the inverse construction with
reduction followed by translation.

```jihoop check
import "@libmath/deck.jhp" *

theorem inclusion(m: Int, n: Int)
    -> Equiv(CircleInclusion(generatedCover(m), generatedCover(n)), IntDivides(n, m)) {
    cyclicInclusion(m, n)
}

theorem sameClassification(m: Int, n: Int)
    -> Path(Equiv(CyclicMap(m, n), Prod(IntMod(n), IntDivides(n, m))), cyclicMapsByInclusion(m, n), cyclicMaps(m, n)) {
    cyclicInclusionComparison(m, n)
}
```

At modulus zero we get the universal cover. It maps to each cyclic
cover. A map in the opposite direction forces the source modulus
to vanish. Reversing the sign leaves the subgroup unchanged.

```jihoop check
import "@libmath/deck.jhp" *

theorem fromUniversal(n: Int) -> CircleInclusion(generatedCover(intZero), generatedCover(n)) {
    let h = inc(FiberOf(Int, Int, mulInt(n), intZero), (intZero, refl))
    fst(snd(snd(cyclicInclusion(intZero, n))))(h)
}

theorem toUniversal(m: Int, h: CircleInclusion(generatedCover(m), generatedCover(intZero)))
    -> Path(Int, m, intZero) {
    fst(zeroIntDivides(m))(fst(cyclicInclusion(m, intZero))(h))
}

theorem negativeDouble : CircleInclusion(generatedCover(negInt(intTwo)), generatedCover(intTwo)) {
    fst(snd(snd(cyclicInclusion(negInt(intTwo), intTwo))))(magnitudeDivides(intTwo, negInt(intTwo), refl))
}
```

## Work over another base

For an arbitrary small base X, interpret a family map F → G as a
section of G pulled back to the total space of F. When this total
space is connected, [fixed sections](../topology/fixedsections.jhp)
are determined by the values fixed by its loops. Such loops
project to loops in X that return the chosen point to itself.

It therefore suffices to check that each return of the source point
is also a return of the target point. The [general result](../topology/familyreturns.jhp)
only needs the target fiber there to be a set. Its universe can
be larger than that of X.

```jihoop check
import "@libmath/coverings.jhp" *

theorem pointed(X: Type, a: X, F: X -> Type, r: F(a), c: BasedConnected(Sigma(x: X, F(x)), (a, r)),
    G: X -> Type2, s: IsSet(G(a)), y: G(a))
    -> Equiv(PointedFamilyMap.{0, 0, 2}[X](a, F, r, G, y),
        (p: Path(X, a, a)) -> Path(F(a), transport(path i => F(p(i)), r), r)
            -> Path(G(a), transport(path i => G(p(i)), y), y)) {
    pointedFamilyMaps.{2}[X](a, F, r, c, G, s, y)
}
```

On the circle, [turnMaps](../topology/turnmaps.jhp) tests the
integer representatives of loops. For instance, the constant family
of circles has a connected total space. A single turn fixes every
source point. It exchanges the two sheets of the double cover, so
there can be no map over the circle from that family to this cover.

```jihoop check
import "@libmath/deck.jhp" *
import "@libmath/algebra/intdecide.jhp" { decideIntDivides }
import "@libmath/topology/connected.jhp" { circleConnected, productConnected }

theorem byTurns(P: Circle -> Type, r: P(base), c: BasedConnected(Sigma(t: Circle, P(t)), (base, r)),
    Q: Circle -> Type1, s: IsSet(Q(base)))
    -> Equiv((t: Circle) -> P(t) -> Q(t),
        Sigma(y: Q(base), (z: Int) -> TurnFixed(z, P, r) -> TurnFixed.{1}(z, Q, y))) {
    turnMaps.{1}(P, r, c, Q, s)
}

theorem noLift(f: (t: Circle) -> Circle -> CyclicCover(intTwo, t)) -> Empty {
    let P = fn (t: Circle) => Circle
    let Q = CyclicCover(intTwo)
    let c = productConnected[Circle, Circle](base, base, circleConnected, circleConnected)
    let d = fst(turnMaps(P, base, c, Q, intModSet(intTwo)))(f)
    let p: TurnFixed(intOne, P, base) = path i => transp(refl(Circle), i, base)
    let h = fst(cyclicTurnPeriod(intOne, intTwo, fst(d)))(snd(d)(intOne, p))
    verdictFalse[IntDivides(intTwo, intOne)](decideIntDivides(intTwo, intOne), refl, h)
}
```
