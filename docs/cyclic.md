# Cyclic covers of the circle

The [circle covers module](../circlecovers.jhp) computes fibers, deck
transformations and lifts using integer degrees. The key operation is
translation by one residue. Following a loop repeats that translation
according to its winding number.
To [recognize a cyclic cover](circleclassification.md) from an
arbitrary family, follow the orbit of one sheet.

## When a circle map is a covering

For a map `f : X → Y`, a point in the fiber at `y` is a pair `(x,p)`
with `p : f(x) = y`. A [path in the fiber](../foundations/fiberpaths.jhp)
from `(x,p)` to `(z,q)` amounts to a path `r : x = z` together with
the triangle equation `cong(f,x,z,r) · q = p`. The forward map `fiberPaths`
keeps the projection to `X` by computation.

Suppose `X` is connected from `a` and the loops at `f(a)` form a set.
The [fiber criterion](../topology/fiberloops.jhp) says that the fiber at
`f(a)` is a set precisely when the map on loops is injective. Connectedness
lets us check the triangle equation on loops alone.

For a [circle map](../topology/circlecriterion.jhp) of degree `d`, a
closed lift of a loop with winding number `m` is a solution of
`d · n = m`. The target winding is taken at `f(base)`, so the map may
move the basepoint. [Integer cancellation](algebra.md#integer-powers-and-the-initial-ring)
shows that any one fiber is a set exactly when `d ≠ 0`. The same test
works for the space of self-equivalences over the circle by
`circleDeckCriterion`. In degree zero that space still contains
[a circle of positions](universe.md#equivalences-over-the-circle).

```jihoop check
import "@libmath/circlecovers.jhp" *

theorem lift(f: Circle -> Circle, q: Path(Circle, f(base), f(base)))
    -> Equiv(FiberOf(Loops, Path(Circle, f(base), f(base)), mapLoop(f, base), q),
        Sigma(n: Int, Path(Int, mulInt(circleMapDegree(f), n), fst(windingAt(f(base)))(q)))) {
    circleLoopLifts(f, q)
}

theorem detect(f: Circle -> Circle, t: Circle)
    -> Equiv(Path(Int, circleMapDegree(f), intZero) -> Empty, IsSet(FiberOf(Circle, Circle, f, t))) {
    circleFiberCriterion(f, t)
}

def covers(n: Int, t: Circle) -> Bool {
    verdict(decideCircleFiberAtDegree(circleDegreeMap(n), t, n, circleDegreeMapBeta(n)))
}

theorem minusThree(t: Circle) -> Path(Bool, covers(Below(suc(suc(zero))), t), true) { refl }
theorem zeroDegree(t: Circle) -> Path(Bool, covers(intZero, t), false) { refl }
```

## Winding cosets

Let `f : X → Circle` start from a connected space with a chosen point
`a`. The fiber at `f(a)` contains one entry `(a, turnsAt(f(a), m))`
for each integer `m`. Every component contains such an entry.
A [path between entries](../topology/fibercosets.jhp) numbered `m` and
`n` corresponds to a loop at `a` whose image winds `n − m` times.
The loop comes from reversing the given path and projecting to `X`.
Thus `fiberCosets` identifies the components with cosets of the image
of the winding map on loops of `X`.

For a circle self-map of degree `d`, [the components](../topology/circleclasses.jhp)
are [integer residues modulo d](quotients.md#signed-integer-residues).
At `d = 0` there is one circle for each integer. For
`d ≠ 0` the residues classify the points themselves. The same residues
index the space of deck transformations via `circleDeckMod`.

```jihoop check
import "@libmath/circlecovers.jhp" *

theorem components(f: Circle -> Circle)
    -> Equiv(IntMod(circleMapDegree(f)), SetTrunc(FiberOf(Circle, Circle, f, f(base)))) {
    circleFiberClasses(f)
}

theorem sheets(d: Int, h: Path(Int, d, intZero) -> Empty)
    -> Equiv(IntMod(d), FiberOf(Circle, Circle, circleDegreeMap(d), base)) {
    circleFiberAtDegree(circleDegreeMap(d), d, circleDegreeMapBeta(d), h)
}

theorem label(f: Circle -> Circle, h: Path(Int, circleMapDegree(f), intZero) -> Empty, m: Int)
    -> Path(FiberOf(Circle, Circle, f, f(base)), fst(circleFiberMod(f, h))(intMod(circleMapDegree(f), m)),
        (base, turnsAt(f(base), m))) {
    refl
}
```

## Cyclic covers

The [monodromy](../topology/circlemonodromy.jhp) of any circle self-map
adds the winding of the loop to the label of a fiber component.
For nonzero degree, `circleMonodromy` proves this formula for the points
of the fiber. The sign is fixed by transport, which appends the loop to
the path stored in a fiber point.

[CyclicCover](../topology/cycliccover.jhp) starts with the set of
residues modulo `d` and glues it to itself by adding one. The map
`cyclicReduce` reduces every fiber of the integer cover modulo `d`.
It commutes with transport, so a loop of winding `−3` subtracts three
from every label. For each signed `d ≠ 0`, `cyclicFibers` identifies
this family with the fibers of `circleDegreeMap(d)` at every point.
Its total space is a circle and the projection computes to that same
degree map.

The [first three moduli](../topology/cycliccases.jhp) give concrete
checks. Modulo zero we recover the [universal cover](../topology/universal.jhp)
with contractible total space. Modulo one each fiber contracts. Modulo
two the label is parity, and `cyclicSheets` identifies the family with
the two sheets generated by `red`, `blue`, `rise` and `fall`.

```jihoop check
import "@libmath/circlecovers.jhp" *

theorem followLoop(d: Int, p: Loops, m: Int)
    -> Path(IntMod(d), transport(path i => CyclicCover(d, p(i)), intMod(d, m)), intMod(d, addInt(m, winding(p)))) {
    cyclicFollow(d, p, m)
}

theorem total(d: Int, h: Path(Int, d, intZero) -> Empty, x: Circle)
    -> Path(Circle, fst(fst(cyclicTotal(d, h))(x)), circleDegreeMap(d, x)) {
    refl
}

theorem universal : IsContr(Sigma(t: Circle, CyclicCover(intZero, t))) { cyclicZeroTotal }
theorem parity(m: Int) -> Path(Bool, fst(cyclicTwo(base))(intMod(intTwo, m)), oddInt(m)) { refl }
```

## Deck transformations of a circle map

A deck transformation consists of an equivalence `u` and a homotopy
`p(x) : f(x) = f(u(x))`. On a point `(x, q)` of a fiber it acts by
`(u(x), sym(p(x)) · q)`. [Composition](../topology/overgroup.jhp)
follows traversal order. Multiplying `u` by `v` sends `x` to `v(u(x))`.
The triangle for the product also computes, so evaluating the product
at a chosen point amounts to acting by `v` on the evaluation of `u`.

In degree `d ≠ 0`, the symmetry with label `r` sends sheet `m` to
`m + r`. This [translation law](../topology/circledeck.jhp) upgrades
`circleDeckMod` to a group isomorphism. On every fiber there is
[exactly one](../topology/deckorbit.jhp) transformation taking a
given point to another. `circleDeckTorsor` records that action as a
torsor for the additive group of residues. Its underlying set computes
to the fiber, so no choice of origin is needed.

```jihoop check
import "@libmath/circlecovers.jhp" *

theorem deckLaw(f: Circle -> Circle, h: Path(Int, circleMapDegree(f), intZero) -> Empty)
    -> GroupIso(IntMod(circleMapDegree(f)), CircleDeck(f), intModGroup(circleMapDegree(f)), circleDeckGroup(f, h)) {
    circleDeckIso(f, h)
}

theorem move(f: Circle -> Circle, h: Path(Int, circleMapDegree(f), intZero) -> Empty, t: Circle,
    x: FiberOf(Circle, Circle, f, t), y: FiberOf(Circle, Circle, f, t))
    -> IsContr(Sigma(d: CircleDeck(f), Path(FiberOf(Circle, Circle, f, t), fst(circleDeckAction(f, d, t))(x), y))) {
    circleDeckMoves(f, h, t, x, y)
}

theorem sheets(f: Circle -> Circle, h: Path(Int, circleMapDegree(f), intZero) -> Empty, t: Circle)
    -> Path(Type, torsorSet(intModGroup(circleMapDegree(f)), circleDeckTorsor(f, h, t)), FiberOf(Circle, Circle, f, t)) {
    refl
}
```

## Lifting one circle map through another

A [map over a base](../topology/overmaps.jhp) from `f` to `g` is a
map `k` with a chosen homotopy from `f` to `g ∘ k`. The equivalence
`fiberMaps` turns these data into a map on each fiber. It recovers
`k(x)` by evaluating the family at `(x, refl)`.

For circle maps of degrees `m` and `n`, [circleLifts](../topology/circlelift.jhp)
splits the space of lifts into two independent choices.

- A point of the fiber of `g` over `f(base)` records where `base` goes
  and how its image is identified with `f(base)`.
- A term of `LiftDegree(m, n)` gives an integer `j` and a proof of
  `n · j = m`. The integer is exactly the degree of `k`.

A lift exists precisely when `n` divides `m`. If `n ≠ 0`, fixing the
first choice then determines the lift uniquely. [Postcomposition](../topology/liftdeck.jhp)
by a unique deck transformation takes any lift to any other. If also
`|m| = |n|`, every lift is an equivalence. When both degrees vanish,
the second choice ranges over all integers.

For the [standard degree maps](../topology/powerlift.jhp), the lift of
degree `−6` through doubling that preserves the marked point computes
to the map of degree `−3`. Forget the marking and both residues modulo
two occur. The theorem `basedFactorCompose` identifies composition of
marked lifts with multiplication of their signed factors.

```jihoop check
import "@libmath/circlecovers.jhp" *

def minusThree : Int { Below(suc(suc(zero))) }
def minusSix : Int { Below(suc(suc(suc(suc(suc(zero)))))) }
def signed : LiftDegree(minusSix, intTwo) { (minusThree, refl) }

theorem factor(x: Circle)
    -> Path(Circle, fst(fst(fst(basedPowerLifts(minusSix, intTwo))(signed)))(x), circleDegreeMap(minusThree, x)) {
    refl
}

theorem choices : Equiv(IntMod(intTwo), PowerLift(minusSix, intTwo)) {
    powerLifts(minusSix, intTwo, nonzeroInt(intTwo, refl), signed)
}

theorem zeroDegrees : Equiv(Int, BasedPowerLift(intZero, intZero)) {
    composeEquiv[Int, LiftDegree(intZero, intZero), BasedPowerLift(intZero, intZero)](
        reverseEquiv(zeroLiftDegree), basedPowerLifts(intZero, intZero))
}
```

## Fixed points of several turns

Let `P` be a family over the circle whose fiber at `base` is a set.
A map from `CyclicCover(m)` to `P` is determined by the image `r` of
sheet zero. Following `m` turns returns to the same source sheet, so
transport must take `r` back to itself.

Conversely, given this fixed point, follow `z` turns from `r`. This
defines a [periodic function](quotients.md#periodic-functions) of
`z`, so it descends to a function on residues. One more turn commutes
with the resulting function. This supplies the square needed for
circle induction. The [inverse of the classification](../topology/cyclicfixed.jhp)
therefore computes by transport on every positive, zero or negative
representative.

```jihoop check
import "@libmath/deck.jhp" *

theorem classify(m: Int, P: Circle -> Type1, s: IsSet(P(base)))
    -> Equiv((t: Circle) -> CyclicCover(m, t) -> P(t),
        Sigma(r: P(base), Path(P(base), transport(path i => P(turns(m, i)), r), r))) {
    cyclicMapsTo.{1}(m, P, s)
}

theorem extend(m: Int, P: Circle -> Type1, s: IsSet(P(base)), r: P(base), h: TurnFixed.{1}(m, P, r), x: Int)
    -> Path(P(base), cyclicExtend.{1}(m, P, s, r, h, base, intMod(m, x)), transport(path i => P(turns(x, i)), r)) {
    refl
}
```

For a cyclic target of period `n`, the fixed point condition means
`n` divides `m`. The [comparison](../topology/cycliccomparison.jhp)
recovers both coordinates of `cyclicMaps` by computation. It also
identifies the two equivalences by a path. In particular the general
inverse using transport agrees with the direct reduction formula
below.

```jihoop check
import "@libmath/deck.jhp" *

theorem sameData(m: Int, n: Int, f: CyclicMap(m, n))
    -> Path(Prod(IntMod(n), IntDivides(n, m)), fst(cyclicMapsByTurns(m, n))(f), fst(cyclicMaps(m, n))(f)) { refl }

theorem sameMaps(m: Int, n: Int, h: IntDivides(n, m), r: IntMod(n))
    -> Path(CyclicMap(m, n), fst(snd(snd(cyclicMapsByTurns(m, n))))((r, h)), cyclicMap(m, n, h, r)) {
    path i => fst(snd(snd(cyclicMapsComparison(m, n, i))))((r, h))
}
```

## Higher fibers

If `m` is nonzero, the same fixed point description works for **any**
family `P`, including one whose fibers have nontrivial loops.
The degree `m` map has fibers equivalent to `CyclicCover(m)`. A
[map from those fibers](deck.md#maps-from-the-fibers-of-a-function)
is a section of `P` pulled back along that map. Circle induction gives
a point and a path witnessing its return after `m` turns. The path is
part of the answer.

At period zero the cyclic cover is universal. Its total space
contracts, so evaluating at its origin gives just a point of
`P(base)`. Both [equivalences](../topology/cyclichigher.jhp) agree
with the earlier calculation for sets, after forgetting the path at
zero.

```jihoop check
import "@libmath/deck.jhp" *

theorem arbitrary(m: Int, h: Path(Int, m, intZero) -> Empty, P: Circle -> Type1)
    -> Equiv(CyclicMapTo.{1}(m, P), TurnFixedPoints.{1}(m, P)) {
    cyclicMapsHigher.{1}(m, h, P)
}

theorem universal(P: Circle -> Type1) -> Equiv(CyclicMapTo.{1}(intZero, P), P(base)) {
    cyclicMapsZero.{1}(P)
}
```

The fiber of the [forgetful map](../topology/zerofixed.jhp) at `r`
is the loop space of `P(base)` at `r`. Thus forgetting the path at
zero is an equivalence exactly when `P(base)` is a set.

Take the [constant circle](../topology/cyclicconstants.jhp) as target.
For nonzero `m`, `cyclicCircleClasses` classifies the components of
the mapping space by integers. At zero there is a single component.
The [fixed point space](../topology/fixedcircle.jhp) still has one
component for each integer, so no equivalence can identify the two
spaces.

```jihoop check
import "@libmath/deck.jhp" *

theorem oneComponent : IsContr(SetTrunc(CyclicMapTo(intZero, fn t => Circle))) { cyclicZeroClasses }

theorem manyComponents : Equiv(SetTrunc(TurnFixedPoints(intZero, fn t => Circle)), Int) {
    fixedCircleClasses(intZero)
}

theorem impossible : Equiv(CyclicMapTo(intZero, fn t => Circle), TurnFixedPoints(intZero, fn t => Circle))
    -> Empty { noZeroFixedClassification }
```

## Maps between cyclic covers

A [map of cyclic covers](../topology/cyclicmaps.jhp) from modulus
`m` to modulus `n` exists exactly when `n` divides `m`. Following
`m` turns returns to the same source sheet, so it must also fix the
target sheet. Conversely, [reduction modulo n](quotients.md#signed-integer-residues)
gives a map whenever this condition holds.

Every map is onto in every fiber. Its value `r` on the zero sheet
determines the other values by `[z] ↦ r + [z]`. To compose maps with
offsets `r` and `s`, reduce `r` to the final modulus and add `s`.
This includes maps out of the universal cover at `m = 0`.
The [stabilizer criterion](covermaps.md#compare-cyclic-maps)
gives the same equivalence and recovers the same inverse map.

For nonzero degrees [powerLiftMaps](../topology/cycliclift.jhp) turns
the lifts above into these cyclic maps and preserves composition. In
the [degree −6 example](../tests/cycliclift.jhp) the map of degree −3
between the two total spaces sends each source sheet to its parity.

```jihoop check
import "@libmath/circlecovers.jhp" *

theorem periods(n: Int, p: Loops, r: IntMod(n))
    -> Equiv(Path(IntMod(n), transport(path i => CyclicCover(n, p(i)), r), r), IntDivides(n, winding(p))) {
    cyclicPeriod(n, p, r)
}

theorem classify(m: Int, n: Int)
    -> Equiv(CyclicMap(m, n), Prod(IntMod(n), IntDivides(n, m))) {
    cyclicMaps(m, n)
}

theorem reduce(m: Int, n: Int, h: IntDivides(n, m), z: Int)
    -> Path(IntMod(n), cyclicProjectionMap(m, n, h, base, intMod(m, z)), intMod(n, z)) {
    refl
}
```

## Counting sheets and finding lifts

A degree −3 map has three sheets. In general, for `d ≠ 0` the
[division algorithm](quotients.md#signed-integer-division) numbers the
residues by `Slot(absInt(d))`. [circleFiberSlots](../topology/cyclicfinite.jhp)
uses these numbers in the fiber over `f(base)`. Index k goes to
`(base, turnsAt(f(base), Above(k)))`. The same slots enumerate the
deck transformations by `circleDeckSlots`. At an arbitrary point,
`circleFiberSize` proves the mere existence of a numbering. Moving the
labels around a loop can permute them.

For the canonical power maps, `decidePowerLift(m, n)` solves `n · k = m`
and constructs the lift of degree k. For 6 and −3 it chooses the degree
−2 map. All three lifts have this degree and differ at the basepoint.
`powerLiftSlots` enumerates them. For arbitrary maps `f` and `g`,
`decideCircleLiftAtDegree` accepts proofs of their degrees and decides
mere existence. If the target degree is nonzero and divides the source
degree, `circleLiftSize` gives the number of choices.

```jihoop check
import "@libmath/circlecovers.jhp" *

def minusThree : Int { Below(suc(suc(zero))) }
def six : Int { Above(suc(suc(suc(suc(suc(suc(zero))))))) }

theorem threeLifts : Equiv(Slot(suc(suc(suc(zero)))), PowerLift(six, minusThree)) {
    powerLiftSlots(six, minusThree, nonzeroInt(minusThree, refl),
        verdictTrue(decideIntDivides(minusThree, six), refl))
}

theorem factor(x: Circle) -> Path(Circle,
    fst(verdictTrue(decidePowerLift(six, minusThree), refl))(x),
    circleDegreeMap(Below(suc(zero)), x)) { refl }

theorem intoUniversal : Path(Bool, verdict(decideCyclicMap(intTwo, intZero)), false) { refl }
theorem ontoDoubling : Path(Bool, verdict(decideCyclicMap(intZero, intTwo)), true) { refl }
```

For cyclic covers, `decideCyclicMap` returns reduction of residues and
`decideCyclicMapEq` compares offsets. If `n ≠ 0` divides `m`,
`cyclicMapSlots` counts exactly |n| maps. At `n = 0` only `m = 0` works.
The universal cover has countably many sheets by `cyclicZeroSize` and
its self-maps are the integer translations by `cyclicZeroMaps`.
For the two degree-zero power maps, `decidePowerLift` chooses degree
zero among all the possible integer degrees.

## Isomorphisms of cyclic covers

A map in each direction gives both divisibilities `m | n` and `n | m`.
This is [equivalent to equality of absolute values](../algebra/intperiod.jhp),
including at zero. When the periods agree in magnitude, reducing the
same integer in either quotient gives mutually inverse functions.
These functions commute with a turn around the circle.

[cyclicIsomorphisms](../topology/cycliciso.jhp) classifies fiberwise
equivalences by this equality and the image of the zero sheet. Every
map between covers of equal absolute period is invertible. For example,
the covers of periods −2 and 2 admit two isomorphisms. The one chosen
by `decideCyclicIso` preserves integer labels. From period 4 to period 2
there is a map, but it sends both 0 and 2 to the same sheet.

```jihoop check
import "@libmath/circlecovers.jhp" *

theorem classify(m: Int, n: Int)
    -> Equiv(CyclicIso(m, n), Prod(IntMod(n), Path(Nat, absInt(m), absInt(n)))) {
    cyclicIsomorphisms(m, n)
}

def minusTwo : Int { Below(suc(zero)) }

theorem changePeriodSign(z: Int) -> Path(IntMod(intTwo),
    fst(verdictTrue(decideCyclicIso(minusTwo, intTwo), refl, base))(intMod(minusTwo, z)),
    intMod(intTwo, z)) { refl }

theorem everyMap(u: CyclicMap(minusTwo, intTwo))
    -> Path(Bool, verdict(decideCyclicInvertible(minusTwo, intTwo, u)), true) { refl }
```

## Paths of cyclic covers

A path between two families acts on each fiber by transport.
[cyclicPaths](../topology/cyclicpaths.jhp) combines univalence with the
isomorphism calculation. It reads the path from period `m` to period
`n` as the final position of sheet zero and a proof that the absolute
periods agree.

For a loop the proof of equal periods is unique. The position alone
determines the loop, and every other sheet moves by the same amount.
Concatenating loops adds their offsets. This gives the group
isomorphism `cyclicLoopIso` for every period, with all of ℤ acting at
period zero.

[cyclicWalk](../topology/cyclicorbit.jhp) reaches the residue of `z`
from sheet zero by following `z` turns. These paths prove that the
total space is connected. It follows that evaluation at *any* sheet
is an equivalence. Given two sheets over the same point,
`cyclicDeckMoves` gives both a loop taking one to the other and a
proof of uniqueness.

```jihoop check
import "@libmath/deck.jhp" *

theorem read(m: Int, n: Int, p: Path(Circle -> Type, CyclicCover(m), CyclicCover(n)))
    -> Path(IntMod(n), fst(fst(cyclicPaths(m, n))(p)), transport(path i => p(i, base), intMod(m, intZero))) { refl }

theorem walk(n: Int, z: Int) -> Path(Loops, path i => fst(cyclicWalk(n, z, i)), turns(z)) { refl }

theorem move(n: Int, t: Circle, x: CyclicCover(n, t), y: CyclicCover(n, t))
    -> IsContr(Sigma(p: CyclicLoops(n), Path(CyclicCover(n, t), transport(path i => p(i, t), x), y))) {
    cyclicDeckMoves(n, t, x, y)
}
```

For an offset `r`, [cyclicTranslationIso](../topology/cycliciso.jhp)
adds `r` and its two inverse functions add `−r`. The functions compute
directly on the reference fiber, including when the period is zero.
[cyclicTranslationLoop](../topology/residueloops.jhp) turns this
equivalence into a loop by univalence. Transport along the loop acts
by translation on every fiber. Traversing it backwards subtracts the
offset. The first example below moves zero back one step.

`cyclicLoops` uses the orbit of sheet zero. Its forward map still
computes by transport. Its inverse witnesses now come from regularity.
`cyclicLoopsAgree` identifies the entire equivalence with the earlier
one built from `cyclicIsosWhen`. For an inverse that computes to the
explicit loop, use `cyclicLoopsByTranslation`. The path
`cyclicTranslationOrbit` compares it with `cyclicLoops`.

```jihoop check
import "@libmath/deck.jhp" *

theorem moveBack(n: Int)
    -> Path(IntMod(n), transport(path i => cyclicTranslationLoop(n, intMod(n, intOne), ~i, base), intMod(n, intZero)),
        intMod(n, Below(zero))) {
    cyclicTranslationBack(n, intMod(n, intOne), base, intMod(n, intZero))
}

theorem combine(n: Int, r: IntMod(n), s: IntMod(n))
    -> Path(CyclicLoops(n), concat(cyclicTranslationLoop(n, r), CyclicCover(n), cyclicTranslationLoop(n, s)),
        cyclicTranslationLoop(n, mul(intModGroup(n), r, s))) {
    cyclicTranslationSum(n, r, s)
}
```
