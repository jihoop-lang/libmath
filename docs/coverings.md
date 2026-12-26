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

## Sections and fixed labels

A section has a value in the reference fiber. Taking that value
around any loop returns it unchanged. Conversely, to extend such a
value to x, transport it along a path from a to x. Two choices agree
because one path followed by the reverse of the other is a loop.
The [extension proof](../topology/fixedsections.jhp) uses this
agreement and sethood to recover a value from a mere path.

`fixedSections` works for sets in any universe over a small connected
base. For larger bases, `sectionsAlong` accepts a proof of
`ConnectedInto` specifying the universe of propositions available
for eliminating paths. The [torsor eliminator](../topology/ksections.jhp)
gets such a proof from the mere existence of a frame.

For [marked covers](../topology/coversections.jhp) the fixed points
are precisely the labels fixed by every element of the fundamental
group. The forward map evaluates the section and reads the chosen
label. The inverse constructs a section from a fixed label.

```jihoop check
import "@libmath/coverings.jhp" *

theorem evaluate(X: Type, a: X, c: BasedConnected(X, a), A: Type, s: IsSet(A), F: MarkedCover(X, a, A),
    f: (x: X) -> fst(F)(x)) -> Path(A, fst(fst(coverSections(a, c, A, s, F))(f)), transport(snd(F), f(a))) {
    refl
}

theorem extend(X: Type, a: X, c: BasedConnected(X, a), A: Type, s: IsSet(A), k: CoverRepresentation(X, a, A, s))
    -> Equiv((x: X) -> fst(coverFromRep(a, c, A, s, k))(x),
        Sigma(z: A, (g: Pi1(X, a)) -> Path(A, fst(fst(k)(g))(z), z))) {
    coverFromRepSections(a, c, A, s, k)
}
```

For example, the [color cover](../tests/coversections.jhp) has no
section because one turn exchanges both labels.

## Components and the fundamental group of a cover

Choose x and y in the fiber at a. A path in the total space from
(a, x) to (a, y) projects to a loop. This loop sends the label of x to
the label of y. Conversely, such a loop has a unique lift between these
points. [Passing to path classes](../topology/coverlifting.jhp) gives
the following equivalence.

```jihoop check
import "@libmath/coverings.jhp" *

theorem lift(X: Type, a: X, c: BasedConnected(X, a), A: Type, s: IsSet(A), F: MarkedCover(X, a, A),
    x: fst(F)(a), y: fst(F)(a))
    -> Equiv(SetTrunc(Path(CoverTotal(a, A, F), (a, x), (a, y))),
        Sigma(g: Pi1(X, a), Path(A, fst(fst(coverRepresentation(a, c, A, s, F))(g))(transport(snd(F), x)),
            transport(snd(F), y)))) {
    coverPathClasses(a, c, A, s, F, x, y)
}
```

The proof uses [setTruncTotal](../foundations/liftclasses.jhp).
When the data over a point depend only on its component and form a set,
one can take components before or after adding those data. Both maps
compute on representatives.

Every component meets the reference fiber. Thus two points there
lie in the same component exactly when their labels are in the same
orbit. With x chosen, [coverConnected](../topology/coverconnected.jhp)
characterizes connectedness by surjectivity of the orbit map at its
label. Without a chosen point, `coverTransitive` requires transitivity
and mere inhabitance of A. On the empty set the transitivity condition
holds vacuously.

For x = y the projected loops form the
[stabilizer subgroup](../topology/coverstabilizer.jhp). The isomorphism
`coverPi1Iso` identifies the fundamental group of the cover at (a, x)
with this subgroup. The inclusion computes to the induced map on
fundamental groups.

```jihoop check
import "@libmath/coverings.jhp" *

theorem project(X: Type, a: X, c: BasedConnected(X, a), A: Type, s: IsSet(A), F: MarkedCover(X, a, A),
    x: fst(F)(a), p: Pi1(CoverTotal(a, A, F), (a, x)))
    -> Path(Pi1(X, a), fst(fst(fst(coverPi1Iso(a, c, A, s, F, x)))(p)),
        pi1Map[CoverTotal(a, A, F), X](fn u => fst(u), (a, x), p)) {
    refl
}
```

In the [color cover](../tests/coverlifting.jhp) the constant loop
reaches false and the generator reaches true. The total space is
connected, and a single turn cannot lift to a loop at false.
The [indexed description](universe.md#two-turns-around-the-circle)
identifies this total space with a circle and its stabilizer with the
even windings.


## Maps of covers

To give a map over X from one cover to another, give a function
between the two sets of labels. For every loop, applying the function
and then following the loop must agree with following the loop first.
[Intertwines](../topology/covermaps.jhp) expresses this equation.

```jihoop check
import "@libmath/coverings.jhp" *

theorem maps(X: Type, a: X, c: BasedConnected(X, a), A: Type, s: IsSet(A), B: Type, t: IsSet(B),
    F: MarkedCover(X, a, A), G: MarkedCover(X, a, B))
    -> Equiv((x: X) -> fst(F)(x) -> fst(G)(x), ActionMaps(a, A, s, B, t,
        coverRepresentation(a, c, A, s, F), coverRepresentation(a, c, B, t, G))) {
    classifyCoverMaps(a, c, A, s, B, t, F, G)
}

theorem evaluate(X: Type, a: X, c: BasedConnected(X, a), A: Type, s: IsSet(A), B: Type, t: IsSet(B),
    F: MarkedCover(X, a, A), G: MarkedCover(X, a, B), f: (x: X) -> fst(F)(x) -> fst(G)(x), z: A)
    -> Path(B, fst(readCoverMap(a, c, A, s, B, t, F, G, f))(z), transport(snd(G), f(a, backwards(snd(F), z)))) {
    refl
}
```

The proof treats a map as a section of the family of function spaces.
[Monodromy preserves evaluation](../topology/coveroperation.jhp),
so a fixed function is exactly an equivariant function. The same proof
with equivalences gives `classifyCoverEquivs`. The
[identity and composition laws](../topology/covermorphisms.jhp)
are `coverMapId` and `coverMapCompose`. For two covers with the same
set of labels, `coverIsomorphisms` identifies paths after forgetting
the markings with equivariant permutations.

## Deck transformations

A deck transformation is a loop in the space of unmarked covers.
Choosing labels identifies the deck group with the
[centralizer of the monodromy](../topology/deckcentralizer.jhp).
Its elements are the permutations commuting with every loop action.

```jihoop check
import "@libmath/coverings.jhp" *

theorem centralizer(X: Type, a: X, c: BasedConnected(X, a), A: Type, s: IsSet(A), F: MarkedCover(X, a, A))
    -> GroupIso(CoverDeck(a, A, forgetFamilyMark(a, A, F)),
        MonodromyCentralizer(a, A, s, coverRepresentation(a, c, A, s, F)),
        coverDeckGroup(a, c, A, s, forgetFamilyMark(a, A, F)),
        centralizerGroup(a, A, s, coverRepresentation(a, c, A, s, F))) {
    coverDeckIso(a, c, A, s, F)
}
```

For example, [label four sheets by the corners of a square](../tests/deckcentralizer.jhp)
and act by a quarter turn around the circle. Reflection across the
diagonal reverses a quarter turn, so this permutation cannot come from
a deck transformation.

When the total space is connected, [one value determines a map of
covers](../topology/deckfree.jhp). A deck transformation fixing a
point therefore equals the identity. The theorem `coverDeckFree`
applies in every fiber.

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

theorem twoNonzero(p: Path(Int, intTwo, intZero)) -> Empty {
    intOneNotZero(path i => halfInt(p(i)))
}

theorem choices : Equiv(IntMod(intTwo), PowerLift(minusSix, intTwo)) {
    powerLifts(minusSix, intTwo, twoNonzero, signed)
}

theorem zeroDegrees : Equiv(Int, BasedPowerLift(intZero, intZero)) {
    composeEquiv[Int, LiftDegree(intZero, intZero), BasedPowerLift(intZero, intZero)](
        reverseEquiv(zeroLiftDegree), basedPowerLifts(intZero, intZero))
}
```
