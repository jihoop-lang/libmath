# Loops in the universe

A loop `p : Path(Type, Bool, Bool)` transports each Boolean to a Boolean.
Try transporting `false`. Its image tells us whether the loop preserves
both elements or exchanges them. The [public module](../universe.jhp)
proves that this one observation determines the entire loop.

```jihoop check
import "@libmath/universe.jhp" *

theorem classify : Equiv(Path(Type, Bool, Bool), Bool) { boolUniverseLoops }

theorem swap : Path(Bool, boolLoopCode(ua(colorSwap)), true) { refl }

theorem twice : Path(Path(Type, Bool, Bool), concat(ua(colorSwap), Bool, ua(colorSwap)), refl(Bool)) {
    boolSwapTwice
}

theorem distinct(p: Path(Path(Type, Bool, Bool), ua(colorSwap), refl(Bool))) -> Empty {
    boolApart(true, path i => boolLoopCode(p(i)))
}
```

[Univalence](univalence.md) identifies these loops with permutations.
Injectivity forces the image of `true` to be the other element.
[`boolLoopNormalize`](../topology/boolaut.jhp) recovers each loop from
the bit, and `boolLoopConcat` computes concatenation by exclusive OR.

## Permutations of a set

[The group comparison](../topology/setuniverse.jhp) works at any universe
level. The product applies the first permutation first. Since X is a set,
its self-equivalences form a set, and every iterated loop space of
the universe at X from dimension two onward contracts.

```jihoop check
import "@libmath/universe.jhp" *

theorem permutations(X: Type1, s: IsSet(X))
    -> GroupIso(Path(Type1, X, X), Equiv(X, X), universeLoopGroup(X, s), permutationGroup(X, s)) {
    universeLoopIso(X, s)
}

theorem higher(X: Type, s: IsSet(X), n: Nat)
    -> IsContr(fst(iteratedLoops.{1}(Type, X, suc(suc(n))))) {
    setUniverseHigher(X, s, n)
}
```

For any small X, [`UniversePi1(X)`](../topology/universegroup.jhp) takes
the components of its self-equivalences. `setUniverseIso` recovers
permutations when X is a set. At the [2-sphere](delooping.md#loops-in-the-universe)
the components give the two orientations.

## Position and degree on the circle

A map S¹ → S¹ takes the basepoint to some x and the generating loop to
a loop at x. [Rotating the circle](../topology/circlemaps.jhp) identifies
loops at x with loops at the basepoint. Reading their winding numbers
gives the equivalence (S¹ → S¹) ≃ S¹ × ℤ. Passing to components keeps
only the degree. [Degrees multiply](../topology/circledegree.jhp)
under composition.

```jihoop check
import "@libmath/universe.jhp" *

theorem maps : Equiv(Circle -> Circle, Prod(Circle, Int)) { circleMaps }

theorem composition(f: Circle -> Circle, g: Circle -> Circle)
    -> Path(Int, circleMapDegree(fn x => f(g(x))), mulInt(circleMapDegree(f), circleMapDegree(g))) {
    circleMapDegreeCompose(f, g)
}

theorem invertible(f: Circle -> Circle)
    -> Equiv(BiInv(Circle, Circle, f), Path(Nat, absInt(circleMapDegree(f)), suc(zero))) {
    circleEquivalenceCriterion(f)
}

theorem loops : Equiv(Path(Type, Circle, Circle), Prod(Circle, Bool)) { circleUniverseLoops }

theorem components : GroupIso(UniversePi1(Circle), Bool, universeGroup(Circle), fst(f2Add)) {
    circleAutIso
}
```

The circle and the 2-sphere share [the same degree argument](../topology/degree.jhp).
When an integer invariant classifies self-maps up to mere homotopy and
obeys the identity and composition laws, an invertible degree gives
a component containing an inverse. Mere existence of a representative
suffices because bi-invertibility is a proposition.

Restricting the degree to ±1 gives the [space of self-equivalences](../topology/circleorientation.jhp)
S¹ × Bool. The point coordinate records where transport sends the
basepoint, and `true` means orientation reversal. [`circleLoopExt`](../topology/circleaut.jhp)
recovers an equality of universe loops from paths in both coordinates.
For observations in a set, `circleLoopUniversal` shows that the sign
alone suffices. The [tests](../tests/circleaut.jhp) compare positive,
zero and negative degrees and compose two reflections.

## Double loops and the homotopy center

A square of types with all four edges fixed at X acts on each point
of X. Transport the point along each row. The extent `i | ~i` in
[`squareTransport`](../topology/universecenter.jhp) fixes the two
endpoint rows, so the result is a loop at that point. Varying the point
gives a self-homotopy of the identity, an element of the homotopy center.
By univalence and [the path space of equivalences](../foundations/homotopy.jhp)
this construction is an equivalence at every universe level.

```jihoop check
import "@libmath/universe.jhp" *

theorem center(X: Type1) -> Equiv(DoubleLoop.{2}(Type1, X), (x: X) -> Path(X, x, x)) {
    universeCenter(X)
}

theorem second : GroupIso(UniverseSquares(Circle), Int, circleUniverseGroup, integerGroup) {
    circleUniversePi2Iso
}

theorem generator : Path(UniverseSquares(Circle), path i => path j => Hopf(surface(i, j)), universeRotation) {
    hopfGenerates
}

theorem higher(n: Nat) -> IsContr(fst(iteratedLoops.{1}(Type, Circle, suc(suc(suc(n)))))) {
    universeGroupoidHigher(Circle, circleGroupoid, n)
}
```

For the change of basepoint, [pointedLoopMap](../topology/basechange.jhp)
first applies a function to a loop and then transports the image along
the chosen path to the new basepoint. `pointedLoopMapConcat` proves
that this preserves concatenation for any function. For an equivalence,
`pointedLoopBiInv` proves that the induced loop map is invertible.

```jihoop check
import "@libmath/universe.jhp" *

theorem change(A: Type1, B: Type, f: A -> B, x: A, y: B, p: Path(B, f(x), y), q: Path(A, x, x))
    -> Path(Path(B, y, y), pointedLoopMap(f, x, y, p, q),
        transport(path i => Path(B, p(i), p(i)), path j => f(q(j)))) { refl }
```

When X is a groupoid, the homotopy center forms a group with
[pointwise multiplication](../algebra/family.jhp) by concatenation.
`universeCenterIso` identifies this group with π₂ of the universe at X.
The Eckmann–Hilton argument gives commutativity. Higher groups vanish
from dimension three onward.

For the circle, [evaluation at the basepoint](../topology/circlecenter.jhp)
identifies the center with the circle's loop space. Read the winding
number to get ℤ. Rotating every point once gives the positive generator.
The theorem `hopfGenerates` identifies it with the square of types
defined by the [Hopf family](../topology/hopf.jhp) on the 2-sphere.

## Families on a circle

A marked family on the circle comes with a path identifying its fiber at
`base` with X. The [circle eliminator](../topology/circleuniversal.jhp)
gives an equivalence with self-equivalences of X. For a section, choose
a point of X and a path from its image back to itself. The proof uses
[`pathOverEquiv`](../foundations/pathover.jhp) to rewrite the lift around
the circle as a path in the final fiber.

```jihoop check
import "@libmath/universe.jhp" *

theorem marked(X: Type) -> Equiv(Equiv(X, X), CircleFamily(X)) { circleFamilies(X) }

theorem fixed(X: Type, e: Equiv(X, X))
    -> Equiv((t: Circle) -> circleCover(e, t), Sigma(x: X, Path(X, fst(e)(x), x))) {
    circleFixedPoints(e)
}
```

The [two double covers](../topology/doublecover.jhp) have codes
`false` for the constant family and `true` for the transposition.
The indexed family [`Sheet`](../topology/sheets.jhp) realizes the second
case. A section would choose a fixed point of the transposition.
[Following any loop](../topology/sheetparity.jhp) exchanges the sheets
exactly when its winding number is odd, including negative windings.

```jihoop check
import "@libmath/universe.jhp" *

theorem indexed : Path(Bool, doubleCoverCode((Sheet, sheetPath(base))), true) { sheetFamilyCode }

theorem impossible(s: (x: Circle) -> Sheet(x)) -> Empty { sheetNoSection(s) }

theorem transportSheet(p: Loops, z: Sheet(base))
    -> Path(Bool, dye(transport(path i => Sheet(p(i)), z)), xor2(dye(z), oddInt(winding(p)))) {
    sheetTransport(p, z)
}
```

An [unmarked double cover](../topology/ordinarycover.jhp) records only
that the fiber at `base` is merely equivalent to `Bool`. Existence of
a section distinguishes the two codes independently of the marking.
`sameDoubleCover` identifies equality of codes with mere equality of
covers. Every set-valued invariant factors uniquely through the bit.

```jihoop check
import "@libmath/universe.jhp" *

theorem hasSection(F: DoubleCover)
    -> Equiv(Trunc((t: Circle) -> fst(F)(t)), Path(Bool, coverCode(F), false)) {
    coverSection(F)
}

theorem invariants(B: Type1, h: IsSet(B)) -> Equiv(Bool -> B, DoubleCover -> B) {
    doubleCoverUniversal.{1}[B](h)
}
```

## Two turns around the circle

The [total space of Sheet](../topology/sheetcircle.jhp) is itself a circle.
Start at red, follow `rise` to blue and return along `fall`. These two
tracks together give one circuit. In the reverse direction collapse
`rise` to the basepoint and send `fall` to the generating loop. The proof
fills the square over `fall` with [concatCorner](../foundations/cubical.jhp).

Each track projects to one turn, so the
[projection in circle coordinates](../topology/sheetdegree.jhp) has
degree two. The correction for concatenating paths is `mapConcat`.
It allows different endpoints for the two tracks.

```jihoop check
import "@libmath/universe.jhp" *

theorem circuit : Equiv(Circle, Sigma(t: Circle, Sheet(t))) { sheetCircle }

theorem projectedDegree : Path(Int, circleMapDegree(fn x => fst(fst(sheetCircle)(x))), intTwo) {
    sheetDoubleDegree
}

theorem projection(p: SheetLoops) -> Path(Int, winding(path i => fst(p(i))), doubleInt(sheetWinding(p))) {
    sheetProjection(p)
}
```

The [induced map on fundamental groups](../topology/sheetloops.jhp)
doubles integers. A loop lifts to a loop at red exactly when its winding
number is even. For example, the inverse of `sheetLiftEven` takes two
backward turns to one backward circuit by computation.

```jihoop check
import "@libmath/universe.jhp" *

def backwardTwice : Loops { turns(Below(suc(zero))) }

def lifted : FiberOf(SheetLoops, Loops, projectSheet, backwardTwice) {
    fst(snd(snd(sheetLiftEven(backwardTwice))))(refl)
}

theorem half : Path(SheetLoops, fst(lifted), path i => traverseSheet(turns(Below(zero), i))) { refl }
```

The [fibers of the degree two map](../topology/doublingcover.jhp)
give the same family. Consequently there is no continuous choice of
a half angle, since it would give a section of the connected double cover.

```jihoop check
import "@libmath/universe.jhp" *

theorem fibers(t: Circle) -> Equiv(FiberOf(Circle, Circle, circleDegreeMap(intTwo), t), Sheet(t)) {
    doublingSheet(t)
}

theorem noHalf(g: Circle -> Circle, h: (t: Circle) -> Path(Circle, circleDegreeMap(intTwo, g(t)), t)) -> Empty {
    noCircleHalf(g, h)
}
```

## Fiber families and absolute degree

For maps `f : X → Z` and `g : Y → Z`, an equivalence over `Z` consists
of an equivalence `e : X ≃ Y` and a homotopy from `f` to `g ∘ e`.
The [fiber classification](../foundations/maps.jhp) identifies this
space with the space of families of equivalences between the fibers.
Its proof reconstructs the domain of a map as the total space of its
fibers, using `fiberTotal`, and applies univalence.

For self-maps of the circle or the two-sphere, changing the domain by
an equivalence multiplies the degree by a sign. Conversely, if the
absolute degrees agree, a representative of the required unit degree
gives the domain equivalence. The results
[`sameCircleFibers` and `sameSphereFibers`](../topology/degreefibers.jhp)
truncate the **whole family**. The comparison must respect transport
around every loop. Supplying the two measured degrees to `decideMapFibers`
makes its verdict compute by comparing natural numbers.

```jihoop check
import "@libmath/universe.jhp" *

theorem compare(f: Circle -> Circle, g: Circle -> Circle)
    -> Equiv(Path(Nat, absInt(circleMapDegree(f)), absInt(circleMapDegree(g))),
        Trunc((t: Circle) -> Equiv(FiberOf(Circle, Circle, f, t), FiberOf(Circle, Circle, g, t)))) {
    sameCircleFibers(f, g)
}

def sameSpheres(m: Int, n: Int) -> Bool {
    verdict(decideMapFibers[Sphere](sphereMapClasses, sphereDegreeLaws, sphereDegreeMap(m), sphereDegreeMap(n),
        m, n, sphereDegreeMapBeta(m), sphereDegreeMapBeta(n)))
}

theorem reflected : Path(Bool, sameSpheres(Below(suc(zero)), intTwo), true) { refl }
theorem different : Path(Bool, sameSpheres(intZero, intOne), false) { refl }
```

For a [map from a connected space to the circle](../topology/circlefibers.jhp),
a marking of the fiber over `base` by `Bool` yields an actual equivalence
over the circle with the doubling map. Trivial monodromy would split
the domain into two copies of the circle, contradicting connectedness.
For a circle self-map, having a two-element fiber at any one point is
therefore equivalent to having degree `2` or `−2`. The degree alone
gives an unmarked cover `degreeTwoCover`. Its bit is `true` by
`degreeTwoCode`, and `degreeTwoNoSection` rules out a right inverse.

```jihoop check
import "@libmath/universe.jhp" *

theorem doubling(X: Type, a: X, c: BasedConnected(X, a), f: X -> Circle,
    e: Equiv(FiberOf(X, Circle, f, base), Bool))
    -> EquivOver[X, Circle, Circle](f, circleDegreeMap(intTwo)) {
    connectedDoubling(a, c, f, e)
}

theorem twoPoints(f: Circle -> Circle, t: Circle)
    -> Equiv(Path(Nat, absInt(circleMapDegree(f)), suc(suc(zero))),
        Trunc(Equiv(FiberOf(Circle, Circle, f, t), Bool))) {
    degreeTwoCriterion(f, t)
}
```

## Equivalences over the circle

For circle maps `f` and `g`, [`circleMapsOver`](../topology/circleover.jhp)
keeps each equivalence `e` and its homotopy `p : f ~ g ∘ e`.
The classification has two coordinates.

- A point of the fiber of `g` over `f(base)` records `e(base)` and
  the reverse of `p(base)`.
- A sign takes the degree of `g` to that of `f`. It records whether
  `e` reverses orientation.

Both projections compute directly. The same description of the space
of fiberwise equivalences is `circleFiberEquivalences`. With equal
absolute degrees, `alignCircleMaps` constructs an equivalence from a
chosen point of the fiber. For the winding representatives,
`alignTurns` can always choose `base`.

In nonzero degree the sign is forced, so `nonzeroCircleDeck` identifies
the space of self-equivalences over the circle with one fiber.
In degree zero the two signs survive. A map of degree zero admits an
explicit homotopy to the constant at `f(base)`, and
`zeroCircleSymmetries` gives the full space `(Circle × Int) × Bool`.
The integer records the winding of the path in the fiber.

```jihoop check
import "@libmath/universe.jhp" *

theorem compare(f: Circle -> Circle, g: Circle -> Circle)
    -> Equiv(EquivOver[Circle, Circle, Circle](f, g),
        Prod(FiberOf(Circle, Circle, g, f(base)), IntSigns(circleMapDegree(g), circleMapDegree(f)))) {
    circleMapsOver(f, g)
}

theorem reversed : EquivOver[Circle, Circle, Circle](circleDegreeMap(Below(suc(zero))), circleDegreeMap(intTwo)) {
    alignTurns(Below(suc(zero)), intTwo, refl)
}

def k : Circle -> Circle { fn x => base }
def e : EquivOver[Circle, Circle, Circle](k, k) { (circleReflection, fn x => sym(loop)) }

theorem wind : Path(Int, snd(fst(fst(constantCircleDeck)(e))), intOne) { refl }
```

## Symmetries of double covers

The bit records the connected component. A cover also has a concrete
base fiber, a [two-element type](../topology/twotypes.jhp) whose sheets
have no chosen order. The [full space of double covers](../topology/coverpaths.jhp)
is the product of this type of fibers with the bit. When the bits agree,
each identification of the base fibers extends uniquely to the covers.

```jihoop check
import "@libmath/universe.jhp" *

theorem split : Equiv(DoubleCover, Prod(TwoElement, Bool)) { doubleCoverSpace }

theorem extend(F: DoubleCover, G: DoubleCover, h: Path(Bool, coverCode(F), coverCode(G)))
    -> Equiv(Path(DoubleCover, F, G), Path(Type, fst(F)(base), fst(G)(base))) {
    coverEvaluation(F, G, h)
}
```

Here `TwoElement` is [the component of Bool](../foundations/typecomponent.jhp)
in the universe, presented in `Type1` using small equivalences. The
[general splitting theorem](../topology/familysplit.jhp) applies whenever
a complete classification of marked families is independent of the marking.

By [fiberwise univalence](../foundations/homotopy.jhp), loops at a cover
are exactly its [deck transformations](../topology/coverdeck.jhp).
Both the trivial and connected covers have two such transformations.
The nonidentity one exchanges the sheets above every point, and applying
it twice returns the original element.

```jihoop check
import "@libmath/universe.jhp" *

theorem automorphisms(F: DoubleCover) -> GroupIso(Deck(F), Bool, deckGroup(F), fst(f2Add)) {
    deckIso(F)
}

theorem exchange(F: DoubleCover, x: Circle, z: fst(F)(x))
    -> Path(fst(F)(x), deckAction(F, deckSwap(F), x, z), z) -> Empty {
    deckSwapFree(F, x, z)
}
```

## Circle bundles on the sphere

A [marked family on the sphere](../topology/spherefamily.jhp) consists
of a family F and a path identifying F(`pole`) with X. The generating
surface gives a square of types. Applying the center equivalence to this
square assigns a loop to each point of X. All of this works in arbitrary
universes, even when X has higher paths.

A [section](../topology/spheresections.jhp) chooses a point x of X and
a contraction of its loop. To see why, slide one edge of a lift of the
surface along each row until the entire lift lies in X. Transposing this
last square gives the contraction. The equivalence keeps the choice of
contraction.

```jihoop check
import "@libmath/universe.jhp" *

theorem read(X: Type1) -> Equiv(SphereFamily(X), HomotopyCenter(X)) { sphereFamilies(X) }

theorem sections(X: Type, F: SphereFamily(X))
    -> Equiv((z: Sphere) -> fst(F)(z), Sigma(x: X, Path(Path(X, x, x), fst(sphereFamilies(X))(F, x), refl(x)))) {
    sphereFixedPoints(X, F)
}
```

For a [marked circle bundle](../topology/circlebundle.jhp), the winding
number at `base` determines the whole family up to a path preserving the
marking. The Hopf bundle has class 1. Pulling it back along a sphere map
of degree n gives a representative of class n. In general,
[pullback by a pointed map](../topology/pointedaction.jhp) multiplies
the class by the degree, even when the map preserves the pole by a
nonconstant path.

```jihoop check
import "@libmath/universe.jhp" *

theorem classes : Equiv(CircleBundle, Int) { circleBundles }

theorem pull(F: CircleBundle, g: PointedMap(Sphere, pole, Sphere, pole))
    -> Path(Int, circleBundleClass(pullSphereFamily(Circle, F, g)),
        mulInt(circleBundleClass(F), sphereMapDegree(fst(g)))) {
    circleBundlePull(F, g)
}

theorem opposite : Path(Int, circleBundleClass(circleBundle(Below(zero))), Below(zero)) {
    circleBundleBeta(Below(zero))
}
```

The section space is equivalent to the product of the circle with the
proposition that the class vanishes. In particular a single section gives
a trivialization, and the positive generator admits no section.

```jihoop check
import "@libmath/universe.jhp" *

theorem trivial(F: CircleBundle, f: (z: Sphere) -> fst(F)(z)) -> Path(CircleBundle, F, productBundle) {
    trivializeCircleBundle(F, f)
}

theorem obstruct(s: (z: Sphere) -> Hopf(z)) -> Empty {
    intOneNotZero(concat(sym(hopfBundleClass), intZero, circleSectionZero(hopfBundle, s)))
}
```

Pasting marked bundles gives an abelian group. The [integral cohomology
comparison](delooping.md#circle-bundles-and-integral-classes) sends
the Hopf bundle to the positive generator of H²(S², ℤ).

## Changing the marking

[Changing the pole identification](../topology/familychange.jhp) transports
each orbit along the change of fiber. For circle bundles, a rotation
preserves the integer class and [a reflection](../topology/bundlemark.jhp)
negates it. Both operations leave the underlying family unchanged.

```jihoop check
import "@libmath/universe.jhp" *

theorem reflection : Path(Int, circleBundleClass(changeSphereMark(ua(circleReflection), hopfBundle)), Below(zero)) {
    concat(reverseCircleBundle(hopfBundle), Below(zero), path i => negInt(hopfBundleClass(i)))
}
```

An [unmarked circle bundle](../topology/ordinarybundle.jhp) retains
[only the existence of a marking](../topology/unmarked.jhp). Its class
is the absolute value of the marked class. Equal natural numbers give
mere equality of bundles. Every set-valued invariant factors uniquely
through this number, even if the target set lies in a larger universe.
A section exists exactly when the number is zero.

```jihoop check
import "@libmath/universe.jhp" *

theorem compare(F: UnmarkedCircleBundle, G: UnmarkedCircleBundle)
    -> Equiv(Path(Nat, bundleMagnitude(F), bundleMagnitude(G)), Mere(Path(UnmarkedCircleBundle, F, G))) {
    sameUnmarkedBundle(F, G)
}

theorem classify(B: Type1, s: IsSet(B)) -> Equiv(Nat -> B, UnmarkedCircleBundle -> B) {
    unmarkedBundleUniversal.{1}[B](s)
}
```

Pullback now works along any map of the sphere. The two signs disappear
independently. For instance, pulling a bundle of class −2 back by a map
of degree −2 gives magnitude 4.

```jihoop check
import "@libmath/universe.jhp" *

theorem multiply(F: UnmarkedCircleBundle, g: Sphere -> Sphere)
    -> Path(Nat, bundleMagnitude(pullUnmarkedBundle(F, g)), timesNat(bundleMagnitude(F), absInt(sphereMapDegree(g)))) {
    bundleMagnitudePull(F, g)
}
```

## Paths and automorphisms of bundles

Given markings on both bundles, the full [space of paths after forgetting
the markings](../topology/bundlepaths.jhp) has two coordinates. The first
is a point of the circle. The second is [a sign taking one integer class to
the other](../algebra/intsigns.jhp). In particular, `alignCircleBundles`
constructs an actual path from equality of absolute values when both
markings are supplied.

```jihoop check
import "@libmath/universe.jhp" *

theorem coordinates(F: CircleBundle, G: CircleBundle)
    -> Equiv(Path(UnmarkedCircleBundle, forgetBundleMark(F), forgetBundleMark(G)),
        Prod(Circle, IntSigns(circleBundleClass(F), circleBundleClass(G)))) {
    circleBundlePaths(F, G)
}
```

The [path lifting equivalence](../foundations/totalspace.jhp) lets the
initial marking vary while keeping the final one fixed. The resulting
[change of marking](../topology/familypaths.jhp) is a loop of types.
Its two coordinates compute by `bundlePathPosition` and `bundlePathSign`.

For an automorphism of a bundle of nonzero class, the sign must preserve
orientation. At class zero either sign works. Thus the Hopf bundle has a
circle of automorphisms over the sphere, and the product has two circles.

```jihoop check
import "@libmath/universe.jhp" *

def H : UnmarkedCircleBundle { forgetBundleMark(hopfBundle) }
def P : UnmarkedCircleBundle { forgetBundleMark(productBundle) }

theorem hopfAut : Equiv(Path(UnmarkedCircleBundle, H, H), Circle) {
    nonzeroBundleLoops(hopfBundle, fn p => intOneNotZero(concat(sym(hopfBundleClass), intZero, p)))
}

theorem productAut : Equiv(Path(UnmarkedCircleBundle, P, P), Prod(Circle, Bool)) {
    zeroBundleLoops(productBundle, productBundleClass)
}
```

## Higher paths of families

Suppose pointed maps from (X, a) to (Y, g(a)) form a set.
[Evaluation at a](../topology/evaluation.jhp) then gives an equivalence
on the paths between any two homotopies from f to g. The inverse
first lifts the homotopies to pointed maps. Once the pointing is fixed,
the set hypothesis makes the extra coherence unique.

```jihoop check
import "@libmath/universe.jhp" *

theorem squares(X: Type, Y: Type1, a: X, f: X -> Y, s: IsSet(PointedMap.{0, 1}(X, a, Y, f(a))))
    -> Equiv(DoubleLoop(X -> Y, f), DoubleLoop(Y, f(a))) {
    evaluationSquares.{0, 1}[X, Y](a, f, s)
}
```

For an unmarked family with groupoid fibers on the sphere, the set
hypothesis follows from the center computation. [Evaluate a square of
families](../topology/familyhigher.jhp) at the pole to get a square of
types. This identifies the second homotopy group with the homotopy
center of the actual pole fiber. All higher loop spaces contract.

For [circle bundles](../topology/bundlehigher.jhp) every component
therefore has second homotopy group ℤ. A marking chooses the sign.
The integer of a square is the class of the family obtained by evaluating
the square at the pole. Reflecting the marking negates this integer.

```jihoop check
import "@libmath/universe.jhp" *

theorem second(F: CircleBundle)
    -> GroupIso(DoubleLoop(UnmarkedCircleBundle, forgetBundleMark(F)), Int, bundlePi2(forgetBundleMark(F)), integerGroup) {
    bundlePi2Iso(F)
}

theorem read(F: UnmarkedCircleBundle, p: Path(Type, fst(F)(pole), Circle), q: DoubleLoop(UnmarkedCircleBundle, F))
    -> Path(Int, fst(fst(bundlePi2At(F, p)))(q), circleBundleClass(bundleAtPole(F, p, q))) {
    refl
}
```
