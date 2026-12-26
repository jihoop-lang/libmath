# Groups, rings and fields

The signed winding number identifies the fundamental group π₁(S¹)
with the integers.

$$
\operatorname{wind} : \pi_1(S^1)\overset{\cong}{\longrightarrow}\mathbb Z
$$

Reducing it modulo two tells whether a loop goes around the circle an odd number
of times. Both operations preserve the group law. Check their proofs and
print the addition and multiplication tables of the two-element field
from the repository root.

```sh
jihoop check algebra.jhp
jihoop check topology/loopparity.jhp
jihoop run examples/orientation.jhp
jihoop run examples/f2.jhp
```

Import [algebra.jhp](../algebra.jhp) for the group, ring, field and
quotient libraries. [topology.jhp](../topology.jhp) includes the
general fundamental group and computations for the circle, torus,
sphere and figure eight. Import individual modules when only part
of a library is needed.

The definitions use dependent pairs, functions and paths in the
[cubical fragment](https://jihoop-lang.github.io/jihoop/docs/cubical/). Each snippet below is a separate file.
Save one in `demo.jhp` and run `jihoop check demo.jhp`.

For the quotient by a normal subgroup, G / ker f ≅ im f and the
example ℤ/2ℤ ≅ (𝔽₂, +), see [Set truncation and quotients](quotients.md).
For equality of subgroups and the action of ℤ/H on the sheets of a
cover, see [Circle covers and subgroups of ℤ](circlesubgroups.md).
For ring homomorphisms, ideals, localization and the spectrum of a ring,
see [Algebraic geometry and schemes](geometry.md).

## Groups on a fixed carrier

`Group(A)` packages operations and proofs on the type `A` at any
[universe level](https://jihoop-lang.github.io/jihoop/docs/cubical/#universe-parameters). The group
argument selects the operation, so multiple structures can share a
carrier. For the integers, `mul` is addition and `inverse` is negation.

```jihoop check
import "@libmath/algebra/group.jhp" { inverse, undoLeft }
import "@libmath/algebra/intgroup.jhp" { integerGroup, negInt }
import "@libmath/data/integer.jhp" { Above, Below, Int, addInt }
import "@libmath/data/nat.jhp" { suc, zero }

theorem undoShift(x: Int, y: Int) -> Path(Int, addInt(negInt(x), addInt(x, y)), y) {
    undoLeft(integerGroup, x, y)
}

theorem minusOne : Path(Int, inverse(integerGroup, Above(suc(zero))), Below(zero)) {
    refl
}
```

The first projection forgets one layer of structure. For example,
`fst(integerAbelian)` is `integerGroup`, and `fst(integerGroup)` is its
additive monoid. [group.jhp](../algebra/group.jhp) supplies constructors
`makeMonoid` and `makeGroup` and both cancellation laws.

| Structure | Data and laws added at this layer |
| --- | --- |
| `Semigroup(A)` | A binary operation, a proof that `A` is a set and associativity |
| `Monoid(A)` | An identity and its left and right laws |
| `Group(A)` | An inverse function and its left and right laws |
| `AbelianGroup(A)` | Commutativity |

[monoid.jhp](../algebra/monoid.jhp) supplies the first two
layers and the projections `monoidSet`, `productAssoc`, `identityLeft`
and `identityRight`. [sets.jhp](../foundations/sets.jhp)
defines `IsSet(A)` to mean any two paths with the same endpoints are
equal. [intset.jhp](../data/intset.jhp) proves this for signed
integers by normalizing paths. [intInd](../data/integer.jhp)
starts at zero and steps in both directions. Commutation with the two
steps lets [intgroup.jhp](../algebra/intgroup.jhp) prove
associativity by showing each addition map is a translation.

## Homomorphisms and isomorphisms

[GroupHom](../algebra/grouphom.jhp) pairs a function with a path witnessing
preservation of multiplication for every pair of inputs. This is an
instance of [PreservesOp](../algebra/operation.jhp). The
proofs for composites and inverses also apply to both ring operations.
`homUnit` and `homInverse` derive the other two laws by cancellation.
`GroupIso(A, B, G, H)` contains homomorphisms in both directions and
both round-trip laws. [makeGroupIso](../algebra/hom.jhp) derives the inverse
homomorphism law from the forward law and the two round trips.
Use `groupIsoOfEquiv` for a product-preserving equivalence. When an
equivalence reverses products, as in [deck transformations of the figure
eight](deck.md#integer-and-word-translations), `groupIsoOfAntiEquiv` takes the
inverse in the target group to restore the order.

`zeroHom[A, B](G, H)` sends every element to the unit of `H`.
[Characters](../algebra/characters.jhp) and [cochains](../cohomology/cochain.jhp)
export the same definition, even when `A` and `B` lie in different universes.

[groupCategory](../category/groupcategory.jhp) and
[ringCategory](../category/ringcategory.jhp) both use
[structuredCategory](../category/structured.jhp). The input
specifies what a function must preserve, why preservation is a
proposition and how it behaves under identity and composition.
The [Yoneda example](yoneda.md#the-yoneda-embedding) applies this to
the parity homomorphism from ℤ to the additive group of 𝔽₂.

```jihoop check
import "@libmath/algebra/grouphom.jhp" { homInverse }
import "@libmath/algebra/hom.jhp" { GroupIso }
import "@libmath/algebra/intgroup.jhp" { integerGroup, negInt }
import "@libmath/data/integer.jhp" { Int, addInt }
import "@libmath/foundations/cubical.jhp" { concat, sym }
import "@libmath/topology/circle.jhp" { base }
import "@libmath/topology/pi1.jhp" { circlePi1, circlePi1Iso, turnsAdd }
import "@libmath/topology/winding.jhp" { Loops, turns, winding }

def windingIso : GroupIso(Loops, Int, circlePi1, integerGroup) { circlePi1Iso }

theorem reverseWinding(p: Loops) -> Path(Int, winding(sym(p)), negInt(winding(p))) {
    homInverse[Loops, Int](circlePi1, integerGroup, fst(windingIso), p)
}

theorem twoTurns(x: Int, y: Int)
    -> Path(Loops, turns(addInt(x, y)), concat(turns(x), base, turns(y))) {
    turnsAdd(x, y)
}
```

[loopgroup.jhp](../topology/loopgroup.jhp) proves the unit, inverse and
associativity laws of path concatenation. To form a group directly on
loops at a point, `loopGroup` requires a proof that this loop space is
a set. [pi1.jhp](../topology/pi1.jhp) obtains that proof for the circle by
transporting `intSet` backwards along [loopSpace](../topology/winding.jhp).
This avoids needing a general set truncation. The group operation
remains path concatenation, and [windingConcat](../topology/winding.jhp)
proves the forward homomorphism law.

## Integer powers and the initial ring

For a group G, `intPower(G, x, n)` starts at the unit and multiplies
on the right by x for positive steps and by its inverse for negative
steps. This works for noncommutative groups and for carriers in
arbitrary universes. [The universal property of ℤ](../algebra/intpower.jhp)
identifies a homomorphism from ℤ with its value at 1.

```jihoop check
import "@libmath/algebra.jhp" *

theorem powers(A: Type1, G: Group(A)) -> Equiv(GroupHom(Int, A, integerGroup, G), A) {
    integerUniversal(G)
}

theorem signs : Path(Int, mulInt(Below(suc(zero)), Below(zero)), Above(suc(suc(zero)))) {
    refl
}
```

For the additive group of integers, this operation computes signed
multiplication. [The integer ring](../algebra/integerring.jhp) takes
`mulInt` as its product. A unital homomorphism into a commutative ring C
must send n to `intCast(C, n)`, the sum of n copies of the unit with the
appropriate sign. `integerInitial` proves existence and uniqueness together.

```jihoop check
import "@libmath/algebra.jhp" *

theorem unique(A: Type1, C: CommRing(A)) -> IsContr(RingHom(Int, A, integerRing, C)) {
    integerInitial(C)
}

theorem modTwoProduct(m: Int, n: Int)
    -> Path(Bool, oddInt(mulInt(m, n)), and2(oddInt(m), oddInt(n))) {
    mapMul[Int, Bool](integerRing, f2CommRing, parityRingHom, m, n)
}
```

The [parity map](../algebra/parity.jhp) agrees with `intCast(f2CommRing)`
by `intCastParity`. This gives a proof of the product law for the same
algorithm used to [compute classes modulo two](../examples/modtwo.jhp).

[Integer cancellation](../algebra/intdomain.jhp) works for every nonzero
factor. The absolute value sends products to products of natural numbers.
Two positive factors have positive product, so `mulIntZero` proves that
multiplication by a nonzero integer has trivial kernel. The general
[group lemma](../algebra/groupkernel.jhp) `injectiveByKernel` now gives
injectivity. `mulIntCriterion` proves both directions and
`decideMulIntInjective` computes the answer from the factor.

```jihoop check
import "@libmath/algebra.jhp" *

theorem cancel(n: Int, h: Path(Int, n, intZero) -> Empty, x: Int, y: Int,
    p: Path(Int, mulInt(n, x), mulInt(n, y))) -> Path(Int, x, y) {
    mulIntInjective(n, h, x, y, p)
}

theorem negative : Path(Bool, verdict(decideMulIntInjective(Below(suc(zero)))), true) { refl }
theorem zeroFactor : Path(Bool, verdict(decideMulIntInjective(intZero)), false) { refl }
```

The same absolute value law forces two candidate quotients to agree
in [signed integer division](quotients.md#signed-integer-division).

## Paths of groups

`Groups.{u}` pairs a type in universe `u` with a group structure on it.
`Groups` uses level zero. The library proves [group univalence](../algebra/grouppath.jhp)
for any two such pairs at the same level. [The category of groups](univalence.md#univalent-categories)
uses the same construction to turn categorical isomorphisms into paths.
The forward map `pathIso` transports elements along the path of carriers.
The inverse `groupPath` uses `ua` on the underlying equivalence and
the homomorphism law to identify the transported multiplication. The
unit and inverse are determined by multiplication, and the group laws
are propositions. This gives the path of structures over `ua`.

```jihoop check
import "@libmath/algebra/group.jhp" { Group }
import "@libmath/algebra/grouppath.jhp" { Groups, groupUnivalence }
import "@libmath/algebra/hom.jhp" { GroupIso }
import "@libmath/data/integer.jhp" { Above, Below, Int }
import "@libmath/data/nat.jhp" { suc, zero }
import "@libmath/topology/pi1.jhp" { changeSign, circleGroupPath }
import "@libmath/topology/winding.jhp" { Loops, winding }

theorem groupPaths(A: Type, B: Type, G: Group(A), H: Group(B))
    -> Equiv(Path(Groups, (A, G), (B, H)), GroupIso(A, B, G, H)) {
    groupUnivalence[A, B](G, H)
}

theorem carryLoop(p: Loops)
    -> Path(Int, transport(path i => fst(circleGroupPath(i)), p), winding(p)) {
    refl
}

theorem flipOne : Path(Int, transport(path i => fst(changeSign(i)), Above(suc(zero))), Below(zero)) {
    refl
}
```

The two round trips use different facts. For `groupIsoEta`, the two maps
agree by the forward and backward computation laws for `ua`. For
`groupEta`, `uaEta` recovers the given path of carriers. On a fixed
carrier, group structures form a set because they inject into binary
operations. Thus the path of structures over a given carrier path is
unique whenever it exists.

The type of **all** groups has nontrivial loops. In the
[orientation example](../examples/orientation.jhp), the automorphism
`z` ↦ `-z` of the additive group of integers gives the loop `changeSign`.
Transporting 1 along it gives −1. The proof `signNontrivial` shows
that a contraction of this loop would imply −1 = 1. Try
`jihoop run examples/orientation.jhp -- reverse` to start with
the reverse trip around the circle.

## Direct products and the fundamental group of the torus

The [direct product](../algebra/product.jhp) uses `Prod(A, B)`, the
nondependent pair type. Operations, inverses and their laws act on each
coordinate. `firstHom` and `secondHom` project out the factors. The
equivalence `productUniversal` takes a homomorphism into the product to
its two projections, with `pairHom` as the inverse.

[torusgroup.jhp](../topology/torusgroup.jhp) proves

$$
\pi_1(T^2)\cong \pi_1(S^1)\times\pi_1(S^1)\cong\mathbb Z\times\mathbb Z.
$$

Project
a loop along [the splitting of the torus](../topology/torus.jhp), then count
the signed turns in each circle. To invert the map, run the two loops
of signed turns simultaneously. The round trips show that the two
integers determine a loop up to a path. This also makes the loop space
a set, so `loopGroup` applies directly.

```jihoop check
import "@libmath/data/integer.jhp" { Above, Below }
import "@libmath/data/nat.jhp" { suc, zero }
import "@libmath/foundations/cubical.jhp" { concat, sym }
import "@libmath/topology/torus.jhp" { lat, lon, origin }
import "@libmath/topology/torusgroup.jhp" { Lattice, TorusLoops, sameWinding, torusGroupPath }

def route : TorusLoops { concat(concat(lon, origin, lon), origin, sym(lat)) }

theorem location : Path(Lattice, transport(path i => fst(torusGroupPath(i)), route),
    (Above(suc(suc(zero))), Below(zero))) { refl }

theorem commute : Path(TorusLoops, concat(lon, origin, lat), concat(lat, origin, lon)) {
    sameWinding(concat(lon, origin, lat), concat(lat, origin, lon), refl)
}
```

Run `jihoop run examples/torus.jhp` to see `(2, -1)` for this route
and `(0, 0)` for a trip around the boundary of a square.
[CheckTorusGroup.agda](../tests/CheckTorusGroup.agda) checks the
isomorphism and transport computation independently.

## Fundamental groups of arbitrary pointed types

For any small type A and point x, [fundamentalGroup](../topology/fundamental.jhp)
uses `Pi1(A, x) = SetTrunc(Path(A, x, x))`. The elements are homotopy
classes of loops. Multiplication concatenates representatives and
inversion reverses them. [Set truncation](quotients.md) makes each
group law a proposition, so induction on representatives suffices
even when the loops have higher paths.

```jihoop check
import "@libmath/algebra/group.jhp" { mul }
import "@libmath/foundations/cubical.jhp" { concat }
import "@libmath/topology/fundamental.jhp" { Pi1, fundamentalGroup, loopClass }

theorem multiply(A: Type, x: A, p: Path(A, x, x), q: Path(A, x, x))
    -> Path(Pi1(A, x),
        mul(fundamentalGroup(A, x), loopClass(A, x, p), loopClass(A, x, q)),
        loopClass(A, x, concat(p, x, q))) { refl }
```

A map f from A to B induces `pi1Hom(f, x)` at x and f(x). The proofs
`pi1Id` and `pi1Compose` show that this construction preserves identity
and composition. When the loop space is a set, `forgetTruncation` is
an isomorphism to the earlier `loopGroup`.

[pi1Product](../topology/pi1product.jhp) proves π₁(A × B) ≅ π₁(A) × π₁(B).
It uses the two induced projections in one direction and pairs loops
pointwise in the other. In [torusproduct.jhp](../topology/torusproduct.jhp),
`torusProductAgreement` proves that applying this theorem after
splitting the torus gives the same two signed winding numbers on every
class. For example, a trip along the diagonal wraps around both
directions once.

```jihoop check
import "@libmath/data/integer.jhp" { Above }
import "@libmath/data/nat.jhp" { suc, zero }
import "@libmath/topology/circle.jhp" { Circle, base, loop }
import "@libmath/topology/fundamental.jhp" { loopClass, pi1Map }
import "@libmath/topology/torus.jhp" { Torus, pairTorus }
import "@libmath/topology/torusgroup.jhp" { Lattice }
import "@libmath/topology/torusproduct.jhp" { pairedWinding }

def diagonal(x: Circle) -> Torus { pairTorus(x, x) }

theorem degrees : Path(Lattice,
    pairedWinding(pi1Map(diagonal, base, loopClass(Circle, base, loop))),
    (Above(suc(zero)), Above(suc(zero)))) { refl }
```

The [2-sphere](../topology/sphere.jhp) has one point and one square with
constant boundary. The family of set-truncated paths from its pole
has a section given by the constant path at the pole. Set-valued
induction fills the square. Path induction followed by induction on
classes shows that every class agrees with the section. At the pole
this gives [π₁(S²) ≅ 1](../topology/spheregroup.jhp).

```jihoop check
import "@libmath/topology/fundamental.jhp" { Pi1, loopClass }
import "@libmath/topology/sphere.jhp" { Sphere, pole }
import "@libmath/topology/spheregroup.jhp" { sphereConnected }

theorem allClasses(t: Pi1(Sphere, pole))
    -> Path(Pi1(Sphere, pole), loopClass(Sphere, pole, refl), t) {
    snd(sphereConnected(pole))(t)
}
```

This statement concerns **classes** of loops. It gives no contraction
of S². [CheckFundamental.agda](../tests/CheckFundamental.agda) checks
the group construction, induced maps, products and the sphere argument
independently.

## Higher homotopy groups

In [higher.jhp](../topology/higher.jhp), `PiN(A, a, n)` takes the set
truncation of the space of n-fold loops. At zero it gives the components
of A, at one `Pi1(A, a)` and at two `Pi2(A, a)`. The index for
`homotopyGroup(A, a, n)` starts at πₙ₊₁. For πₙ₊₂, `higherAbelian(A, a, n)`
supplies commutativity for the very same product.

```jihoop check
import "@libmath/algebra/group.jhp" { mul }
import "@libmath/data/nat.jhp" { Nat, suc }
import "@libmath/foundations/contractible.jhp" { IsContr }
import "@libmath/topology/circle.jhp" { Circle, base }
import "@libmath/topology/higher.jhp" *
import "@libmath/topology/pi1.jhp" { loopsSet }

theorem commute(A: Type, a: A, n: Nat, x: PiN(A, a, suc(suc(n))), y: PiN(A, a, suc(suc(n))))
    -> Path(PiN(A, a, suc(suc(n))), mul(homotopyGroup(A, a, suc(n)), x, y),
        mul(homotopyGroup(A, a, suc(n)), y, x)) {
    snd(higherAbelian(A, a, n))(x, y)
}

theorem higherCircle(n: Nat) -> IsContr(PiN(Circle, base, suc(suc(n)))) {
    higherContractible(Circle, base, loopsSet, n)
}
```

The **Eckmann–Hilton** proof works on double loops before truncation,
at any universe level. Concatenating a varying row of one square with a
varying row of another gives a square in the loop space. The unit laws
straighten its four edges. The two orders of composition then deform to
the same diagonal. Applying this construction after n iterations gives
commutativity in every dimension from two on.

A function `f` induces `piNMap(f, a, n)` on πₙ, with base point `f(a)`
in the target. At positive dimensions use `piNHom(f, a, n)` on πₙ₊₁.
`piNId` and `piNCompose` compare entire homomorphisms. For example,
`pi2Beta` computes the action on a square by applying `f` at each point.
When the loop space is a set, `higherContractible` contracts all groups
from π₂ on. The [public client](../tests/higher.jhp) applies this to the
circle, torus and figure eight.

## The second homotopy group of the sphere

The next group detects the generating square. In
[pi2.jhp](../topology/pi2.jhp), `Pi2(A, a)` is the fundamental group of
the loop space based at the constant loop. Its elements are classes of
squares with a fixed boundary. For the sphere, the [Hopf family](hit.md#lift-a-square-through-the-hopf-family)
assigns each such square an integer degree. This gives **π₂(S²) ≅ ℤ**.

```jihoop check
import "@libmath/topology.jhp" *

theorem classify : GroupIso(Pi2(Sphere, pole), Int, spherePi2, integerGroup) {
    spherePi2Iso
}

theorem twiceAround : Path(Int, sphereDegree(concat(surface, refl(pole), surface)),
    Above(suc(suc(zero)))) {
    concat(degreeConcat(surface, surface), Above(suc(suc(zero))),
        path i => addInt(degreeSurface(i), degreeSurface(i)))
}

theorem sameClass(p: SphereSquares, q: SphereSquares, h: Path(Int, sphereDegree(p), sphereDegree(q)))
    -> Trunc(Path(SphereSquares, p, q)) { fst(sameDegree(p, q))(h) }
```

`boundarySuspended` recovers a circle loop from its suspension. For
the inverse law, [hopfcode.jhp](../topology/hopfcode.jhp) compares a
sphere loop with a meridian using the set of homotopy classes of paths
between them. Moving both around the generating square preserves this
set. At the basepoints both move by the same turn, and translation
identifies the diagonal sets. The compatibility condition is a
proposition, so connectedness extends it to every pair. Transporting
the constant class along each row now gives `suspendedBoundary`.

`degreeReverse` changes the sign when the first axis is reversed.
`sphereNormalForm` recovers a representative from the degree up to
equality of classes. The last example uses propositional truncation
because the degree determines whether a homotopy exists without
selecting one. The [public client](../tests/pi2.jhp) also checks that
transport along the path of groups computes the degree.

## A nonabelian fundamental group

The [figure eight](eight.md) has two loops meeting at a point.
Its fundamental group is the [free group](../algebra/freegroup.jhp) on
two generators. `eightUniversal` identifies homomorphisms out of
this group with arbitrary pairs of elements of the target group.
The [map to the torus](../topology/abelianization.jhp) records both winding
numbers and is universal for homomorphisms to abelian groups.

## Realizing a group as a fundamental group

The [presentation complex](../topology/presentation.jhp) turns the
multiplication table of any small group G into a connected type. It
has one point and a loop for every element. A square for each pair
x, y has x along the bottom, y on the right and xy along the top.
The left edge stays at the base point. Sliding the top down proves
`groupLoopMul`. A homomorphism gives a map between complexes, and
`complexNatural` identifies its effect on the generator classes.

```jihoop check
import "@libmath/classifying.jhp" *

theorem realize(A: Type, G: Group(A)) -> GroupIso(Pi1(GroupComplex(A, G), groupPoint(A, G)), A,
    fundamentalGroup(GroupComplex(A, G), groupPoint(A, G)), G) {
    complexPi1Iso(G)
}

theorem rightAction : Path(Word, transport(path i =>
    complexCover(freeGroup, groupLoop(Word, freeGroup, generatorB, i)), generatorA),
    mulWord(generatorA, generatorB)) { refl }
```

The [cover](../topology/presentationcover.jhp) has fiber A at the point.
A loop y acts by `rightTranslation(G, y)`, so traversing x then y
multiplies by xy. The free group example distinguishes the two orders.
Associativity supplies the square by univalence.
`transportConcatTypes` accounts for the transport along the constant
side of the universe box, even when the carrier A is still a variable.

For an arbitrary endpoint t, `complexFiber(G, t)` identifies the fiber
with the **set truncation** of paths from the base point to t. Projecting
out of Glue and applying the two inverse laws of translation extends
the decoder along each generator. At the point this proves π₁ ≅ G.
`complexGroupPath` gives the corresponding equality of groups and
`complexGroupBeta` computes transport on generators. The construction
retains the squares, so the computation of π₁ makes no claim about
higher homotopy groups.

## The classifying space of a group

The [torsor construction](../topology/torsor.jhp) gives the
Eilenberg–Mac Lane space **K(G, 1)**. A G-torsor is a set X with a
left action. X is merely inhabited and the orbit map g ↦ g · x is an
equivalence for every x. This means choosing any point identifies X
with G. The regular left action on G itself gives the base point.
See also [delooping by torsors](https://link.springer.com/article/10.1007/s40062-023-00330-5).

```jihoop check
import "@libmath/classifying.jhp" *

theorem loops(A: Type, G: Group(A)) -> GroupIso(KLoops(G), A, kGroup(G), G) {
    kPi1Iso(G)
}

theorem higher(A: Type, G: Group(A), n: Nat)
    -> IsContr(fst(iteratedLoops(K1(A, G), kBase(G), suc(suc(n))))) {
    kHigher(G, n)
}

theorem opposite : Path(Int, kRead(integerGroup, kBase(integerGroup),
    sym(kLoop(integerGroup, Above(suc(zero))))), Below(zero)) { refl }
```

`kFrame(G, T, x)` is the path from the regular torsor to T determined
by x. Transporting the unit along this path recovers x. The converse
follows by [path induction](hit.md#a-common-argument-for-covers) from
right translation by the unit. Thus `kFiber` identifies paths to T
with elements of T, and `pointedTorsorsContr` contracts the total space
of torsors with a chosen point. Mere inhabitation suffices to extend a
proof of a proposition from the regular torsor to every torsor by
`kConnected`.

The type `K1(A, G)` lives in `Type1` as it quantifies over small sets.
Its path spaces are sets by `kPaths`. Consequently the [loop group](../topology/delooping.jhp)
already gives π₁, and `kHigher` contracts all iterated loop spaces from
dimension two on, even before truncation. This works for nonabelian
groups too. Finally, `classifyComplex` sends the presentation complex
into K(G, 1). Pulling the underlying sets back along this map recovers
the regular cover at every point by `classifiedCover`.

## Rings and fields

A [ring](../algebra/ring.jhp) has an additive abelian group and a
multiplicative monoid on the same type. Both distributive laws are
included. `makeCommRing` uses commutativity of multiplication to derive
right distributivity from the left law. Multiplying on either side
gives an additive homomorphism, so the earlier results also prove that
multiplication preserves zero and negation.

[ringFromLaws](../algebra/commlaws.jhp) builds a commutative
ring from operations, a set proof, associativity, commutativity, left
identities, left additive inverses and left distributivity. For
[sections](../geometry/sectionring.jhp) it derives the remaining
laws and passes them to `ringFromEvidence`. [Localization](../algebra/localization.jhp)
already has the complete laws and uses `ringFromEvidence` directly.
[RingHom](../algebra/ringhom.jhp) allows different universes
for its two carriers. Its additive part is a `GroupHom`, so `mapZero`
and `mapNeg` follow from `homUnit` and `homInverse`.

A [field](../algebra/field.jhp) adds a proof that one differs from zero and
a witness for the reciprocal of each nonzero element.
`Nonzero(R, x)` takes a path from `x` to zero to a member of the empty
type. `fieldUnits(F)` proves that the subtype of nonzero elements is
an abelian group under multiplication.

```jihoop check
import "@libmath/algebra/f2.jhp" { F2, characteristicTwo, trueNonzero }
import "@libmath/algebra/field.jhp" { fieldRing, reciprocal }
import "@libmath/algebra/ring.jhp" { plus }

theorem oneOverOne : Path(Bool, reciprocal(F2, true, trueNonzero), true) { refl }

theorem double(x: Bool) -> Path(Bool, plus(fieldRing(F2), x, x), false) {
    characteristicTwo(x)
}
```

In [𝔽₂](../algebra/f2.jhp) zero is `false`, one is `true`, addition is XOR
and multiplication is AND. Passing `false` in place of `true` in
`oneOverOne` fails because `trueNonzero` proves the wrong proposition.

## Proving identities by reflection

For any commutative ring, [`ringProof`](../algebra/reflection.jhp)
proves identities such as $(a+b)(a-b)=a^2-b^2$. Give it the two
expressions and an assignment of values to variable indices.
`valueCons(a, fn _ => b)` assigns $a$ to index zero and $b$ to every
later index. The final `refl` checks a path between two lists computed
from the expressions. The conclusion is a path in the original ring.

```jihoop check
import "@libmath/algebra/reflection.jhp" *
import "@libmath/algebra/ring.jhp" { CommRing, plus, ringNeg, ringOne, times }
import "@libmath/data/nat.jhp" { suc, zero }

def x : RingExpr { rVar(zero) }
def y : RingExpr { rVar(suc(zero)) }
def z : RingExpr { rVar(suc(suc(zero))) }

theorem difference[A: Type](C: CommRing(A), a: A, b: A) ->
    Path(A, times(fst(C), plus(fst(C), a, b), plus(fst(C), a, ringNeg(fst(C), b))),
        plus(fst(C), times(fst(C), a, a), ringNeg(fst(C), times(fst(C), b, b)))) {
    ringProof(C, valueCons(a, fn _ => b), rMul(rAdd(x, y), rSub(x, y)),
        rSub(rMul(x, x), rMul(y, y)), refl)
}

theorem sameInverse[A: Type](C: CommRing(A), a: A, b: A, c: A,
    p: Path(A, times(fst(C), a, b), ringOne(fst(C))),
    q: Path(A, times(fst(C), b, c), ringOne(fst(C)))) -> Path(A, a, c) {
    let v = valueCons(a, valueCons(b, fn _ => c))
    let equations = rJoin(rScale(z, rMul(x, y), rOne), rScale(rNeg(x), rMul(y, z), rOne))
    ringProofUsing(C, v, x, z, equations, (p, q), refl)
}
```

The second proof uses the hypotheses $ab=1$ and $bc=1$.
`rScale` specifies each multiplier and equation. `rJoin` pairs the
premises in the same order as the proofs `(p, q)`. In this case
`ringProofUsing` checks $a-c=c(ab-1)-a(bc-1)$ and then cancels the
weighted terms using those proofs.

[The expansion](../algebra/ringnormal.jhp) represents each expression
as a positive sum minus a negative sum. A monomial lists variable
indices in descending order. This keeps the largest unary indices
near the head of the list and limits nesting in
[wide products](../tests/ring_wide.jhp). Repetitions record powers.
Repeated monomials record coefficients. For $P-N=Q-M$,
`RingCertificate` compares the lists for $P+M$ and $Q+N$.
The proof of `ringEvalBalance` justifies every step
using the ring laws. The checker needs no equality test on elements
and uses no fixed-width coefficients.

Use `rZero`, `rOne` and `rPow(e, n)` for constants and natural powers.
Expansion can grow exponentially in products of sums. Relations that
hold only in a particular ring need explicit premises, such as
$x+x=0$ in characteristic two. The [checked examples](../tests/ring_reflection.jhp)
also cover higher universes, substitutions and ring maps.
The [quadric example](affine.md#a-shear-preserving-a-quadric) uses these
certificates to construct a scheme automorphism.

### Letting the compiler construct the certificate

On a Jihoop build with `ring C`, add
`import "@libmath/algebra/ringsolver.jhp" { ringSolver }` to the previous
example. Replace the body of `difference` with `by { ring C }`. The
[adapter](../algebra/ringsolver.jhp) lets the compiler recognize the
operations of `C`, assign an index to each remaining expression and
apply `ringProof`. The kernel checks the resulting path against both
endpoints of the original goal.

For `sameInverse`, use
`by { ring C using [(c, p), (ringNeg(fst(C), a), q)] }`.
The coefficients $c$ and $-a$ witness the identity
$a-c=c(ab-1)-a(bc-1)$. A bare premise has coefficient one.
The adapter applies `ringProofUsing` to the actual proof terms.
With the import renamed to `S`, select it with `ring C via S`.

The [tactic examples](../tests/ring_tactic.jhp) also prove invariance of
the quadric using `ring shearRing(K)`. To run them in this checkout,
use `JIHOOP=/path/to/jihoop jbuild test ring-tactic`. The pinned
compiler checks the adapter and the explicit proofs above. It predates
this tactic syntax.

## Paths of commutative rings

A `RingObject.{u}` bundles a carrier in universe `u` with a commutative
ring with unit. [Ring univalence](../algebra/ringpath.jhp) gives an
equivalence between paths of these objects and invertible ring maps.
`pathRingEquiv` transports elements and proves preservation of addition,
multiplication and one. In the other direction `ringPath` uses `ua` on the
carrier. `ringExt` proves that the two binary operations determine the
whole structure, including zero, one and negation.

For $R=\mathbf{F}_2 \times \mathbf{F}_2$ there are exactly two loops.
An automorphism fixes zero and one. The image of $(1,0)$ must be one of
the two remaining elements. This also determines the image of $(0,1)$,
since $(0,1)=(1,0)+(1,1)$. The [classification](../algebra/f2automorphisms.jhp)
assigns `false` to the identity and `true` to exchanging the factors.

```jihoop check
import "@libmath/algebra/f2automorphisms.jhp" { twoRingLoops }
import "@libmath/algebra/f2pair.jhp" { F2Pair, idempotent, twoRingObject }
import "@libmath/algebra/ring.jhp" { RingObject }

def Loop : Type1 { Path(RingObject, twoRingObject, twoRingObject) }
def image(p: Loop) -> F2Pair { transport(path i => fst(p(i)), idempotent(false)) }

theorem fixed : Path(F2Pair, image(fst(twoRingLoops)(false)), (true, false)) { refl }
theorem swapped : Path(F2Pair, image(fst(twoRingLoops)(true)), (false, true)) { refl }

theorem classify(p: Loop) -> Path(Loop, fst(twoRingLoops)(snd(image(p))), p) {
    snd(snd(snd(twoRingLoops)))(p)
}
```

[The ring category](../category/univalentrings.jhp) is univalent by
`ringCategoryUnivalent`. The comparison `ringIsoComparison` turns the
two pointwise inverse laws into paths of whole ring homomorphisms.
`ringIsoAction` computes transport along the resulting categorical path.

## Tensor products of commutative algebras

For ring maps $R\to A$ and $R\to B$, [AlgebraTensor](../algebra/tensorring.jhp)
is obtained from $A$ by extending scalars from $R$ to $B$.
The [module of linear maps](../algebra/hommodule.jhp) lets us
[extend multiplication in both variables](../algebra/extendbilinear.jhp).
The equation $(1\otimes a)(1\otimes a')=1\otimes(aa')$ computes on
generators. Bilinearity then determines the product on the whole module.

Use `tensorRing`, `tensorLeft` and `tensorRight` for the ring and its
two structure maps. The scalar map sends $b$ to $b\otimes 1$ by
computation. When a proof needs all three projections, bind
`algebraTensor[R, A, B](K, C, D, h, k)` once as in `pureProduct` in the
[tests](../tests/tensorring.jhp). The [universal property](../algebra/generatedpushout.jhp)
in `tensorPushout` gives the map into any other commuting square,
both triangle laws and uniqueness. For arguments using only this
property, `ringTensors` supplies a [choice of tensor products](../algebra/pushout.jhp)
over a fixed base. No axiom of choice is needed.

The [examples](../tests/tensorring.jhp) include the two distinct points of
$\operatorname{Spec}(\mathbf F_2\times\mathbf F_2)$. Their fiber product
has the zero ring as its coordinate ring. Run `jbuild test imports/tensorring`.

## From loops to a bit

[parity.jhp](../algebra/parity.jhp) defines the homomorphism
`parityHom` from the integers to the additive group of 𝔽₂.
[loopparity.jhp](../topology/loopparity.jhp) composes it with
the winding number. The proof in the second projection holds for open
loops as well as the closed loops that compute by reflexivity.

```jihoop check
import "@libmath/algebra/f2.jhp" { xor2 }
import "@libmath/foundations/cubical.jhp" { concat, sym }
import "@libmath/topology/circle.jhp" { base, loop }
import "@libmath/topology/loopparity.jhp" { loopParity }
import "@libmath/topology/winding.jhp" { Loops }

def oddTurns(p: Loops) -> Bool { fst(loopParity)(p) }

theorem oddAppend(p: Loops, q: Loops)
    -> Path(Bool, oddTurns(concat(p, base, q)), xor2(oddTurns(p), oddTurns(q))) {
    snd(loopParity)(p, q)
}

theorem onceBack : Path(Bool, oddTurns(sym(loop)), true) { refl }
theorem twiceAround : Path(Bool, oddTurns(concat(loop, base, loop)), false) { refl }
```

[tests/algebra.jhp](../tests/algebra.jhp) wraps this computation in a
Boolean function callable at runtime. Inspect the result with
`jihoop emit-core tests/algebra.jhp`.

## Independent check

[CheckAlgebra.agda](../tests/CheckAlgebra.agda) transcribes the circle
group isomorphism and the two-element field. [CheckGroupPath.agda](../tests/CheckGroupPath.agda)
imports it and checks both round trips of group univalence and the
nonconstant sign loop. Run [`jbuild test agda`](tests.md#independent-mathematical-checks)
with Cubical Agda 2.8.0.

The manual translation checks the mathematical argument. The jihoop
checker and its normalization rules remain part of the trusted
implementation.
