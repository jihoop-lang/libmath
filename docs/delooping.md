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

## Circle bundles and integral classes

[Marked circle bundles over the sphere](universe.md#circle-bundles-on-the-sphere)
form an abelian group. To add two bundles, [paste their squares of
types](../topology/familygroup.jhp) along the marked boundary. Exchanging
the axes proves commutativity. The resulting group is [isomorphic to
H²(S², ℤ)](../topology/bundleh2.jhp), with the Hopf family representing
the positive generator.

```jihoop check
import "@libmath/secondcohomology.jhp" *

theorem integral : GroupIso(CircleBundle, SphereH2(integerAbelian), circleBundleGroup, sphereH2Group(integerAbelian)) {
    circleBundleH2
}

theorem generator : Path(SphereH2(integerAbelian), bundleClass(hopfBundle), sphereH2Rep(integerAbelian, intOne)) {
    bundleClassHopf
}

theorem realize(c: SphereH2(integerAbelian)) -> Path(SphereH2(integerAbelian), bundleClass(integralBundle(c)), c) {
    integralBundleClass(c)
}
```

The inverse `integralBundle` pulls the Hopf family back along a sphere
map of the required degree. `bundleClassSections` identifies the section
space with the circle times the proposition that the cohomology class
vanishes. [Reflecting the sphere](../topology/bundleinverse.jhp) and
reflecting the marking give the same inverse bundle.

```jihoop check
import "@libmath/secondcohomology.jhp" *

theorem natural(F: CircleBundle, g: PointedMap(Sphere, pole, Sphere, pole))
    -> Path(SphereH2(integerAbelian), bundleClass(pullSphereFamily(Circle, F, g)),
        pullPointedH2(integerAbelian, bundleClass(F), g)) {
    bundleClassPull(F, g)
}

theorem flip(F: CircleBundle)
    -> Path(CircleBundle, pullSphereFamily(Circle, F, (reflectSphere, refl)), changeSphereMark(ua(circleReflection), F)) {
    bundleReflections(F)
}
```

For a small groupoid X, `sphereFamilyH2(X, h)` gives the same comparison
with coefficients in the [homotopy center](universe.md) of X.
`characteristicPull` proves naturality of every additive class on these
marked families. Both sides of the comparison are multiplication by the
degree of the pointed map.

## Second cohomology of the torus

For a pointed map T² → Y, the [torus eliminator](../topology/torusuniversal.jhp)
records two loops and a square bounded by them. Suppose ΩY is connected
and Ω²Y is a set. Then [`torusSplitting`](../topology/torustile.jhp) identifies
the entire pointed mapping space with ΩY × ΩY × Ω²Y.

To see why the square can vary independently, first move one edge loop
around a closed path. The square used to prove Eckmann–Hilton gives
a cube returning the tile to its starting value. Transposing the cube
handles the other edge. This proves trivial monodromy, so
[transport to any pair of edges](../topology/trivialization.jhp) is
independent of the paths to those edges.

For Y = K(A, 2) the two loop factors are connected and the square gives
a single element of A. This computes H²(T², A) ≅ A. The pointed mapping
space is a set exactly when A is trivial.

```jihoop check
import "@libmath/secondcohomology.jhp" *

theorem split(A: Type, D: AbelianGroup(A))
    -> Equiv(Prod(TorusEdges(k2Base(D)), K2Squares(D)), TorusMaps(D)) {
    torusFactors(D)
}

theorem integralMaps(s: IsSet(TorusMaps(integerAbelian))) -> Empty {
    intOneNotZero(fst(torusMapsSetCriterion(integerAbelian))(s, intOne, intZero))
}

theorem classes(A: Type, D: AbelianGroup(A), B: Type, s: IsSet(B))
    -> Equiv(A -> B, (Torus -> K2(A, D)) -> B) {
    torusH2Universal[A, B](D, s)
}
```

[`torusH2Read`](../topology/torush2.jhp) reads a pointed map's class.
By `sameTorusH2`, two values agree exactly when the pointed maps are
merely homotopic. For arbitrary maps [`torusH2Class`](../topology/torusordinary.jhp)
uses the same class independently of a choice of pointing.
The theorem above gives unique factorization through this class
for any invariant with values in a small set B.

[Collapsing the two circles](../topology/toruscollapse.jhp) gives a map
T² → S² carrying the tile to the generating square. Pullback along it
is the group isomorphism `collapseH2Iso`. [Exchanging axes](../topology/torusmaps.jhp)
transposes the square and hence negates the class. The proof
[`transposeInverse`](../topology/squaretranspose.jhp) works for every
double loop before truncation. The [winding formula](../topology/torusdegree.jhp)
`torusH2Wind` says that wrapping the two circles m and n times acts
by multiplication by mn, including zero and negative windings.

```jihoop check
import "@libmath/secondcohomology.jhp" *

def integral : Torus -> K2(Int, integerAbelian) { fst(torusH2Rep(integerAbelian, intOne)) }

theorem reversed : Path(Int, torusH2Class(integerAbelian, fn t => integral(swapTorus(t))), Below(zero)) {
    concat(torusH2Swap(integerAbelian, integral), Below(zero),
        path i => negInt(torusH2ClassBeta(integerAbelian, intOne, i)))
}
```

## Second cohomology of suspensions

For a pointed type (X, x), a pointed map ΣX → Y amounts to a pointed map
X → ΩY. Start with [the two poles and the meridians](../foundations/suspension.jhp).
Fix the north pole at the basepoint of Y. The south pole and the meridian
through x now form a contractible pair. The [adjunction](../topology/suspensionloop.jhp)
removes that pair. In the other direction `suspensionLoopBeta` reads back the
given loop at each meridian by computation. Y can lie in any universe.

For connected X, taking Y = K(A, 2) gives [the suspension isomorphism](../topology/suspensionh2.jhp)
H²(ΣX, A) ≅ H¹(X, A). The pointed mapping space is already a set.
The group operation comes from pointwise addition of characters on π₁(X, x).

```jihoop check
import "@libmath/suspension.jhp" *

theorem shift(X: Type, x: X, c: BasedConnected(X, x), A: Type, D: AbelianGroup(A))
    -> GroupIso(SuspH2(X, D), H1(x, c, D), suspH2Group(x, c, D), h1Group(x, c, D)) {
    suspH2Iso(x, c, D)
}

theorem unbased(X: Type, x: X, c: BasedConnected(X, x), A: Type, D: AbelianGroup(A), B: Type, s: IsSet(B))
    -> Equiv(H1(x, c, D) -> B, (Susp(X) -> K2(A, D)) -> B) {
    suspH2Universal[X, A, B](x, c, D, s)
}

theorem threeSphere(A: Type, D: AbelianGroup(A))
    -> GroupIso(SuspH2(Sphere, D), One, suspH2Group(pole, spherePathConnected, D), trivialGroup) {
    suspSphereH2Iso(D)
}
```

For an arbitrary map F on ΣX, `suspH2Class` recovers its character and
`suspH2ClassBeta` verifies the representative of each character.
[Pullback along Σf](../topology/suspensionnatural.jhp) corresponds to
precomposing a character with π₁(f), for both pointed and ordinary maps.

| X | H²(ΣX, A) | [Isomorphism](../topology/suspensionspaces.jhp) |
| --- | --- | --- |
| Circle | A | `suspCircleH2Iso` |
| 2-sphere | 0 | `suspSphereH2Iso` |
| Figure eight | A × A | `suspEightH2Iso` |
| Torus | A × A | `suspTorusH2Iso` |

## Degree and pullback

The [degree of a map](../topology/spheremaps.jhp) S² → S² is defined
without a chosen path from the image of the pole back to the pole.
Every choice would give the same integer because the loop space of S²
is connected. The degree determines the homotopy class, and
`sphereDegreeMap(n)` realizes each integer n.

```jihoop check
import "@libmath/secondcohomology.jhp" *

theorem classify : Equiv(SetTrunc(Sphere -> Sphere), Int) { sphereMapClasses }

theorem composition(f: Sphere -> Sphere, g: Sphere -> Sphere)
    -> Path(Int, sphereMapDegree(fn x => f(g(x))),
        mulInt(sphereMapDegree(f), sphereMapDegree(g))) {
    sphereMapDegreeCompose(f, g)
}
```

For individual maps, `sameMapDegree(f, g)` identifies equality of degrees
with `Trunc(Path(Sphere -> Sphere, f, g))`. The truncation records existence
of a homotopy while allowing different homotopies between the same maps.

The multiplication law above and the [action on H²](../topology/h2degree.jhp)
follow from a single [pullback theorem](../topology/sphereaction.jhp).
An invariant that takes pasting to group multiplication factors through
π₂(S²). It sends each square to the [integer power](algebra.md#integer-powers-and-the-initial-ring)
of its value at the generating square, with exponent given by the degree.

```jihoop check
import "@libmath/secondcohomology.jhp" *

theorem pull(A: Type, D: AbelianGroup(A), f: Sphere -> K2(A, D), g: Sphere -> Sphere)
    -> Path(A, sphereH2Class(D, fn x => f(g(x))),
        intPower(fst(D), sphereH2Class(D, f), sphereMapDegree(g))) {
    sphereH2Degree(D, f, g)
}
```

In additive notation this is multiplication by the degree.
`pullSphereH2` packages the action as a homomorphism.
`pullSphereH2Id` and `pullSphereH2Compose` prove the contravariant
functor laws. The [client](../tests/spheredegree.jhp) pulls the integral
class 2 back along a map of degree −1 and obtains −2.

## The two orientations

A self-map of the sphere is an equivalence exactly when its degree has
absolute value one. The [integer unit criterion](../algebra/intunits.jhp)
computes the two possible units. Conversely, an inverse degree gives
a candidate inverse map. Both composites have degree one, so they are
merely homotopic to the identity. [Bi-invertibility is a proposition](../foundations/reindex.jhp),
which allows the proof to use both homotopies under truncation.

```jihoop check
import "@libmath/secondcohomology.jhp" *

theorem criterion(f: Sphere -> Sphere)
    -> Equiv(BiInv(Sphere, Sphere, f), Path(Nat, absInt(sphereMapDegree(f)), suc(zero))) {
    sphereEquivalenceCriterion(f)
}

def checkDegree(n: Int) -> Bool {
    verdict(decideSphereAtDegree(sphereDegreeMap(n), n, sphereDegreeMapBeta(n)))
}

theorem accepts : Path(Bool, checkDegree(Below(zero)), true) { refl }
theorem rejects : Path(Bool, checkDegree(Above(suc(suc(zero)))), false) { refl }
```

`decideSphereAtDegree` takes a proved value of the degree so that the
numerical test can reduce even when the map is abstract. The two
[representatives](../topology/sphereorientation.jhp) are the identity
and reflection of one dimension of the generating square. The Boolean
`true` denotes orientation reversal. `sphereH2Reflection` proves that
reflection negates every class in H²(S², A).

## Loops in the universe

For a small type X, [univalence](univalence.md) identifies loops based
at X in the universe with self-equivalences of X. This gives a small
model `UniversePi1(X)` by taking the set truncation of those
self-equivalences. [The group](../topology/universegroup.jhp) uses
composition, in the order of path concatenation. `universeUniversal`
proves the factorization property for maps to sets in any universe.

At the sphere, [the sign](../topology/sphereaut.jhp) identifies the
fundamental group of the universe with the two-element group. A loop
has sign `true` if transport reverses orientation. Concatenating two
loops takes the exclusive OR of their signs.

```jihoop check
import "@libmath/secondcohomology.jhp" *

theorem twoSigns : GroupIso(UniversePi1(Sphere), Bool, universeGroup(Sphere), fst(f2Add)) {
    sphereAutIso
}

theorem observe(B: Type2, s: IsSet(B)) -> Equiv(Bool -> B, Path(Type, Sphere, Sphere) -> B) {
    sphereLoopUniversal.{2}[B](s)
}

theorem reflection : Path(Bool, sphereLoopSign(ua(sphereReflection)), true) {
    sphereLoopSignReflection
}
```

This computes the components of the self-equivalence space.
The [client](../tests/orientations.jhp) separates the loop of reflection
from reflexivity and verifies the sign of two consecutive reflections.
