# Pointwise left Kan extensions

Given $F:C\to D$ and $G:C\to E$, a left Kan extension consists of
a functor $H:D\to E$ and a natural transformation $\eta:G\to H F$.
Each map $G\to L F$ must factor through $\eta$ by a unique map $H\to L$.
We will construct $H$ one value at a time.
A first application is extending diagrams along the unit
of a [Rezk completion](rezk.md).

## Colimits weighted by presheaves

To extend a diagram $G:C\to E$ to all merely representable presheaves,
we need to determine its value without choosing a representative.
A [weighted cocone](../category/weighted.jhp) at $t:E$ assigns to every
$h:P(x)$ a leg $\ell_x(h):Gx\to t$. For $f:x\to y$ and $h:P(y)$,
its law is

$$
\ell_x(P(f)(h)) = \ell_y(h) \circ G(f).
$$

A `WeightedColimit` consists of an apex, a cocone and a proof that
each other cocone admits a unique mediator. Use `colimitMap` to obtain
the mediator, `colimitBeta` to compute its composites with the legs
and `colimitExt` to compare maps out of the colimit.

For $P=Y(z)$, the apex is $Gz$ and the leg at $f:x\to z$ is $G(f)$.
The mediator to another cocone evaluates it at the identity of $z$.

```jihoop check
import "@libmath/category.jhp" *

theorem evaluate[A: Type, T: Type](C: Category(A), E: Category(T), G: Functor[A, T](C, E),
    z: A, t: T, l: WeightedCocone[A, T](C, E, G, representable(C, z), t)) -> {
    let K = representableColimit[A, T](C, E, G, z)
    Path(Hom(E, fst(G)(z), t),
        colimitMap[A, T](C, E, G, representable(C, z), K, t, l), fst(l)(z, catId(C, z)))
} { refl }
```

More generally, a [universal section](../category/representablecolimits.jhp)
$q:P(z)$ classifies sections via equivalences $C(x,z)\simeq P(x)$.
Then `universalColimit` computes the mediator by evaluation at $q$.
The universe levels of $P$, both object types and both hom-types
are independent.

Any two colimits give an isomorphism `colimitIso`. If $E$ is
univalent, [`weightedColimitProp`](../category/univalentcolimits.jhp)
turns that comparison into a path of the entire colimits. This makes
the type of colimits a valid target for truncation elimination.
The [two-label counterexample](../tests/weighted_labels.jhp) shows why
univalence matters here. Both labels support the same universal cocone,
and there is no path between the labels.

## From a family of colimits to a functor

At $y:D$, [`kanWeight`](../category/kan.jhp) takes the presheaf
$P_y(x)=D(Fx,y)$. For each weight $P_y$, supply the colimit of $G$
in a `LanValues` family. No other colimits are required in $E$.
Write $k_y(x,h):Gx\to H(y)$ for a leg of the chosen cocone.

For $r:y\to z$, postcompose each section $h:Fx\to y$ with $r$.
The resulting legs $k_z(x,r\circ h)$ give a cocone with weight $P_y$.
Its mediator defines $H(r)$. The equation

$$
H(r)\circ k_y(x,h) = k_z(x,r\circ h)
$$

is `lanMapBeta`. Uniqueness of mediators proves both functor laws
for [`pointwiseLan`](../category/pointwiselan.jhp).
The [unit](../category/kan.jhp) at $x$ is $k_{Fx}(x,\mathrm{id}_{Fx})$.

## The universal property

For each $L:D\to E$, `kanRestrict` sends $s:H\to L$ to $(sF)\circ\eta$.
The type [`IsLeftKanExtension`](../category/kanextension.jhp) requires
this specific function to be an equivalence. Its inverse [`lanLift`](../category/kanlift.jhp)
sends $t:G\to LF$ to the mediators for the legs $L(h)\circ t_x$.
They are natural because both routes around the square agree on every leg.
No univalence assumption is needed.

```jihoop check
import "@libmath/category.jhp" *

theorem extend[A: Type, B: Type, T: Type](C: Category(A), D: Category(B), E: Category(T),
    F: Functor[A, B](C, D), G: Functor[A, T](C, E), K: LanValues[A, B, T](C, D, E, F, G),
    L: Functor[B, T](D, E)) -> {
    let H = pointwiseLan[A, B, T](C, D, E, F, G, K)
    let R = composeFunctor[A, B, T](C, D, E, F, L)
    Equiv(Transformation[B, T](D, E, H, L), Transformation[A, T](C, E, G, R))
} {
    let H = pointwiseLan[A, B, T](C, D, E, F, G, K)
    let k = pointwiseLanProof[A, B, T](C, D, E, F, G, K)
    lanTransformations[A, B, T](C, D, E, F, G, H, k, L)
}
```

The [general theorem](../tests/kan.jhp) allows all six object and
hom-universe levels to vary independently.

## A left adjoint to precomposition

For a fixed $G$, `lanLift` solves one factorization problem at a time.
To extend maps between diagrams, suppose that for **each** $G$ we have
a [left Kan extension](../category/kanadjunction.jhp) `K(G)`. This
consists of $L(G)$, its unit $\eta_G$ and the universal property above.
The unit is a [universal arrow](adjunctions.md) from $G$ to precomposition
$F^*$. Thus `lanFunctor` acts on $t:G\to J$ by factoring
$\eta_J\circ t$ through $\eta_G$. Uniqueness gives both functor laws.
No compatibility among the choices $K(G)$ is required.

The result `kanAdjunction` gives $L\dashv F^*$. Its hom-equivalence
is now natural in both $G$ and the comparison functor $H:D\to E$.
If you have colimits `V(G,y)` for every $G$ and $y$, use
`pointwiseAdjunction` directly.

```jihoop check
import "@libmath/rezk.jhp" *

theorem assemble[A: Type, B: Type, T: Type](C: Category(A), D: Category(B), E: Category(T),
    F: Functor[A, B](C, D), V: (G: Functor[A, T](C, E)) -> LanValues[A, B, T](C, D, E, F, G)) -> {
    let X = functorCategory[A, T](C, E)
    let Y = functorCategory[B, T](D, E)
    let K = pointwiseExtensions[A, B, T](C, D, E, F, V)
    let L = lanFunctor[A, B, T](C, D, E, F, K)
    let P = precomposition[A, B, T](C, D, E, F)
    Adjunction[Functor[A, T](C, E), Functor[B, T](D, E)](X, Y, L, P)
} {
    pointwiseAdjunction[A, B, T](C, D, E, F, V)
}
```

For each $h:Fx\to y$, write the corresponding leg as $k^G_y(x,h)$. To compute on a leg,
use [`lanTransformationBeta` and `kanCounitBeta`](../category/kanaction.jhp).

$$
L(t)_y\circ k^G_y(x,h) = k^J_y(x,h)\circ t_x,\qquad
\varepsilon_{H,y}\circ k^{HF}_y(x,h) = H(h).
$$

Thus `lanTransformation` changes the input diagram while keeping $h$.
The counit evaluates the leg by applying $H$ to $h$.

## When is the unit invertible?

One leg can decide the whole universal property. Given a universal
section $q:P(z)$, [`universalColimitCriterion`](../category/representablecolimits.jhp)
identifies the colimit law for a cocone $k$ with invertibility of
$k_z(q)$. To see this, compare $k$ with the colimit at $Gz$. The
comparison map is $k_z(q)$ by evaluation. Conversely, an inverse to
this leg gives the unique mediator to any other cocone.

If $F$ is fully faithful and $d:Fz\cong y$, the section $d$ of
$P_y$ is universal. Indeed, its restriction map sends $f:x\to z$
to $d\circ F(f)$. Both applying $F$ and postcomposing by $d$ are
equivalences. Take $d$ to be the identity of $Fz$. The corresponding leg
is exactly $\eta_z$, so the unit is a natural isomorphism.

```jihoop check
import "@libmath/category.jhp" *
import "@libmath/category/fullyfaithfullan.jhp" { lanUnitIso }

theorem compare[A: Type, B: Type, T: Type](C: Category(A), D: Category(B), E: Category(T),
    F: Functor[A, B](C, D), G: Functor[A, T](C, E), full: FullyFaithful[A, B](C, D, F),
    H: Functor[B, T](D, E), K: PointwiseLan[A, B, T](C, D, E, F, G, H))
    -> NaturalIso[A, T](C, E, G, composeFunctor[A, B, T](C, D, E, F, H)) {
    lanUnitIso[A, B, T](C, D, E, F, G, full, H, K)
}
```

For [two pointwise extensions](../category/lancomparison.jhp) of the
same diagram, `lanComparison` assembles the colimit comparisons into a
natural isomorphism. In a univalent target `lanComparisonPath` turns
it into an equality of functors. When $F$ is fully faithful,
`lanSection` identifies $HF$ with $G$.

## Extending fully faithfully

When every chosen extension has invertible unit, the extension functor
itself is [fully faithful](../category/kanfaithful.jhp). For any diagrams
$G,J$, transposition identifies a map $L(G)\to L(J)$ with a map
$G\to L(J)F$. Composing the latter with $\eta_J^{-1}$ recovers the
original transformation $G\to J$.

Use `lanFullyFaithful` with a family of Kan extensions and a proof that
each unit is invertible. For pointwise extensions along a fully faithful
$F$, `pointwiseInvertibleUnit` supplies that proof. If precomposition
is also fully faithful, the [counit criterion](adjunctions.md) gives
the remaining inverse. The result `pointwiseAdjointEquivalence` returns
the extension functor $L$ and the adjoint equivalence $L\dashv F^*$. The
[Rezk completion](rezk.md) supplies both hypotheses.

## Extending a set from one point

Let $F$ select from $D$ an object $d$ and let $G$ select a set $X$.
The [extension](../category/copower.jhp) at $y$ assigns to each
$h:d\to y$ a copy of $X$, so $H(y)=D(d,y)\times X$.
Its universal property is a covariant, parameterized form of
[Yoneda](yoneda.md).

$$
\operatorname{Nat}(H,L)\simeq (X\to L(d)).
$$

Given $u:X\to L(d)$, extend it by sending $(h,x)$ to $L(h)(u(x))$.
Here $D$ is the category of sets, $L$ is the identity and $u$ is Boolean
negation. The extension flips the input before applying $h$.

```jihoop check
import "@libmath/category.jhp" *
import "@libmath/foundations/sets.jhp" { boolSet }

def X: SetObject { (Bool, boolSet) }
def E: Category.{1, 0}(SetObject) { allSets }
def I: Functor.{1, 0, 1, 0}[SetObject, SetObject](E, E) { idFunctor.{1, 0}[SetObject](E) }

theorem flipFirst(Y: SetObject, h: Bool -> fst(Y), b: Bool) -> {
    let e = copowerYoneda.{1, 0}[SetObject](E, X, X, I)
    let t = fst(snd(snd(e)))(fn x => !x)
    Path(fst(Y), fst(t)(Y, (h, b)), h(!b))
} { refl }
```

The [example](../tests/copower.jhp) also proves that the unit
$x\mapsto(\mathrm{id},x)$ at this point has no inverse. For instance,
its first coordinate can never be a constant Boolean function.

For the [whole adjunction](../tests/copower_adjunction.jhp),
`copowerDiagramValues` supplies the colimits for every diagram on the
terminal category. On the Boolean example, extending negation sends
$(h,b)$ to $(h,\neg b)$. The unit inserts $b$ as $(\mathrm{id},b)$.
The counit at the identity functor evaluates $(h,b)$ to $h(b)$.
Composing the extended negation with this counit recovers `flipFirst`.

Run `jbuild test weighted kan rezk-errors` for the positive and negative
examples. With matching `jihoop` and `jproof` versions,
`jbuild test weighted-replay kan-replay` checks the proofs independently.
