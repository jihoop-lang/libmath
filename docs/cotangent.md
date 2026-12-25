# The cotangent complex

Let $p:R\to A$ be a map of commutative rings. The cotangent complex
$L_{A/R}$ records both differentials and relations. For example, take
the projection $k[\varepsilon]/(\varepsilon^2)\to k$.

| Degree | Homology | Calculation |
| --- | --- | --- |
| 0 | $0$ | Every element of $k$ lifts to the base, so its relative differential vanishes. |
| 1 | $k$ | The loop $\mathrm d[b\varepsilon]-\mathrm d[0]$ has coordinate $b$. |

The [degree-one calculation](../tests/cotangentdual.jhp) works over any
small commutative ring $k$. In particular, over $\mathbf F_2$ the loop
with $b=1$ survives the quotient by boundaries. Reversing the arrow
changes the problem. For the inclusion $k\to k[\varepsilon]/(\varepsilon^2)$
see the [degree-zero example](../tests/cotangentzero.jhp).

## A chain complex of A-modules

Let $P(B)=R[U(B)]$ have a variable for each element of $B$.
Use the [standard polynomial resolution](resolution.md)
$P_n=P^{n+1}(A)$. Write $\epsilon_n:P_n\to A$ for evaluation.
In each degree take

$$
X_n=A\otimes_{P_n}\Omega^1_{P_n/R}.
$$

[Forms at an augmentation](../cotangent/forms.jhp) implement this
change of scalars. For a fixed target $A$, any map $f:P_n\to P_m$
compatible with evaluation sends
$1\otimes\mathrm dx$ to $1\otimes\mathrm d(f(x))$. The
[composition proof](../cotangent/simplicial.jhp) works with pointwise
equality of the augmentation maps. In a polynomial algebra, assigning
arbitrary values to $1\otimes\mathrm d[x]$ determines a unique linear
map out of these forms by [formsAtFree](../cotangent/basis.jhp).

The [normalized complex](../simplicial/normalized.jhp) uses
$N_0=X_0$ and, for $n>0$, $N_n=\bigcap_{i<n}\ker d_i$.
The boundary is the last face $d_n$ with no extra sign.
[Homology](../simplicial/homology.jhp) is the cokernel of the incoming
boundary **in the cycles**. Membership in the image uses propositional
truncation, so no representatives need to be selected.

| Name in [complex.jhp](../cotangent/complex.jhp) | Meaning |
| --- | --- |
| `CotangentLevels(K, A, n)` | $X_n$ before normalization |
| `CotangentTerms(K, A, n)` | $N_n$ |
| `cotangentComplex(K, A)` | The modules, boundaries and proof that the square vanishes |
| `CotangentH(K, A, n)` and `cotangentHModule(K, A, n)` | Homology and its $A$-module structure |

Here `K` is the ring structure on $R$. The value `A` of type
`RAlgebra(K)` bundles the target type, its ring structure and $p$.

## Degree zero and Kähler differentials

A linear map on vertices kills boundaries exactly when it equalizes
the two faces of every edge. Indeed, replacing an edge $e$ by
$e-s_0d_0e$ gives a [normalized edge](../simplicial/vertices.jhp)
whose boundary is $d_1e-d_0e$. For $x\in P_0$ the two endpoints of
$[x]\in P_1$ are $x$ and $[\epsilon_0(x)]$. A derivation on $P_0$
equalizing these endpoints [descends to $A$](../cotangent/descent.jhp).
This proves $H_0(L_{A/R})\cong\Omega^1_{A/R}$. The
[cotangentHZeroD](../cotangent/zero.jhp) formula sends
$\mathrm d[a]$ to $\mathrm da$.

```jihoop check
import "@libmath/algebra/ring.jhp" { CommRing }
import "@libmath/cotangent/complex.jhp" { CotangentH, cotangentHModule }
import "@libmath/cotangent/descent.jhp" { AlgForms, algFormsModule }
import "@libmath/cotangent/zero.jhp" { cotangentHZero }
import "@libmath/data/nat.jhp" { zero }
import "@libmath/algebra/moduleiso.jhp" { ModuleIso }
import "@libmath/resolution/algebra.jhp" { RAlgebra, algRing }

def compare[R: Type](K: CommRing(R), A: RAlgebra(K)) ->
    ModuleIso[fst(A), CotangentH(K, A, zero), AlgForms(K, A)](
        algRing(K, A), cotangentHModule(K, A, zero), algFormsModule(K, A)) {
    cotangentHZero(K, A)
}
```

[quotientHZero](../cotangent/quotient.jhp) uses only surjectivity of $p$
to prove that this module is contractible. The assertion that a given
differential vanishes is a proposition, so a merely existing lift suffices.

## Degree one of a split quotient

Put $I=\ker p$. For $r\in I$, denote the corresponding constant
in $P_0$ by $c(r)$. In $X_1$ both $\mathrm d[c(r)]$ and
$\mathrm d[c(0)]$ have first face
zero and last face $\mathrm d[0]\in X_0$. The latter can be nonzero
because $[0]$ is a variable. Their difference is a
[cycle](../cotangent/cycles.jhp) for any $p$.

```jihoop check
import "@libmath/algebra/ring.jhp" { CommRing }
import "@libmath/cotangent/complex.jhp" { CotangentH }
import "@libmath/cotangent/cycles.jhp" { conormalSymbol }
import "@libmath/data/nat.jhp" { suc, zero }
import "@libmath/differential/point.jhp" { PointIdeal }
import "@libmath/resolution/algebra.jhp" { RAlgebra, algBase, algRing }

def relation[R: Type](K: CommRing(R), A: RAlgebra(K),
    r: PointIdeal[fst(A), R](algRing(K, A), K, algBase(K, A))) ->
    CotangentH(K, A, suc(zero)) {
    conormalSymbol(K, A, r)
}
```

Now suppose $h:A\to R$ is a ring homomorphism with $ph=1_A$.
Then $H_1(L_{A/R})\cong I/I^2$ as $A$-modules, carrying the displayed
cycle class to $r\bmod I^2$. The comparison uses the section $h$.

1. [Present first homology by edges](../simplicial/first.jhp).
   Lift each vertex $\mathrm d[y]$ to $\mathrm d[c(h(y))]$ with
   first face zero. Kill these lifts and impose
   $f(d_1w)=f(d_2w)+f(d_0w)$ for each triangle. Subtracting two
   [degenerate triangles](../simplicial/triangles.jhp) reduces this
   equation to the normalized boundary equation.
2. [Compute the faces](../cotangent/faces.jhp) on polynomial
   generators. For $D(w)=f(1\otimes\mathrm dw)$ and $\lambda(x)=D([x])$,
   each $w\in P_1$ gives the relation
   $\lambda(d_0w)=\lambda(d_1w)+D(w)$. The faces inside $\lambda$ act on polynomials.
3. [Recover a derivation](../cotangent/lower.jhp) by
   $\delta(r)=\lambda(c(r))$. Substitution of $[y]\mapsto h(y)$
   recovers every value of $\lambda$ from $\delta$. Conversely, the
   [difference of two lifts](../cotangent/difference.jhp) gives the
   [triangle equation](../cotangent/raise.jhp) for a tangent derivation.
   These derivations are represented by the [cotangent module at the
   point](differential.md), namely $I/I^2$.

The [comparison client](../tests/cotangentone.jhp) combines
[cotangentFirstPresentation](../cotangent/one.jhp) and
[compareConormal](../cotangent/conormal.jhp) and checks the formula on
every $r\in I$. The calculation does not assume a regular sequence.

The [derived Hodge pages](hodge.md) keep the original coefficients
in the resolution. The map $\omega\mapsto 1\otimes\omega$ identifies
the weight-one term in this degree with the same conormal module.

## Polynomial algebras

Suppose the $R$-algebra maps $A\to R[X]\to A$ compose to the identity.
Lifting the variables gives an [algebra section](../resolution/section.jhp)
$s:A\to P(A)$. The map $s$ induces, under $P^{n+1}$, an extra map
$P_n\to P_{n+1}$.
The last face retracts it. The other faces
[commute with it](../resolution/extrafaces.jhp) one degree lower.
After differentiating, the extra map sends a positive cycle to a
[normalized filler](../simplicial/filling.jhp) with that cycle as
boundary. This supplies a linear splitting before passing to homology.

```jihoop check
import "@libmath/algebra/ring.jhp" { CommRing }
import "@libmath/cotangent/complex.jhp" { CotangentH }
import "@libmath/cotangent/free.jhp" { polynomialCotangentExact }
import "@libmath/data/nat.jhp" { Nat, suc }
import "@libmath/foundations/contractible.jhp" { IsContr }
import "@libmath/resolution/algebra.jhp" { polyAlgebra }

theorem positive[R: Type](K: CommRing(R), X: Type, n: Nat) ->
    IsContr(CotangentH(K, polyAlgebra(K, X), suc(n))) {
    polynomialCotangentExact(K, X, n)
}
```

The variable type can be empty or infinite. No decidable equality
is needed. These results concern the displayed standard model.
A comparison with arbitrary choices of resolution would require a
separate invariance argument.

## Check the proofs

Run the focused cases from the repository root. The joint degree-one
checks combine several modules under a larger total checking budget.

```sh
jbuild test imports/simplicialmodule imports/simplicialfirst
jbuild test imports/cotangent imports/cotangentzero imports/cotangentfree
jbuild test imports/cotangentrelations imports/cotangentone imports/cotangentdual
```
