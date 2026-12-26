# Recognizing cyclic covers

Suppose you know how to transport a sheet of a family `P` around the
circle. Can you identify the whole family with a [cyclic cover](cyclic.md)?
Start at a sheet `r` over `base`. The [deck module](../deck.jhp) reduces
the question to two tests on its orbit once you know that the sheets
form a set.

1. Can you reach every sheet by making some signed number of turns?
2. Are the returns to `r` exactly the multiples of your proposed period?

If you have no proposed period, use the [subgroup of all return
times](circlesubgroups.md). It determines any marked connected cover.

## Paths between sheets

A path between `(base, r)` and `(base, s)` in the total space has two
coordinates. Its projection winds around the circle some integer
number of times. Its other coordinate is a path from the transported
point to `s`. [turnPaths](../topology/turnpaths.jhp) computes the winding
of the projection. The inverse projects to the given signed walk.
This equivalence works for higher fibers too.

```jihoop check
import "@libmath/deck.jhp" *

theorem paths(P: Circle -> Type1, r: P(base), s: P(base))
    -> Equiv(Path(Sigma(t: Circle, P(t)), (base, r), (base, s)),
        Sigma(z: Int, Path(P(base), turnOrbit.{1}(P, r, z), s))) {
    turnPaths.{1}(P, r, s)
}

theorem connected(P: Circle -> Type, r: P(base))
    -> Equiv(BasedConnected(Sigma(t: Circle, P(t)), (base, r)), Surjective(Int, P(base), turnOrbit(P, r))) {
    turnConnected(P, r)
}
```

Each connected component meets the fiber at `base`. Consequently the
total space is connected precisely when the orbit of `r` is surjective.
Surjectivity gives mere existence of a walk to each sheet. The proof
does not choose a walk for every sheet.

## Recognizing the period

[ExactTurnPeriod](../topology/exactturn.jhp) asks for a return after
`m` turns and a proof that `m` divides every return time. This includes
`m = 0`, when only zero turns return. Either sign of a nonzero
generator works.

If the destinations after `x` and `y` turns agree, [subtract the common
turns](../topology/turndifference.jhp). Now `y - x` is a return, so
`x` and `y` represent the same residue. The orbit is
[periodic](quotients.md#periodic-functions) and onto, so
[periodicEquiv](../algebra/periodic.jhp) identifies `IntMod(m)` with
the fiber. The [resulting model](../topology/cyclicmodel.jhp)
computes by transport on each representative.

```jihoop check
import "@libmath/deck.jhp" *

theorem orbit(m: Int, P: Circle -> Type, r: P(base), d: IsCyclicAt(m, P, r), z: Int)
    -> Path(P(base), fst(cyclicModel(m, P, r, d, base))(intMod(m, z)), transport(path i => P(turns(z, i)), r)) { refl }

theorem classify(m: Int, P: Circle -> Type)
    -> Equiv(Path(Circle -> Type, CyclicCover(m), P), Sigma(r: P(base), IsCyclicAt(m, P, r))) {
    cyclicModelPaths(m, P)
}
```

Here `IsCyclicAt(m, P, r)` packages the set condition at `base`,
connectedness of the total space and the exact period at `r`. The
[classification](../topology/cyclicrecognition.jhp) recovers all three
from any path of families. Its first coordinate is the image of sheet
zero under transport along that path.

## What marking a sheet changes

[Pointed family univalence](../foundations/pointfamily.jhp) turns a
path of families with a chosen sheet into equivalences in the fibers
and a path witnessing preservation of the sheet.

```jihoop check
import "@libmath/deck.jhp" *

theorem marked(X: Type1, a: X, F: X -> Type, r: F(a), G: X -> Type, s: G(a))
    -> Equiv(Path(Sigma(P: X -> Type, P(a)), (F, r), (G, s)),
        Sigma(e: (x: X) -> Equiv(F(x), G(x)), Path(G(a), fst(e(a))(r), s))) {
    pointedFamilyUnivalence.{1, 0}[X](a, F, r, G, s)
}
```

For a connected source and a set of target sheets,
[agreement at the chosen sheet](../topology/pointedfamilies.jhp)
determines the entire map. In particular `markedCyclicPaths` says
that the path preserving the marking is unique when it exists.

Without a marking every sheet can be the image of zero.
[cyclicPathsOfPeriod](../topology/cyclicperiods.jhp) identifies the
paths from `CyclicCover(n)` to a model of period `m` with a sheet and
a proof that `|n| = |m|`.

## Regular covers

For any connected total space with a set of sheets, a deck
transformation is determined by its value at one sheet `r`.
[Regularity](../topology/regularcover.jhp) means that for every pair
of sheets over the same point, a unique transformation takes the
first to the second. To check this, extend each loop at the base
point to a family of equivalences whose value at `r` agrees with
transport around the loop.

```jihoop check
import "@libmath/deck.jhp" *

theorem criterion(X: Type, a: X, P: X -> Type, r: P(a), c: BasedConnected(Sigma(t: X, P(t)), (a, r)), s: IsSet(P(a)))
    -> Equiv(RegularCover(P), (p: Path(X, a, a)) -> Sigma(e: (t: X) -> Equiv(P(t), P(t)),
        Path(P(a), fst(e(a))(r), transport(path i => P(p(i)), r)))) {
    regularCoverCriterion[X](a, P, r, c, s)
}
```

Every connected circle cover passes this test. Rotate the entire
circle along a loop and pull back the family along that rotation.
This [loop of families](../topology/circleregular.jhp) acts on the
reference fiber by transport. The construction preserves loop
composition even for higher fibers. For the deck action of a
connected cover, we never need to choose a period.

```jihoop check
import "@libmath/deck.jhp" *
import "@libmath/topology/sheets.jhp" { Color }

theorem motion(P: Circle -> Type1, z: Int, x: P(base))
    -> Path(P(base), deckAt.{0, 1}[Circle](P, circleTransportDeck.{1}(P, turns(z)), base, x), turnOrbit.{1}(P, x, z)) {
    circleTransportAt.{1}(P, turns(z), x)
}

theorem formula(P: Circle -> Type, s: IsSet(P(base)), r: P(base), c: BasedConnected(Sigma(t: Circle, P(t)), (base, r)),
    t: Circle, x: P(t), p: DeckLoops(P))
    -> Path(P(t), fst(connectedCircleOrbit(P, s, r, c, t, x))(p), transport(path i => p(i, t), x)) { refl }

theorem swapAt(t: Circle, x: Color(t), y: Color(t))
    -> IsContr(Sigma(p: DeckLoops(Color), Path(Color(t), deckAt(Color, p, t, x), y))) {
    let c = cyclicModelData(intTwo, Color, false, (cyclicTwo, refl))
    regularDeckMoves(Color, regularCircle(Color, boolSet, false, fst(snd(c))), t, x, y)
}
```

Connectedness of the total space matters. In the
[constant family of pairs of bits](../tests/regularcover.jhp),
swapping the two bits fixes `(false, false)` and moves
`(false, true)`. The identity and this swap agree at one sheet,
so evaluation there is not injective.

## The universal and double covers

The integer cover has exact period zero. The color swap has period
two. Even when the source period is negative two, the choice of a
path to the color cover amounts to a single bit. The last theorem
rules out period zero at the other color by comparing magnitudes.

```jihoop check
import "@libmath/deck.jhp" *
import "@libmath/topology/sheets.jhp" { Color }

theorem universal : IsCyclicAt(intZero, Cover, intZero) {
    cyclicModelData(intZero, Cover, intZero, (cyclicZero, refl))
}

theorem double : IsCyclicAt(intTwo, Color, false) {
    cyclicModelData(intTwo, Color, false, (cyclicTwo, refl))
}

theorem reversedDouble : Equiv(Path(Circle -> Type, CyclicCover(Below(suc(zero))), Color), Bool) {
    let A = Path(Circle -> Type, CyclicCover(Below(suc(zero))), Color)
    let H = Path(Nat, absInt(Below(suc(zero))), absInt(intTwo))
    composeEquiv[A, Prod(Bool, H), Bool](cyclicPathsOfPeriod(intTwo, Color, false, double, Below(suc(zero))),
        prodContrRight(Bool, H, (refl, natSet(absInt(intTwo), absInt(intTwo), refl))))
}

theorem doubleNotUniversal(k: IsCyclicAt(intZero, Color, true)) -> Empty {
    let h = fst(cyclicModelPeriod(intTwo, Color, false, double, intZero, true))(k)
    intOneNotZero(path i => Above(predNat(h(~i))))
}
```

## Finding the period of a finite orbit

Suppose the sheets inject into `Slot(n)`. Following the orbit for
`0, 1, …, n` turns visits `n + 1` positions. Two must agree.
The magnitude of their difference is a positive return time at most
`n`. [firstBefore](../data/natsearch.jhp) searches indices from zero
through `n - 1`, testing index `k` for a return after `k + 1` turns.

The [first positive return](../topology/turnsearch.jhp) divides every
signed return time. Divide by it and follow only the remainder.
This still gives a return. A positive remainder would contradict
minimality. The argument works separately in each orbit, even for a
disconnected cover.

When the total space is connected and there are exactly `n` sheets,
the orbit quotient has size `n`. Thus the [exact period](../topology/finitecircle.jhp)
is `n`. It suffices to know that some numbering exists. An empty
fiber is impossible because every component meets the reference
fiber.

```jihoop check
import "@libmath/deck.jhp" *

theorem bound(P: Circle -> Type, r: P(base), n: Nat, e: Injection(P(base), Slot(n)))
    -> Sigma(k: Nat, Prod(NatBefore(k, n), ExactTurnPeriod(Above(suc(k)), P, r))) {
    boundedTurnPeriod(P, r, n, e)
}

theorem recognize(n: Nat, P: Circle -> Type, h: Trunc(Equiv(Slot(n), P(base))), r: P(base))
    -> Equiv(MarkedCyclicModel(Above(n), P, r), BasedConnected(Sigma(t: Circle, P(t)), (base, r))) {
    finiteCircleCriterion(n, P, h, r)
}

theorem unmarked(n: Nat, P: Circle -> Type, h: Trunc(Equiv(Slot(n), P(base))),
    c: IsContr(SetTrunc(Sigma(t: Circle, P(t)))), m: Int)
    -> Equiv(Path(Circle -> Type, CyclicCover(m), P), Prod(P(base), Path(Nat, absInt(m), n))) {
    finiteCirclePaths(n, P, h, c, m)
}
```

For the two colors we can start with a single observation. Starting
at `true`, zero turns reach `true` and one reaches `false`.
Connectedness and the exact period follow.

```jihoop check
import "@libmath/deck.jhp" *
import "@libmath/data/slotsequiv.jhp" { twoSlots }
import "@libmath/topology/sheets.jhp" { Color, colorSwap }

theorem twoTurns : Surjective(Int, Bool, turnOrbit(Color, true)) {
    let f = turnOrbit(Color, true)
    let z: Path(Bool, f(intZero), true) = path i => transp(refl(Bool), i, true)
    let u = concat3(sym(turnOrbitStep(Color, true, intZero)), transport(path i => Color(loop(i)), true),
        path i => transport(path j => Color(loop(j)), z(i)), false, coverBeta(colorSwap, true))
    fn b => if b { inc(FiberOf(Int, Bool, f, true), (intZero, z)) }
        else { inc(FiberOf(Int, Bool, f, false), (intOne, u)) }
}

theorem doubleOrbit : ExactTurnPeriod(intTwo, Color, true) {
    let n = suc(suc(zero))
    let c = fst(snd(snd(turnConnected(Color, true))))(twoTurns)
    let h = inc(Equiv(Slot(n), Bool), twoSlots)
    snd(snd(finiteCircleModel(n, Color, h, true, c)))
}
```

## The space of finite covers

`FiniteCircleCovers(n)` records a family, a mere numbering of its
reference fiber and connectedness of the total space.
[Choosing one sheet](../topology/finitefamilies.jhp) gives a
contractible space for each positive `n`. There are no marked covers
at `n = 0`. By the [path family criterion](deck.md#families-represented-by-paths),
paths from the standard cover to any cover of the same size
correspond to its sheets.

```jihoop check
import "@libmath/deck.jhp" *

theorem existence(n: Nat) -> Equiv(MarkedFiniteCircleCovers(n), Path(Nat, n, zero) -> Empty) {
    markedFiniteCovers(n)
}

theorem read(n: Nat, h: Path(Nat, n, zero) -> Empty, C: FiniteCircleCovers(n),
    p: Path(FiniteCircleCovers(n), standardCircleCover(n, h), C))
    -> Path(fst(C)(base), fst(finiteCoverPaths(n, h, C))(p),
        transport(path i => fst(p(i))(base), intMod(Above(n), intZero))) { refl }

theorem loops(n: Nat, h: Path(Nat, n, zero) -> Empty)
    -> GroupIso(FiniteCoverLoops(n, h), IntMod(Above(n)), finiteCoverLoopGroup(n, h), intModGroup(Above(n))) {
    finiteCoverLoopIso(n, h)
}
```

[Loops of unmarked covers](../topology/finitecoverloops.jhp) form the
additive group of residues modulo `n` at the standard cover. In
particular the [two-sheeted case](../tests/finitefamilies.jhp) cannot
contract. Its two loops are distinguished by the image of sheet zero.
For positive `n` the [whole space of connected covers](circlemoduli.md#count-sheets)
with `n` sheets is equivalent to K(ℤ/nℤ, 1).
