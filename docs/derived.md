# Derived algebraic geometry

Start with a simplicial commutative ring S. Its ring of components
π₀(S) defines the ordinary scheme Spec(π₀(S)). Each higher group
πₙ(S) is a module over that same ring. The library constructs these
objects, the induced maps and a simplicial structure sheaf on the
ordinary scheme.

The classical scheme sees $\pi_0(S)$. Higher groups can distinguish
two presentations even when the classical schemes agree. Compare the
following examples.

| Presentation | π₀ | π₁ | πₙ for n ≥ 2 |
| --- | --- | --- | --- |
| [Square-zero extension](#a-module-in-degree-one) A ⊕ M[1] | A | M | 0 |
| [Self-intersection](#a-derived-self-intersection) over A[ε]/(ε²) | A | A | A |

Both examples work for any small commutative ring A. In the first,
M can be any small A-module. The identifications π₁ ≅ M in the first
row and πₙ ≅ A in the second preserve the A-module structure.

After [installing jihoop](https://jihoop-lang.github.io/jihoop/?lang=en#install), run these commands from the
repository root. Save each proof block in its own file and use
`jihoop check --offline FILE.jhp` to check it.

```sh
jihoop check --offline derived/core.jhp
jihoop check --offline derived/spec.jhp
jihoop run --offline examples/shift.jhp
jihoop run --offline examples/derived.jhp
```

For another use of dual numbers see [tangent vectors](differential.md)
and [de Rham cohomology](derham.md). There the exterior differential
raises the form degree. The Moore differential used here lowers the
chain degree. The two calculations answer different questions about
the same ring.

For a ring map $R\to A$, differentiating the standard polynomial
resolution gives the [cotangent complex](cotangent.md). For the
projection of the dual numbers onto $A$, its first homology is $A$
and its zeroth homology vanishes.
The [derived Hodge calculation](hodge.md) places the degree-one class
in a row with the exterior derivative and follows it through $E_2$ and $E_3$.

## Choose an import

Use the prefix `@libmath/derived/` for the files in this table.
[core.jhp](../derived/core.jhp) collects the algebra of
presentations, homotopy modules, weak equivalences and resolved tensors.
The older `@libmath/derived.jhp` includes the complete self-intersection
proof, the general component ring and the classical affine construction.

| File | Use it to |
| --- | --- |
| [maps.jhp](../derived/maps.jhp) | Form affine presentations and compose strict maps |
| [reflection.jhp](../derived/reflection.jhp) | Compute π₀ and map to a discrete ring |
| [pilinear.jhp](../derived/pilinear.jhp) | Use `piModule`, `mapPiLinear` and the homotopy functors |
| [comparison.jhp](../derived/comparison.jhp) | Prove weak equivalences and use two-out-of-three |
| [resolvedpi.jhp](../derived/resolvedpi.jhp) | Recover an ordinary tensor product from a resolved model |
| [classicaliso.jhp](../derived/classicaliso.jhp) | Identify the classical truncation with a given affine scheme |
| [affine.jhp](../derived/affine.jhp) | Apply the classical truncation functor to scheme morphisms |
| [principal.jhp](../derived/principal.jhp) | Invert a vertex and compute the resulting π₀ |
| [locpi.jhp](../derived/locpi.jhp) | Compare every homotopy module with localization at a vertex |
| [basiclocal.jhp](../derived/basiclocal.jhp) | Localize at a component without choosing a vertex |
| [basicpull.jhp](../derived/basicpull.jhp) | Pull simplicial sections along a map and restrict to a basic subopen |
| [weakopen.jhp](../derived/weakopen.jhp) | Preserve weak equivalences on inverse images |
| [vertexbasic.jhp](../derived/vertexbasic.jhp) | Compare a vertex localization with the component construction |
| [pisections.jhp](../derived/pisections.jhp) | Glue homotopy classes on arbitrary Zariski opens |
| [piopenchange.jhp](../derived/piopenchange.jhp) | Prove quasi-coherence using the actual maps on homotopy |
| [spec.jhp](../derived/spec.jhp) | Construct the structure sheaf on Spec(π₀) |
| [shiftaction.jhp](../derived/shiftaction.jhp) | Compute the π₀ action on π₁ of A ⊕ M[1] |
| [shiftlinear.jhp](../derived/shiftlinear.jhp) | Identify π₁ with the original module M |
| [shiftspec.jhp](../derived/shiftspec.jhp) | Realize A ⊕ M[1] on Spec(A) |
| [barlinear.jhp](../derived/barlinear.jhp) | Identify πₙ of the self-intersection with A as an A-module |

## Presentations and homotopy

An `AffinePresentation` is a pair of a family `X : Nat -> Type` and
a [simplicial ring](../derived/simplicial.jhp) `S` on X.
A morphism P → Q in `affinePresentationCategory` is a strict simplicial
ring map from the functions of Q to those of P. For an ordinary ring
C use `discreteAffine(C)`. A map from a constant ring into S is
determined by its map into X₀, as proved by `mapsFromConstant`.

[Moore normalization](#moore-normalization) computes homotopy by
quotienting cycles by boundaries. Use `piClass` for a representative,
`piRelate` to exhibit a bounding chain, `piRec` to define a function
out of the quotient and `piExt` to compare two such functions.
`mapPi` uses the actual induced map on these quotients.
`piFunctor(n)` preserves identity and composition in every degree.

The [ring π₀](../derived/pizero.jhp) has carrier
`SimplicialPi[X](S, zero)`. Multiplication computes on vertex classes.
`piZeroComponents` proves the coequalizer property for the two faces
X₁ ⇉ X₀. If a smaller ring C with a map X₀ → C already satisfies
`ComponentsRing`, use `componentsIdentify` to identify the quotient with
C. The proof needs no section of the map X₀ → C.

```jihoop check
import "@libmath/derived/core.jhp" {
    AffinePresentation, Module, Nat, SimplicialPi, SimplicialRing, piCarrier, piModule,
    piZeroObject, piZeroRing, suc, times, vertexClass, zero
}

theorem multiplyVertices[X: Nat -> Type](S: SimplicialRing(X), a: X(zero), b: X(zero))
    -> Path(SimplicialPi[X](S, zero),
        times(fst(piZeroRing[X](S)), vertexClass[X](S, a), vertexClass[X](S, b)),
        vertexClass[X](S, times(fst(fst(S)(zero)), a, b))) { refl }

def higherModule(P: AffinePresentation, n: Nat)
    -> Module(piCarrier(zero, P), piCarrier(suc(n), P), snd(piZeroObject(P))) {
    piModule[fst(P)](snd(P), suc(n))
}
```

A map from S to a constant ring factors uniquely through π₀(S).
[Vertex independence](../derived/discrete.jhp) proves this
for all simplex operators. The universal map is `truncationHom`.

```jihoop check
import "@libmath/algebra/ring.jhp" { CommRing }
import "@libmath/algebra/ringhom.jhp" { RingHom }
import "@libmath/data/nat.jhp" { Nat, zero }
import "@libmath/derived/discrete.jhp" { mapsToConstant }
import "@libmath/derived/pi.jhp" { SimplicialPi }
import "@libmath/derived/pizero.jhp" { piZeroComponents, piZeroRing, vertexHom }
import "@libmath/derived/simplicial.jhp" {
    SimplicialHom, SimplicialRing, constantFamily, constantRing
}

theorem discreteTarget[X: Nat -> Type, B: Type](S: SimplicialRing(X), D: CommRing(B))
    -> Equiv(RingHom(SimplicialPi[X](S, zero), B, piZeroRing[X](S), D),
        SimplicialHom[X, constantFamily(B)](S, constantRing(D))) {
    mapsToConstant[X, SimplicialPi[X](S, zero), B](S, piZeroRing[X](S),
        vertexHom[X](S), piZeroComponents[X](S), D)
}
```

The [module action](../derived/pimodule.jhp) multiplies an
n-cycle by the constant n-simplex of a vertex. To see why it depends
only on the vertex class, suppose b − a is the boundary of an edge z.
For a cycle x the [prism](../derived/prism.jhp) sums the n+1
products of a degeneracy of x and a copy of z, with alternating signs.
Adjacent faces cancel. Its last face is (b − a)x. Thus ax and bx give
the same class. `piActionZero` recovers multiplication in degree zero.
For a map f, `mapPiLinear` gives linearity after restricting scalars
along `mapPiZero`. Given a coefficient map A → X₀, `piOver` lets A
act through X₀ → π₀(S). A `PiModuleIso` compares this module with an
ordinary A-module. Its [forward and inverse maps](../algebra/moduleiso.jhp)
are both linear.

A [weak equivalence](../derived/weak.jhp) requires inverses
for the maps induced by f in **every** degree. The library proves
identity, composition and both cancellation laws. The condition
`DiscreteRing[X](S)` says that each positive homotopy group is contractible.
This condition is preserved in both directions by weak equivalences.
The [truncation criterion](../derived/comparison.jhp) identifies
it with the assertion that S → const π₀(S) is a weak equivalence.

```jihoop check
import "@libmath/data/nat.jhp" { Nat, zero }
import "@libmath/derived/comparison.jhp" { DiscreteRing, truncationCriterion }
import "@libmath/derived/pi.jhp" { SimplicialPi }
import "@libmath/derived/pimap.jhp" { WeakEquivalence }
import "@libmath/derived/pizero.jhp" { piZeroRing }
import "@libmath/derived/reflection.jhp" { truncationHom }
import "@libmath/derived/simplicial.jhp" { SimplicialRing, constantFamily, constantRing }

theorem discardHigher[X: Nat -> Type](S: SimplicialRing(X), d: DiscreteRing[X](S)) ->
    WeakEquivalence[X, constantFamily(SimplicialPi[X](S, zero))](
        S, constantRing(piZeroRing[X](S)), truncationHom[X](S)) {
    fst(truncationCriterion[X](S))(d)
}
```

For example, [augmentationWeak](../derived/resolutionmaps.jhp)
proves that the augmentation of the bar resolution is a weak equivalence. Base change
of the resolution along the residue map gives a map inducing an
isomorphism on π₀. At 𝔽₂, `pullResolutionNotWeak` uses π₁ to rule
out a weak equivalence for that map.

## A module in degree one

The [split extension](../algebra/trivialextension.jhp) uses

$$
(a,x)\cdot(b,y) = (ab,\,ay+bx).
$$

The product of two pure
module elements is zero. In [squareZeroShift](../derived/shift.jhp)
use the module of functions from the n+1 vertices to M, modulo constant
functions. Each representative vanishes at the last vertex. A simplex
operator pulls the function back and subtracts its new base value.

* `shiftComponents` identifies the component ring with A.
* [shiftHomotopy](../derived/shiftone.jhp) reads the free value
  of an edge and gives both inverse laws for π₁ ≅ M.
* [shiftModuleIso](../derived/shiftlinear.jhp) proves that this
  isomorphism respects scalars. The coefficient map sends a to (a,0).
* [shiftHigher](../derived/shiftnormal.jhp) shows that πₙ is
  contractible for n ≥ 2. The first two faces cover all the vertices
  and keep the basepoint, so normalized chains already vanish.
* [shiftMap](../derived/shiftmap.jhp) turns a linear map M → N
  into a simplicial ring map. Its induced map on π₁ computes to the
  original linear map by `shiftCoordinateBeta`.

```jihoop check
import "@libmath/algebra/module.jhp" { Module, scalar }
import "@libmath/algebra/ring.jhp" { CommRing }
import "@libmath/derived/shiftaction.jhp" { shiftScalar, shiftScalarBeta }

theorem actOnGenerator[A: Type, M: Type](C: CommRing(A), V: Module(A, M, C), a: A, x: M)
    -> Path(M, shiftScalar[A, M](C, V, a, x), scalar[A, M](C, V, a, x)) {
    shiftScalarBeta[A, M](C, V, a, x)
}
```

The [two-point example](../examples/shift.jhp) uses A = 𝔽₂ × 𝔽₂ and
M = 𝔽₂ via the first projection. It writes a class in π₁, multiplies
by a class in π₀ and reads the result in M. The two idempotents have
different effects on the generator.

```text
A = F2 x F2,  M = F2 via the first projection
A + M[1]    pi_0 = A,  pi_1 = M,  pi_n = 0 for n >= 2
e        e*[0]  e*[1]
(0,0)    0      0
(1,0)    0      1
(0,1)    0      0
(1,1)    0      1
```

Here is the corresponding simplicial sheaf on the
[two-point scheme](geometry.md).

```jihoop check
import "@libmath/algebra/f2.jhp" { f2CommRing }
import "@libmath/algebra/module.jhp" { Module, regularModule, restrictScalars }
import "@libmath/derived/realization.jhp" { SimplicialStructure }
import "@libmath/derived/shiftspec.jhp" { shiftedStructure }
import "@libmath/geometry/scheme.jhp" { affineScheme }
import "@libmath/geometry/twopoints.jhp" { F2Pair, coordinateHom, twoRing }

def onFirstPoint : Module(F2Pair, Bool, twoRing) {
    restrictScalars[F2Pair, Bool, Bool](twoRing, f2CommRing, coordinateHom(false), regularModule(f2CommRing))
}

def twoPointStructure : SimplicialStructure(affineScheme(twoRing)) {
    shiftedStructure[F2Pair, Bool](twoRing, onFirstPoint)
}
```

## Truncation and local rings

[Classical truncation](../derived/affine.jhp) sends P to
`classicalAffine(P)` and arrows to morphisms of schemes. The proof
uses the functor π₀ followed contravariantly by Spec.
`classicalWeakIso` constructs the inverse scheme morphism for any
weak equivalence. On constant rings, `discreteTruncation` recovers
the original affine scheme.

```jihoop check
import "@libmath/derived/affine.jhp" { classicalMap }
import "@libmath/derived/classical.jhp" { classicalAffine }
import "@libmath/derived/simplicial.jhp" { AffinePresentation, SimplicialHom }
import "@libmath/geometry/scheme.jhp" { SchemeMorphism }

def truncateMap(P: AffinePresentation, Q: AffinePresentation,
    f: SimplicialHom[fst(Q), fst(P)](snd(Q), snd(P)))
    -> SchemeMorphism(classicalAffine(P), classicalAffine(Q)) {
    classicalMap(P, Q, f)
}
```

If you already know a smaller presentation of π₀, use
[`affineWithComponents`](../derived/classicaliso.jhp).
Its first projection is the given presentation. The second is the
scheme isomorphism from the specified scheme to the classical
truncation of the presentation. The checker treats this isomorphism
as opaque. The first projection still computes, even when you
specialize the coefficient ring.

```jihoop check
import "@libmath/algebra/f2.jhp" { f2CommRing }
import "@libmath/algebra/module.jhp" { Module, regularModule, restrictScalars }
import "@libmath/algebra/ring.jhp" { CommRing }
import "@libmath/data/nat.jhp" { zero }
import "@libmath/derived/classicaliso.jhp" { AffineWithTruncation, affineWithComponents }
import "@libmath/derived/shift.jhp" {
    ShiftRing, shiftComponents, shiftProjection, shiftedAffine, squareZeroShift
}
import "@libmath/derived/simplicial.jhp" { AffinePresentation }
import "@libmath/geometry/scheme.jhp" { affineScheme }
import "@libmath/geometry/twopoints.jhp" { F2Pair, coordinateHom, twoRing }

def shiftedModel[A: Type, M: Type](C: CommRing(A), V: Module(A, M, C)) ->
    AffineWithTruncation(affineScheme(C)) {
    affineWithComponents[ShiftRing(A, M, fst(V)), A](squareZeroShift[A, M](C, V), C,
        fst(shiftProjection[A, M](C, V))(zero), shiftComponents[A, M](C, V))
}

def firstFiber : Module(F2Pair, Bool, twoRing) {
    restrictScalars[F2Pair, Bool, Bool](twoRing, f2CommRing, coordinateHom(false), regularModule(f2CommRing))
}

def withTwoPoints : AffineWithTruncation(affineScheme(twoRing)) {
    shiftedModel[F2Pair, Bool](twoRing, firstFiber)
}

theorem samePresentation : Path(AffinePresentation, fst(withTwoPoints),
    shiftedAffine[F2Pair, Bool](twoRing, firstFiber)) { refl }
```

For a basic open D(f), choose a vertex a representing f. The
[principal localization](../derived/principal.jhp)
inverts the constant simplex of a in each degree. `principalComponents`
computes π₀ as A[1/h(a)] for any component presentation h : X₀ → A.
A strict map factors through the localization as soon as it sends a
to a unit in degree zero.

```jihoop check
import "@libmath/algebra/localring.jhp" { IsUnit }
import "@libmath/data/nat.jhp" { Nat, zero }
import "@libmath/derived/locuniversal.jhp" { liftSimplicial }
import "@libmath/derived/principal.jhp" { invertsVertex, principalAffine, principalDen }
import "@libmath/derived/simplicial.jhp" { SimplicialHom, SimplicialRing }

def factorOnOpen[X: Nat -> Type, Y: Nat -> Type](S: SimplicialRing(X), a: X(zero),
    T: SimplicialRing(Y), f: SimplicialHom[X, Y](S, T),
    u: IsUnit(fst(T)(zero), fst(fst(f)(zero))(a)))
    -> SimplicialHom[fst(principalAffine[X](S, a)), Y](snd(principalAffine[X](S, a)), T) {
    liftSimplicial[X, Y](S, principalDen[X](S, a), T, f, invertsVertex[X, Y](S, a, T, f, u))
}
```

More generally, [SimplicialDen](../derived/localization.jhp)
specifies a multiplicative set in each degree preserved by all
operators. `liftSimplicialBeta` proves the factorization and
`localDiagramExt` its uniqueness. [localizedComponents](../derived/loccomponents.jhp)
also requires that the degree-zero denominators map into the target
denominators and cover every one of them up to mere existence.

For p in Spec(A), [simplicialStalk](../derived/stalks.jhp)
pulls its prime filter back along an augmentation S → const A.
The resulting rings are local in every degree. For the canonical
augmentation with A = π₀(S), their ring of components is the ordinary
local ring Aₚ. [derivedSpec](../derived/spec.jhp) assembles
these stalks into a simplicial sheaf. In degree n use the inverse
image of the ordinary structure sheaf on Spec(Xₙ). An operator h
takes a local fraction b/s to h(b)/h(s).

```jihoop check
import "@libmath/derived/classical.jhp" { classicalAffine }
import "@libmath/derived/sections.jhp" { sectionFamily, simplicialSections }
import "@libmath/derived/simplicial.jhp" { AffinePresentation, SimplicialRing }
import "@libmath/derived/spec.jhp" { derivedSpec }
import "@libmath/geometry/scheme.jhp" { schemeSpace }
import "@libmath/geometry/space.jhp" { Open }

def sectionsOf(P: AffinePresentation, U: Open(schemeSpace(classicalAffine(P))))
    -> SimplicialRing.{1}(sectionFamily(schemeSpace(classicalAffine(P)), fst(derivedSpec(P)), U)) {
    simplicialSections(schemeSpace(classicalAffine(P)), fst(derivedSpec(P)), U)
}
```

The type `SimplicialStructure(X)` records a simplicial sheaf whose
component stalks agree with the ordinary structure sheaf of X.
`discreteStructure` supplies the constant example on any scheme.
Higher quasi-coherence, as in the [definition of a derived scheme](https://www.math.univ-toulouse.fr/~btoen/dagems.pdf#page=19),
is outside the scope of this record. The library works with strict
presentations. It does not construct the category localized at weak
equivalences or prove general descent for derived schemes.

### Multiplying a cycle by a simplex

For any $b\in S_n$, let $\tau_n(b)$ be the class of its low vertex.
The [component map](../derived/simplexclass.jhp) commutes with every
simplicial operator. For a Moore cycle $x$, the product $bx$ is a cycle
and [simplexAction](../derived/simplexaction.jhp) proves
$[bx]=\tau_n(b)\cdot[x]$. In particular a denominator can vary across
the simplex.

The proof [takes the minimum](../derived/clamp.jhp) of each cut of a
simplex operator and a parameter $u$. As $u$ runs from
the least to the greatest cut, this joins the constant low vertex to
the original simplex. Multiplication by the corresponding degeneracies
of $x$ gives a [normalized prism](../derived/scalarboundary.jhp) whose
last face is $bx$ minus the constant vertex times $x$.

In $A\oplus M[1]$ any edge with scalar component $a$ acts on $\pi_1=M$
by $x\mapsto ax$. For $a=1$ the [unit edge test](../tests/simplexaction.jhp)
leaves the module coordinate arbitrary. Run `jihoop test imports/simplexaction`.

### Localizing every homotopy module

In a simplicial commutative ring $S$, choose any vertex $a$.
Inverting the constant simplices of $a$ degreewise gives $T$. For every
$n$, including zero, [piLocalization](../derived/locpi.jhp) gives the
following isomorphism of $\pi_0(S)[1/[a]]$-modules.

$$
\pi_0(S)[1/[a]]\otimes_{\pi_0(S)}\pi_n(S)\;\cong\;\pi_n(T).
$$

The second projection of `piLocalizationWithLaw` proves that the image
of $1\otimes x$ is the class induced by localization. The isomorphism
also works for another simplicial map with the same degreewise fraction
properties and an invertible image of $a$ in degree zero. For the
standard construction, [locprincipal.jhp](../derived/locprincipal.jhp)
supplies both proofs.

To lift a cycle, first clear its denominator. Each face of the numerator
vanishes after multiplying by a power. [A finite bound](../data/slotbound.jhp)
gives one exponent for all the faces, without choosing representatives
of every class. Conversely, if two classes agree locally, lift a
bounding chain and clear the equation on its last face. The resulting
power equalizes the original classes. Apply the
[module criterion](geometry.md#localizing-a-module) to finish.

Run `jihoop check --offline derived/locpi.jhp` for the general theorem
and `jihoop test imports/locpi` for the [specialization](../tests/locpi.jhp).
The latter uses a combined budget of 32 million with the default
per-declaration limit.

### Varying the denominators

Let $D_n\subseteq S_n$ be multiplicative sets stable under every simplex
operator. Put $T_n=S_n[D_n^{-1}]$ and let $i$ be the canonical map.
Write the image of $D_0$ in $A=\pi_0(S)$ as $U$. One may also supply
[a presentation of this image](../derived/componentden.jhp).
For any $n$, [localizedPiFractions](../derived/localizedpi.jhp) proves

* each $u\in U$ maps to a unit in $\pi_0(T)$,
* each $y\in\pi_n(T)$ satisfies $i(u)y=i(x)$ for some $u\in U$ and $x\in\pi_n(S)$,
* if $i(x)=i(x')$ then $ux=ux'$ for some $u\in U$.

Existence here is propositionally truncated. Each face of a numerator
can require a different denominator. The
[degeneracy sections](../derived/facesection.jhp) lift them to a common
degree. Their product [clears the faces](../derived/denfaces.jhp).
For a bounding chain the [last face](../derived/denboundary.jhp) of the
denominator enters the boundary equation. Multiplication by one more
degeneracy clears that equation while preserving normalization.

Run `jihoop test imports/piden` for [the general image and the simplicial
stalk](../tests/piden.jhp) at any given prime filter of the component ring.

The three tests form a `PiDenFractions` witness. With this witness,
[piDenRingEquiv](../derived/pidenring.jhp) and
[piDenComparison](../derived/pideniso.jhp) give the isomorphisms

$$
A[U^{-1}]\cong\pi_0(T),\qquad
A[U^{-1}]\otimes_A\pi_n(S)\cong\pi_n(T).
$$

The module on the right uses the first isomorphism for its scalar action.
`piDenRingAt` computes the image of $a/1$. The second projection of
`piDenComparison` sends $1\otimes x$ to $\pi_n(i)(x)$.
[piDenBaseChange](../derived/pidenextension.jhp) states the universal
property over $\pi_0(T)$ itself. Taking $U$ to be the prime filter of
a point $p$ gives the homotopy of [the simplicial stalk](../derived/stalkpi.jhp)
there.

Run `jihoop test imports/pideniso imports/pistalkiso` for the
[comparison](../tests/pideniso.jhp) and its [stalk instance](../tests/pistalkiso.jhp).

### A simplicial ring on every basic open

Write $A=\pi_0(S)$. A component $f\in A$ specifies a basic open without
a choice of vertex. In degree $m$, [openDen](../derived/openden.jhp)
uses the multiplicative set
$$
  U_{f,m}=\{b\in S_m\mid D(f)\subseteq D(\tau_m b)\}.
$$
Here $\tau_m$ sends a simplex to its component. This is the
[preimage](../derived/preimageden.jhp) of the
[saturation of the powers of $f$](../constructive/saturation.jhp).
Membership of $b$ gives a truncated witness that some $f^k$ is a
multiple of $\tau_m b$. It requires neither a chosen exponent nor a prime ideal.

[basicSimplicial](../derived/basiclocal.jhp) localizes at these sets.
Each simplex operator acts on a fraction by acting on its two entries.
For $D(g)\subseteq D(f)$ we have $U_{f,m}\subseteq U_{g,m}$, so
[basicRestrict](../derived/basicrestriction.jhp) is a strict simplicial
ring map. It [commutes with the maps from $S$](../derived/basictriangle.jhp)
and satisfies [identity and composition](../derived/basiclaws.jhp).
The inclusion need only hold in $A$. The construction does not assume
that an arbitrary lift of a component unit is a unit in $S_0$.

[basicPiFractions](../derived/basicfractions.jhp) proves inversion,
clearing and equality detection on homotopy groups. The
[checked example](../tests/basicsections.jhp) changes the equation of
an open in both directions and computes an operator on a fraction by
reflexivity. Run `jihoop test imports/basicsections`.

### Restricting homotopy modules

For every $f\in\pi_0(S)$, sections on $D(f)$ can be described using the
[tensor presentation](geometry.md#restriction-between-presentations)
of $\pi_n(S)$. This defines restriction maps without
choosing representatives of all components. Given a vertex $a$
and a degreewise localization $S\to T$ as above,
[piChart](../derived/locchart.jhp) takes the sections on $D([a])$ to be $\pi_n(T)$ itself.
Its comparison with the tensor presentation is natural under restriction.

In the **vertex ring** $S_0$, suppose $D(b)\subseteq D(a)$. Then
[vertexRestrict](../derived/locrestrict.jhp) constructs a strict
simplicial map $S[1/a]\to S[1/b]$ and proves the identity and composition
laws. The inclusion [passes to components](../derived/vertexopen.jhp).
For an inclusion known only in $\pi_0(S)$, a unit in the component ring
need not lift to a strict unit. The module restriction still exists.

[piArrowUnique](../derived/piarrow.jhp) uses only the images of the
original classes and the $\pi_0(S)$-action. Together with `piTriangle`
it identifies the module restriction with the map on homotopy groups
induced by *any* strict map over $S$ between these localizations.
[The joint check](../tests/pichart.jhp) also instantiates both canonical
localizations and their strict restriction. Run `jihoop test imports/pichart`
with the registered combined budget of 48 million.

The [sheaf condition on the basis](geometry.md#the-sheaf-condition-on-the-basis)
now applies for every $n$ with $M=\pi_n(S)$. The [checked client](../tests/pisheaf.jhp)
uses `tensorSheaf` at `piModule` to construct this quasi-coherent sheaf.
Together with `piChart` this describes the values at all specified
principal localizations. Run `jihoop test imports/pisheaf`. Descent for
the entire simplicial ring requires further homotopy coherence.

Suppose localizations $S\to T_i$ are given and the $D([a_i])$ form
a cover. From matching $y_i\in\pi_n(T_i)$, `recoverPi` in the same client
recovers a unique $x\in\pi_n(S)$. Its conclusion uses the original
maps on homotopy groups. The overlap comparisons take place in
the tensor charts at $[a_i][a_j]$.

### The homotopy sheaves on the Zariski frame

Let $T_f$ denote `basicSimplicial(S,f)` and set $B_f=\pi_0(T_f)$. The map
$A\to B_f$ exhibits $B_f$ as $A[1/f]$. The
[ring comparison](../derived/piopenring.jhp) sends $a/1$ to the
image of $a$. For every $D(g)\subseteq D(f)$ its
[naturality](../derived/piopennatural.jhp) identifies $\pi_0$ of the
simplicial restriction with the usual restriction of functions.

For each $n$, assign to $D(f)$ the module $\pi_n(T_f)$. Each simplicial
restriction $r$ induces the map $\pi_n(r)$. The
[basis sheaf theorem](../derived/piopensheaf.jhp) gives unique gluing
for every small basic cover. On an arbitrary open $U$,
[piSections](../derived/pisections.jhp) takes compatible values on
all $D(f)\subseteq U$. The result is a sheaf by `piOpenSheaf`.
Evaluation on $D(f)$ recovers $\pi_n(T_f)$ by `piBasicSections`.

Quasi-coherence can be checked with these very maps. For every
$D(g)\subseteq D(f)$, [piOpenBaseChange](../derived/piopenchange.jhp)
and [piExtensionIso](../derived/pibaseiso.jhp) give
$$
 B_g\otimes_{B_f}\pi_n(T_f)\;\cong\;\pi_n(T_g),
 \qquad 1\otimes x\longmapsto\pi_n(r)(x).
$$
Indeed both maps from $S$ induce scalar extensions.
[Cancelling the first extension](../derived/pirestriction.jhp) in
the commutative triangle proves the assertion. Under the ring
comparisons, [piChartRestriction](../derived/pichartrestriction.jhp)
identifies these maps with the restrictions of the
[associated module](geometry.md#restriction-between-presentations)
of $\pi_n(S)$. This is a sheaf statement for each homotopy module.
It leaves homotopy coherent descent of the whole simplicial ring open.

Check the [canonical sheaf](../tests/pibasis.jhp), the
[tensor isomorphism](../tests/piquasicoherent.jhp) and the
[equality of sections and scalar actions](../tests/piopennatural.jhp)
with `jihoop test imports/pibasis imports/piquasicoherent imports/piopennatural`.

### Pullback and weak equivalences

Let $h:S\to T$ be a simplicial ring map. Take $f\in\pi_0(S)$ and
$g\in\pi_0(T)$ with $D(g)\subseteq D(\pi_0(h)(f))$.
[Basic pullback](../derived/basicpull.jhp) gives a simplicial ring map
between the corresponding localizations. Its square with the two
localization maps commutes. Over the identity it agrees with
[restriction](../derived/pullidentity.jhp). For two successive maps,
[overCompose](../derived/overlaws.jhp) constructs the required inclusion
and [basicPullCompose](../derived/pullcomposition.jhp) proves equality
of the composite with the direct pullback.

Take the full inverse image, so $g=\pi_0(h)(f)$. If $\pi_n(h)$ is an
equivalence then the localized map is an equivalence in degree $n$.
The [proof](../derived/weakpower.jhp) compares fractions across the
commuting square, allowing the scalar ring to change. Applied in every
degree, this shows that [weak equivalences](../derived/weakopen.jhp)
are preserved. For a smaller subopen the map may further localize
the target, so the same conclusion need not hold.

Check the [pullback laws](../tests/basicpull.jhp) and the
[weak equivalence on the actual localizations](../tests/weakopen.jhp)
with `jihoop test imports/basicpull imports/weakopen`.

### Comparing the two localizations

Choose a vertex $a\in S_0$ and put $f=[a]$. In degree zero the image of
$a$ in the component construction is a unit since $D(f)\subseteq D([a])$.
Thus the [universal property at a vertex](../derived/vertexlocal.jhp)
gives a [comparison](../derived/vertexbasic.jhp) from the localization
at powers of the constant simplices of $a$ to the one defined by
$U_{f,m}$. The comparison commutes with the two maps from $S$.

Each construction inverts $f$ on components and satisfies the same
clearing and equality tests on every homotopy group. Applying
[weakPowerTriangle](../derived/weaktriangle.jhp) proves that the comparison
is a weak equivalence. This also covers $f=0$. For an inclusion already
valid in $S_0$, the two restriction maps commute with the comparisons
by [uniqueness out of a localization](../derived/localsquare.jhp).

Check the [equivalence](../tests/weakvertex.jhp) and its
[naturality](../tests/vertexnatural.jhp) with
`jihoop test imports/weakvertex imports/vertexnatural`.

## Resolved tensor products

For the functorial construction on arbitrary algebras see
[simplicial polynomial algebras](resolution.md).

For R → A and R → B, [ResolvedTensor](../derived/resolved.jhp)
records a specified, degreewise finite free R-module resolution
P → A with a simplicial R-algebra structure, together with the
strict pushout T of P ← R → B. Use `standardBasis` for a sequence
of ranks, or `FiniteBasis` for named indices with finite enumerations.
The [bar indices](../derived/ranks.jhp) have rank 2ⁿ.

[resolvedPiZero](../derived/resolvedpi.jhp) exhibits π₀(T)
as the ordinary tensor product A ⊗_R B. It provides both ring maps,
the commuting square and a unique factorization into any commutative
ring. The proof tests the pushout against constant rings.
[The unit example](../derived/unit.jhp) uses P = const R
with rank one in every degree.

```jihoop check
import "@libmath/algebra/pushout.jhp" { RingTensor }
import "@libmath/algebra/ring.jhp" { CommRing }
import "@libmath/algebra/ringhom.jhp" { RingHom, idRingHom }
import "@libmath/data/nat.jhp" { zero }
import "@libmath/derived/pi.jhp" { SimplicialPi }
import "@libmath/derived/pizero.jhp" { piZeroRing }
import "@libmath/derived/resolvedpi.jhp" { resolvedPiZero }
import "@libmath/derived/simplicial.jhp" { constantFamily, constantRing }
import "@libmath/derived/unit.jhp" { tensorUnit, unitBasis }

theorem ordinaryUnit[R: Type, B: Type](C: CommRing(R), D: CommRing(B), k: RingHom(R, B, C, D))
    -> RingTensor[R, R, B, SimplicialPi[constantFamily(B)](constantRing(D), zero)](
        C, C, D, piZeroRing[constantFamily(B)](constantRing(D)), idRingHom(C), k) {
    resolvedPiZero[R, R, B, constantFamily(B)](C, C, D, idRingHom(C), k, constantRing(D), unitBasis,
        tensorUnit[R, B](C, D, k))
}
```

For R = A[ε]/(ε²), the [dual-number model](../derived/model.jhp)
accepts any right leg h : R → B. The endpoint in `dualBaseChange` is
h(ε). The normalized differential is multiplication by this endpoint,
which can be nonzero. Taking B = R with h the identity recovers the
resolution. Taking B = A with h the residue map gives the following
example.

## A derived self-intersection

Let $k=\mathbb F_2$ and $R=k[\varepsilon]/(\varepsilon^2)$.
The map $R\to k$ sends $\varepsilon$ to zero. On
schemes this gives [a point in the dual numbers](geometry.md#a-point-with-a-nonzero-nilpotent).
Intersect the point with itself over Spec(R).

* The ordinary pullback is Spec(k).
* The derived pullback has a simplicial ring of functions B. Its ring
  of components is k, and πₙ(B) is isomorphic to k as a k-module
  for **every** natural number n, including zero.

In terms of rings of functions, the difference is

$$
\begin{aligned}
k\otimes_R k &\cong k,\\
\pi_n\!\left(k\otimes_R^{\mathbb L} k\right) &\cong k \qquad (n \ge 0).
\end{aligned}
$$

[Run the computation](https://jihoop-lang.github.io/libmath/?lang=en&example=derived#playground)
or check the complete example from the repository root.

```sh
jihoop check --offline derived.jhp
jihoop run --offline examples/derived.jhp
```

```text
F2 tensor^L_R F2,  R = F2[e]/(e^2)
n   d_(n+1)(1)    over F2     [0]  [1]
0   e             0           0    1
1   e             0           0    1
2   e             0           0    1
```

The [example](../examples/derived.jhp) reads the incoming differential
on the generator in degree n+1 before and after base change. The last
two columns send each coefficient through the quotient in degree n
and read it back. The table samples three degrees. The following
[theorem](../derived/point.jhp) takes n as an argument.

```jihoop check
import "@libmath/algebra/f2.jhp" { f2Add }
import "@libmath/algebra/hom.jhp" { GroupIso }
import "@libmath/data/nat.jhp" { Nat }
import "@libmath/derived/pi.jhp" { simplicialPiGroup }
import "@libmath/derived/point.jhp" { PointPi, pointClass, pointDistinct, pointHomotopy }
import "@libmath/derived/truncation.jhp" { derivedPoint }
import "@libmath/foundations/empty.jhp" { Empty }

theorem allDegrees(n: Nat)
    -> GroupIso(PointPi(n), Bool, simplicialPiGroup[fst(derivedPoint)](snd(derivedPoint), n), fst(f2Add)) {
    pointHomotopy(n)
}

theorem oneSurvives(n: Nat) -> Path(PointPi(n), pointClass(n, true), pointClass(n, false)) -> Empty {
    pointDistinct(n)
}
```

The coefficients in degree zero act by ordinary multiplication on
the top coefficient in each degree. The [linear isomorphism](../derived/barlinear.jhp)
uses the same quotient and coordinate maps as `barHomotopy`.

```jihoop check
import "@libmath/algebra/f2.jhp" { f2CommRing }
import "@libmath/algebra/module.jhp" { regularModule }
import "@libmath/algebra/ringhom.jhp" { idRingHom }
import "@libmath/data/nat.jhp" { Nat }
import "@libmath/derived/bar.jhp" { simplicialBar }
import "@libmath/derived/barlinear.jhp" { barModuleIso }
import "@libmath/derived/operators.jhp" { zeroRoot }
import "@libmath/derived/pimodule.jhp" { PiModuleIso }
import "@libmath/derived/power.jhp" { Bar }

theorem regularInEveryDegree(n: Nat) ->
    PiModuleIso[Bool, Bar(Bool), Bool](f2CommRing, simplicialBar(f2CommRing, zeroRoot(f2CommRing)),
        idRingHom(f2CommRing), n, regularModule(f2CommRing)) {
    barModuleIso(f2CommRing, n)
}
```

### The simplicial ring

The construction works over any small commutative ring A. Write
R = A[ε]/(ε²). The [dual extension](../algebra/dualextension.jhp)
represents a + bε by a pair. Iterating it gives two rings in each degree.

| Ring | Degree n | Last variable at the last face |
| --- | --- | --- |
| Resolution P | R[t₁,…,tₙ]/(t₁²,…,tₙ²) | ε |
| Base change B | A[t₁,…,tₙ]/(t₁²,…,tₙ²) | 0 |

An n-simplex has n internal cuts and two endpoints. A monotone map
of vertices acts on cuts by inverse image. The
[interval description of Δᵒᵖ](https://www.math.uchicago.edu/~may/IMA/Incoming/Joyal/1NoteJan2007.pdf#page=89)
gives [the indexing category](../derived/simplex.jhp).
[Substitution](../derived/operators.jhp) sends an internal cut
to a variable, the low endpoint to zero and the high endpoint to
the value in the table. The first face sets t₁ to zero, inner faces
identify adjacent variables and degeneracies insert a gap. Identity
and composition hold for all operators.

[SimplicialRing](../derived/simplicial.jhp) fixes a family of
carriers `X`. It stores a commutative ring in every degree and a
`FunctorOn` from `simplexOpposite` to [ringCategory](../category/ringcategory.jhp).
Use `simplicialFunctor` to get the full functor. Its arrow map is `act`.
`actId` and `actCompose` evaluate the two functor laws at an element.
A `SimplicialHom` is a natural transformation of these functors.

For example, write an element of B₂ as a + bt₂ + ct₁ + dt₁t₂.
Its three faces are a + bt, a + (b+c)t and a + ct. The first two
vanish precisely when a, b and c vanish. The last face then kills
the remaining term dt₁t₂.

### Moore normalization

In degree n, intersect the kernels of d₀ through dₙ₋₁. In degree zero
take the whole additive group. The [Moore differential](../derived/moore.jhp)
is the last face. Its square vanishes by the simplicial identities.

$$
N_n(B)=\bigcap_{0\le i<n}\ker(d_i),\qquad
\partial_n=d_n|_{N_n(B)}\quad(n\ge 1).
$$

The [usual sign convention](https://stacks.math.columbia.edu/tag/0194)
multiplies this face by (−1)ⁿ. This leaves kernels and images unchanged
and agrees with our formula in characteristic two.

[Normal form](../derived/normal.jhp) follows by induction. In a
pair (x,y) the first face kills exactly those pairs with x = 0.
On (0,y) the remaining kernel conditions reduce to those on y.
The normalized group therefore has one basis element t₁⋯tₙ in
each degree, with the empty product in degree zero.
[The last face](../derived/differential.jhp) acts on its
coefficient by multiplication by the high endpoint.

1. On P the differential sends (a,b) to (0,a). Every cycle (0,b)
   lifts to (b,0), also at the kernel of the augmentation R → A.
   This proves [exactness](../derived/resolution.jhp).
2. Tensoring with A over R gives zero differentials.
   [The tensor calculation](../derived/tensor.jhp) checks the
   universal property for balanced maps on the free rank-one modules
   and the action of the differential on pure tensors.
3. [Homology](../derived/homology.jhp) is the group of cycles
   modulo the image of the incoming map. The image uses propositional
   truncation. [The isomorphism](../derived/groups.jhp) reads the
   top coefficient and proves both inverse laws and additivity on
   this quotient.

### What the model certifies

```jihoop check
import "@libmath/derived.jhp" {
    DualF2, ResolvedSquare, derivedPoint, dualResidue, dualRing, f2CommRing, pointModel
}

theorem resolved : ResolvedSquare[DualF2, Bool, fst(derivedPoint)](
    dualRing, f2CommRing, dualResidue, snd(derivedPoint)) {
    pointModel
}
```

[ResolvedSquare](../derived/model.jhp) packages an augmented
simplicial R-algebra P → A with explicit [free module coordinates](../derived/free.jhp)
indexed by n bits in degree n. The [augmentation](../derived/augmentation.jhp)
induces the ring coequalizer of the two faces in degree one
and an isomorphism on the degree-zero homology quotient.
[All higher groups of P](../derived/exact.jhp) are contractible.
The same residue map R → A is used to form the
[pushout](../derived/pushout.jhp) P ⊗_R A. Its universal property
quantifies over arbitrary simplicial commutative rings.

The interpretation as a derived affine fiber product uses the standard
[derived tensor product description](https://arxiv.org/pdf/1401.1044#page=33).
For ordinary rings the homotopy groups are Tor, computed by
[tensoring a free resolution](https://stacks.math.columbia.edu/tag/00LY).

### Comparison with a cofibrant resolution

The proof checks the particular resolution and its strict pushout.
Here is the external comparison argument. The free ranks concern
**modules**. The rings in the table have square-zero relations.

* The augmentation P → A is surjective in every degree by the scalar
  section. It induces the required isomorphisms on homotopy groups.
  Hence it is a trivial fibration. A cofibrant replacement Q → A
  lifts to a map Q → P over A. Each Qₙ is a retract of a polynomial
  R-algebra and is projective as an R-module. See Mathew on
  [simplicial commutative rings, pp. 3–7](https://math.uchicago.edu/~amathew/SCR.pdf#page=3).
* Normalization is a [natural direct summand](https://stacks.math.columbia.edu/tag/0194)
  in each degree. The normalized map compares two projective
  resolutions of A. By the [comparison theorem](https://stacks.math.columbia.edu/tag/0643)
  it is a chain homotopy equivalence.
* Tensoring over R with A preserves this homotopy equivalence.
  It also commutes with the split normalization. Thus Q ⊗_R A and
  P ⊗_R A are weakly equivalent as simplicial rings.

The general comparison with a cofibrant replacement remains external
to the checked proof.

### The structure sheaf at the point

[The main theorem](../derived.jhp) `derivedSelfIntersection`
constructs a simplicial commutative ring sheaf on the space Spec(𝔽₂).
In each degree it uses the [locally constant sheaf](../derived/sheaf.jhp)
with stalk Bₙ. Every simplex operator acts by unital ring maps on
sections and commutes with restriction.

[simplicialSections](../derived/sections.jhp) assembles those
maps on each open into a `SimplicialRing.{1}`. Its elements are sections
in `Type1`. The same definition at level zero describes the stalks.
Restriction between opens gives a natural transformation, so it
commutes with every face and degeneracy.

```jihoop check
import "@libmath/derived/sections.jhp" { sectionFamily, simplicialRestriction, simplicialSections }
import "@libmath/derived/sheaf.jhp" { SimplicialSheaf }
import "@libmath/derived/simplicial.jhp" { SimplicialHom }
import "@libmath/geometry/space.jhp" { Open, Space, SubOpen }

def restrictDiagram(T: Space, W: SimplicialSheaf(T), U: Open(T), V: Open(T), v: SubOpen(T, V, U))
    -> SimplicialHom.{1}[sectionFamily(T, W, U), sectionFamily(T, W, V)](
        simplicialSections(T, W, U), simplicialSections(T, W, V)) {
    simplicialRestriction(T, W, U, V, v)
}
```

[Evaluation at the unique point](../derived/structure.jhp)
identifies the global sections in each degree with Bₙ, compatibly
with all operators. The map in degree zero sends b to b/1. It takes
regular sections to regular sections and exhibits each stalk of
the ordinary structure sheaf as the ring of components. The same
theorem identifies the simplicial stalk as a resolved tensor square
and computes all its additive homotopy groups.

### Ordinary truncation of the point

```jihoop check
import "@libmath/derived/ordinary.jhp" { ordinaryPoint, singlePoint }
import "@libmath/geometry/space.jhp" { Points }

theorem onePoint : Sigma(p: Points(fst(fst(ordinaryPoint))),
    (q: Points(fst(fst(ordinaryPoint)))) -> Path(Points(fst(fst(ordinaryPoint))), p, q)) {
    singlePoint
}
```

[The ring of components](../derived/truncation.jhp) of B is A
by the coequalizer property. At 𝔽₂ the map on vertices agrees
with the homology calculation by `pointPiZero`. The theorem
`pointTruncation` uses the actual structure sheaf of `ordinaryPoint`.
[The ordinary self-intersection](../derived/ordinary.jhp) has
the universal property of the scheme pullback with both projections
the identity. Maps into Spec(𝔽₂) agree on every stalk because they
agree on 0 and 1. The theorem `pointNotDiscrete` rules out an
equivalence with the positive homotopy of any constant ring.

## Checking and computation

Use `@libmath/derived.jhp` for the whole self-intersection proof.
For smaller imports,
`@libmath/derived/model.jhp` gives the resolution and pushout,
`@libmath/derived/point.jhp` the homotopy groups, and
`@libmath/derived/ordinary.jhp` the scheme comparison.
Each of the imports above fits the [default checker limits](https://jihoop-lang.github.io/jihoop/docs/compiler/)
on its own. Combining large examples may require a higher total limit.
See [the import guide](math.md#find-a-module).

The order of evaluation matters for concrete degrees. For example,
with n = 4, checking `readPoint(n, pointClass(n, true))` against
`true` by `refl` exceeded the default 4,000,000 work units for one
declaration in jihoop 0.6.0. Each new degree doubles the number
of coefficients in the expanded ring.

Use [`classCoordinate(n, b)`](../derived/point.jhp) for this
calculation. It composes the same maps while n is still a variable,
so the checker can simplify the composition before expanding the
intermediate rings. Even at n = 100, `refl` then works for arbitrary b.
Run `jihoop check --offline --cubical-stats derived.jhp`
to see the cost of each declaration in the proof.

[The regression tests](../tests/checks/derived.jhp) check 96 bar substitutions,
a round trip in degree 100, 92 face, degeneracy and product calculations
for a square-zero extension, 16 induced maps on classes, 16 scalar actions
and four rejected claims. [Cubical Agda](../tests/CheckDerived.agda) independently checks
the normalized bar, differential, cycle lifts and quotient. For the
shifted ideal it uses coordinates omitting the last vertex, proves
vanishing in all degrees ≥ 2 and computes the two idempotent actions
on the degree-one quotient. Run
[`jihoop test agda`](tests.md#independent-mathematical-checks)
for these calculations.

[CheckLocalization.agda](../tests/CheckLocalization.agda) checks the
normalized lifting argument from the two degreewise fraction tests
and a splitting on denominators for each face. It first clears the
finite family of zero faces, then treats the last boundary equation
separately. For a product of two shifted modules over the two-element
field it computes the degree-one quotient. Inverting $(1,0)$ retains
the first class and kills the second. The check also proves that a
lift for the second class cannot use denominator $1$.
