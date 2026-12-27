# Derived Hodge pages

The projection $k[\varepsilon]/(\varepsilon^2)\to k$ has no ordinary
relative one-forms. Its [cotangent complex](cotangent.md) still has a
class in degree one. Apply the relative de Rham complex at each level
of the [polynomial resolution](resolution.md). This gives a class in
bidegree $(1,-1)$ that survives both $d_1$ and $d_2$.

Here are the calculations for a map $u:R\to A$ of small commutative
rings. A dash leaves the term open.

| Hypothesis | Position | $E_1$ | $E_2$ | $E_3$ |
| --- | --- | --- | --- | --- |
| Any $u$ | $(p,0)$ | $\Omega^p_{A/R}$ | $H^p_{\mathrm{dR}}(A/R)$ | — |
| Any $u$, $q>0$ | $(0,-q)$ | $0$ | $0$ | $0$ |
| $A$ is a retract of $R[X]$ as an algebra | $(p,0)$ | $\Omega^p_{A/R}$ | $H^p_{\mathrm{dR}}(A/R)$ | $H^p_{\mathrm{dR}}(A/R)$ |
| Same retract, $q>0$ | $(p,-q)$ | $0$ | $0$ | $0$ |
| $u$ has a ring section and $I=\ker u$ | $(1,-1)$ | $I/I^2$ | $I/I^2$ | $I/I^2$ |

In the last row the given section $A\to R$ defines the $A$-action
on the first two pages. The third comparison is an isomorphism of
additive groups. For the projection of the dual numbers over any $k$,
the coordinate of the class from $b\varepsilon$ is $b$.

## Two degrees

Write $P(B)=R[U(B)]$, $P_n=P^{n+1}(A)$, and
$X^p_n=\Omega^p_{P_n/R}$. The faces and degeneracies
[act on forms](../hodge/columns.jhp) by the maps induced by algebra
homomorphisms. They commute with the [exterior derivative](../hodge/differential.jhp).
This gives a [simplicial cochain complex](../hodge/diagram.jhp) over $R$.
Since $\mathrm d(a\omega)=\mathrm da\wedge\omega+a\,\mathrm d\omega$,
we keep the coefficients in $P_n$ at this stage.

Use Moore normalization $N_q X^p=\bigcap_{i<q}\ker\partial_i$ with
boundary $\partial_q$. In particular $N_0 X^p=X^p_0$. The form degree
$p$ increases to the right and simplicial homology in degree $q$
has cohomological index $-q$. Both arguments in the code are natural
numbers, in the order **`q, p`**.

$$
E_1^{p,-q}=H_q(N X^p),\qquad
d_1[z]=[\mathrm dz],\qquad
E_2^{p,-q}=H^p(E_1^{\bullet,-q},d_1).
$$

The [first page](../simplicial/page.jhp) gives the formula on
representatives and a proof of $d_1^2=0$. The
[second page](../simplicial/secondpage.jhp) keeps the induced
[scalar action](../simplicial/pagemodule.jhp).
[`derivedHodgePage`](../tests/derivedhodge.jhp) assembles the rows on
the standard resolution. To take a single class, import
[`hodge/term.jhp`](../hodge/term.jhp).

```jihoop check
import "@libmath/algebra/ring.jhp" { CommRing }
import "@libmath/data/nat.jhp" { Nat, zero }
import "@libmath/hodge/term.jhp" { DerivedHodgeTerm, HodgeColumn, hodgeCycleClass }
import "@libmath/resolution/algebra.jhp" { RAlgebra }

def vertex[R: Type](K: CommRing(R), A: RAlgebra(K), p: Nat,
    x: HodgeColumn(K, A, p, zero)) -> DerivedHodgeTerm(K, A, zero, p) {
    hodgeCycleClass(K, A, zero, p, x)
}
```

## Why the row at q = 0 is ordinary de Rham

Augmentation sends a vertex to an ordinary relative form on $A$. To prove it
gives the quotient by edge boundaries, it suffices to descend maps
that agree on the two faces. The set section $a\mapsto[a]$ is generally
neither additive nor multiplicative. Each $x\in P_0$ has an
[edge](../resolution/polynomialedges.jhp) with ends $x$ and
$[u_0(x)]$, where $u_0:P_0\to A$ evaluates the variables.

The induction on form degree uses
[`formSymbolUniversal`](../derham/symboliso.jhp). For an abelian group $M$,
an additive functional $T:\Omega^{p+1}_{B/R}\to M$ corresponds to
its values $f(a,x)=T(\mathrm da\wedge x)$. Here $f$ is additive in
both inputs and vanishes on base scalars in the first input. The
first rule below holds in every degree. The second applies when
the degree of $y$ is defined.

$$
f(ab,x)=f(b,ax)+f(a,bx),\qquad
f(a,\mathrm da\wedge y)=0.
$$

Thus the product rule works even when $M$ has no $B$-action. In degree
one the construction uses the
derivation into $\operatorname{Hom}_{\mathbb Z}(B,M)$ and evaluation
at $1$. The [dual-number example](../tests/formsymbol.jhp) gives
$T(\mathrm d\varepsilon)=1$ and $T(\varepsilon\,\mathrm d\varepsilon)=0$
with values in the dual numbers themselves.

First fix a lift of $a$ and use its degenerate edge to descend in $x$.
The edges for $a$ then show independence of the lift.
[`formsHZero`](../hodge/zero.jhp) works for any augmented simplicial
algebra with a set section and these edges. On the standard resolution
the [comparison on vertices](../tests/hodgezero.jhp) commutes with the
exterior derivative. Thus [the entire row](../tests/hodgerow.jhp) is
isomorphic as a cochain complex to [ordinary de Rham](derham.md).

## Two ways to fill cycles

In weight zero the set map $x\mapsto[x]$ gives an extra first
degeneracy. Over $\mathbf F_2$, [evaluation at one](../tests/hodgefunctions.jhp)
shows that even $[0]$ can be nonzero.
The [filler](../simplicial/firstsection.jhp) starts with $[x]-[0]$ and
uses ordinary degeneracies to move the desired face to the last
position. This supplies an actual normalized preimage of every
positive cycle of functions.

```jihoop check
import "@libmath/algebra/ring.jhp" { CommRing }
import "@libmath/data/nat.jhp" { Nat, suc, zero }
import "@libmath/foundations/contractible.jhp" { IsContr }
import "@libmath/hodge/functions.jhp" { hodgeFunctionsExact }
import "@libmath/hodge/standard.jhp" { DerivedHodgeTerm }
import "@libmath/resolution/algebra.jhp" { RAlgebra }

theorem functions[R: Type](K: CommRing(R), A: RAlgebra(K), q: Nat)
    -> IsContr(DerivedHodgeTerm(K, A, suc(q), zero)) {
    hodgeFunctionsExact(K, A, q)
}
```

An algebra section of $P_0\to A$ gives an extra **last** degeneracy
that acts on forms of all degrees. Such a section is available for
[retracts of polynomial algebras](../resolution/section.jhp), given by
algebra maps $A\to R[X]\to A$ whose composite is the identity.
The [vanishing proof](../hodge/free.jhp) allows arbitrary variable
types, including the empty type. It leaves the horizontal
de Rham differential in the surviving row.

```jihoop check
import "@libmath/algebra/ring.jhp" { CommRing }
import "@libmath/data/nat.jhp" { Nat, suc }
import "@libmath/foundations/contractible.jhp" { IsContr }
import "@libmath/hodge/free.jhp" { polynomialHodgeExact }
import "@libmath/hodge/standard.jhp" { DerivedHodgeTerm }
import "@libmath/resolution/algebra.jhp" { polyAlgebra }

theorem positive[R: Type](K: CommRing(R), X: Type, q: Nat, p: Nat)
    -> IsContr(DerivedHodgeTerm(K, polyAlgebra(K, X), suc(q), p)) {
    polynomialHodgeExact(K, X, q, p)
}
```

## The conormal class in weight one

In each simplicial degree the map $\omega\mapsto 1\otimes\omega$
induces a [comparison](../hodge/comparison.jhp)

$$
E_1^{1,-q}\longrightarrow
H_q\bigl(N(A\otimes_{P_\bullet}\Omega^1_{P_\bullet/R})\bigr)
=H_q(L_{A/R}).
$$

It is invertible [in degree zero](../tests/hodgecompare.jhp) by
comparison with Kähler differentials. Suppose now that $u$ has a ring
section $h$. In degree one the [edge section](../hodge/section.jhp)
sends $\mathrm d[a]$ to $\mathrm d[c(h(a))]$, where
$c:R\to P_0$ is the coefficient map and brackets in $P_1$ denote its
variables. The section is linear over $P_0$ through the degeneracy.
The [triangle identities](../simplicial/balance.jhp) make the value of
an edge cocycle vanishing on this section depend on a coefficient
only through its augmentation. This [descends the cocycle](../hodge/coefficients.jhp)
to the tensor product. Together with lifting loops, it gives an
[inverse in degree one](../tests/hodgeone.jhp).

For $r\in I$ the two edges $\mathrm d[c(r)]$ and $\mathrm d[c(0)]$
have the same ends, $0$ and $\mathrm d[0]$. Their difference in that
order is a loop. The definition of the loop only needs $u(r)=0$.

```jihoop check
import "@libmath/algebra/ring.jhp" { CommRing }
import "@libmath/data/nat.jhp" { Nat, suc, zero }
import "@libmath/differential/point.jhp" { PointIdeal }
import "@libmath/hodge/loop.jhp" { hodgeSymbol }
import "@libmath/hodge/standard.jhp" { DerivedHodgeTerm }
import "@libmath/resolution/algebra.jhp" { RAlgebra, algBase, algRing }

def one : Nat { suc(zero) }

def relation[R: Type](K: CommRing(R), A: RAlgebra(K),
    r: PointIdeal[fst(A), R](algRing(K, A), K, algBase(K, A)))
    -> DerivedHodgeTerm(K, A, one, one) {
    hodgeSymbol(K, A, r)
}
```

The [comparison on loops](../tests/hodgesymbol.jhp) sends this
difference to $r\bmod I^2$. With a ring section these loops cover
$E_1^{1,-1}$ in the sense of propositional truncation. Each summand is
exact on $P_1$, so the [outgoing differential](../tests/hodgedifferential.jhp)
vanishes on the loop. The incoming differential has zero source by the
weight-zero calculation. [`hodgeSecondConormal`](../tests/hodgesecond.jhp)
therefore identifies $E_2^{1,-1}$ with $I/I^2$ as an $A$-module and
retains the representative formula. In the same proof client,
`dualHodgeCoordinates` recovers $b$ and `epsilonSurvives` shows that
over $\mathbf F_2$ the classes of $\varepsilon$ and $0$ are distinct.

## Computing the second differential

Write $M_q=N_q X^\bullet$ and let $Z_q$ be its vertical cycles. The
horizontal differential $\mathrm d$ commutes with the normalized
boundary $\partial$. Each pair of adjacent rows gives an
[exact sequence of cochain complexes](../simplicial/verticalrows.jhp)

$$
0\longrightarrow Z_{q+1}\longrightarrow M_{q+1}
\xrightarrow{\partial} Z_q\longrightarrow E_1^{\bullet,-q}
\longrightarrow 0.
$$

The [degree-two connecting map](../cohomology/transgression.jhp)
descends from the group of all pairs $(x,y)$ with
$\mathrm d x=\partial y$. This uses truncated existence of lifts in
the cokernel. No function selecting lifts for all classes is required.

For $x\in Z_q^p$ and $y\in M_{q+1}^{p+1}$ satisfying this equation,
the [sign convention](../cohomology/exactrows.jhp) for commuting
differentials gives

$$
d_2:E_2^{p,-q}\longrightarrow E_2^{p+2,-q-1},
\qquad d_2[x]=[\mathrm d y].
$$

Indeed $\partial\mathrm d y=\mathrm d^2 x=0$. The new representative
is horizontally closed as well, so the next lift can use $0$ and
$d_2^2=0$. The [simplicial construction](../simplicial/secondd.jhp)
returns the differential and its square together.

```jihoop check
import "@libmath/algebra/ring.jhp" { CommRing }
import "@libmath/cohomology/second.jhp" { SecondComplex }
import "@libmath/data/nat.jhp" { Nat }
import "@libmath/simplicial/firstpage.jhp" { SimplicialCochain, pageTerms, simplicialPage }
import "@libmath/simplicial/secondd.jhp" { simplicialSecond }

def secondArrows[R: Type, X: Nat -> Nat -> Type](K: CommRing(R), B: SimplicialCochain(K, X))
    -> SecondComplex[pageTerms[R, X](K, B)](simplicialPage[R, X](K, B)) {
    simplicialSecond[R, X](K, B)
}
```

**A nonzero test.** For an abelian group $G$, put a copy of $G^2$ in
each horizontal degree of two adjacent rows. Use
$(a,b)\mapsto(b,0)$ for both the horizontal and the vertical map
between these terms. Each of the two homology rows is $G$ with
$d_1=0$. Starting from $b$, lift first to $(0,b)$ in the lower row
and then to $(0,b)$ in the other. The result $(b,0)$ has coordinate
$b$. Thus $d_2$ is an isomorphism, and the [test](../tests/second.jhp)
proves that its source and target both disappear on $E_3$.
This example tests the general construction on exact rows.

## What survives on the third page

[ThirdPageTerm](../cohomology/third.jhp) takes the kernel of the
outgoing map modulo the image of the incoming map. Where an incoming
arrow would start outside the allowed indices, the image is zero.
In particular, at $(1,-1)$ only the outgoing map needs to be checked.

```jihoop check
import "@libmath/algebra/group.jhp" { unit }
import "@libmath/algebra/hom.jhp" { GroupIso }
import "@libmath/cohomology/cochain.jhp" { Cochain }
import "@libmath/cohomology/second.jhp" { PageCohomology, SecondComplex, pageCohomologyGroup }
import "@libmath/cohomology/third.jhp" { ThirdPageTerm, thirdPageGroup, thirdPageIso }
import "@libmath/data/nat.jhp" { Nat, suc, zero }

def one : Nat { suc(zero) }
def two : Nat { suc(one) }

def survives[H: Nat -> Nat -> Type](E: (q: Nat) -> Cochain(H(q)), D: SecondComplex[H](E),
    closed: (x: PageCohomology[H](E, one, one)) -> {
        let m = suc(two)
        Path(PageCohomology[H](E, two, m), fst(fst(D)(one, one))(x), unit(pageCohomologyGroup[H](E, two, m)))
    }) -> GroupIso(ThirdPageTerm[H](E, D, one, one), PageCohomology[H](E, one, one),
        thirdPageGroup[H](E, D, one, one), pageCohomologyGroup[H](E, one, one)) {
    thirdPageIso[H](E, D, one, one, fn x => refl, closed)
}
```

The scalar loop representing $r\in I$ is closed on the actual
simplex. The [closed representative lemma](../simplicial/secondclosed.jhp)
therefore kills its class under $d_2$ for any ring map. For a split
quotient these classes cover the whole term. The
[comparison](../tests/hodgetransgression.jhp) then sends the
third-page class of every representative back to that representative
on $E_2$. Composing with the conormal coordinates gives
$E_3^{1,-1}\cong I/I^2$ with the same value $r\bmod I^2$.

For an algebra retract of a polynomial algebra the only possible
target from $(p,0)$ has already vanished at $(p+2,-1)$ on $E_1$.
The [bottom-row criterion](../cohomology/thirdrow.jhp) thus
[identifies the third page](../tests/hodgecollapse.jhp) with ordinary
de Rham cohomology in the bottom row and zero in every other row.

## The affine line in characteristic two

For $A=R[t]$, the [vertices](../hodge/vertices.jhp) $[f]$ and
$[f]\,\mathrm d[t]$ in the polynomial resolution map to $f$ and
$f\,\mathrm dt$. Here brackets denote variables at level zero.
The [two-term coordinates](../derham/linecoordinates.jhp) give
$d_1([f])=[f']\,\mathrm d[t]$ as an equality of classes for any base.

```jihoop check
import "@libmath/algebra/polyline.jhp" { Univariate, polyT }
import "@libmath/algebra/polynomial.jhp" { polyRing }
import "@libmath/algebra/ring.jhp" { CommRing, ringOne }
import "@libmath/cohomology/cochain.jhp" { Cochain, cochainD }
import "@libmath/data/nat.jhp" { Nat, suc, zero }
import "@libmath/derham/linecoordinates.jhp" { AffineLineCoordinates, lineDifferentialAt }
import "@libmath/foundations/unit.jhp" { One }

theorem derivativeOfT[R: Type, X: Nat -> Type](K: CommRing(R), C: Cochain(X),
    a: Univariate(K) -> X(zero), b: Univariate(K) -> X(suc(zero)),
    e: AffineLineCoordinates[R, X](K, C, a, b)) ->
    Path(X(suc(zero)), cochainD[X](C, zero, a(polyT(K))), b(ringOne(fst(polyRing(K, One))))) {
    lineDifferentialAt[R, X](K, C, a, b, e, polyT(K))
}
```

If $2=0$, the [affine-line calculation](../tests/hodgeline.jhp)
identifies $E_2^{1,0}$ with $\ker(D:R[t]\to R[t])$ by sending the
class of $f\,\mathrm dt$ to $Df$. Over $\mathbf F_2$ the first
differential sends $t$ to a nonzero form. On the next page
$\mathrm dt$ represents zero, while $t\,\mathrm dt$ has coordinate
$1$. This distinction persists on the third page.

## Scope and checks

The formulas use the displayed polynomial resolution. They do not
assert independence of the resolution, convergence of an unbounded
total complex or analytic Hodge decomposition. The larger
[proof clients](tests.md) assemble the individual imports and run with
the checking budgets registered in [the test plan](../tests/checks/imports.jhp).

```sh
jihoop test imports/derivedhodge imports/formsymbol imports/hodgezero imports/hodgerow
jihoop test imports/hodgefunctions imports/hodgefree
jihoop test imports/hodgecompare imports/hodgeone imports/hodgesymbol
jihoop test imports/hodgedifferential imports/hodgesecond imports/hodgeline
jihoop test imports/transgression imports/second imports/simplicialsecond
jihoop test imports/hodgetransgression imports/hodgecollapse
```
