# Rezk completion

Two objects of a category can be isomorphic without being equal.
[Rezk completion](../category/rezk.jhp) embeds a small category $C$
in a univalent one. Every isomorphism in $C$ then determines a path
between the images of its endpoints. Distinct isomorphisms give distinct
paths.

```jihoop check
import "@libmath/category.jhp" *

theorem paths[A: Type](C: Category(A), x: A, y: A)
    -> Equiv(Iso(C, x, y), Path(Rezk(C), fst(rezkUnit(C))(x), fst(rezkUnit(C))(y))) {
    rezkPaths(C, x, y)
}
```

## Two paths between the same labels

Label the Boolean set twice, by `false` and `true`. Take all functions
between the underlying sets as arrows. The labels are unequal in `Bool`,
but both the identity and negation are isomorphisms between them.
The path of negation acts by postcomposition on every represented
section. Applying it to the identity section computes negation.

```jihoop check
import "@libmath/category.jhp" *
import "@libmath/foundations/sets.jhp" { boolSet }
import "@libmath/topology/sheets.jhp" { colorSwap }

def C: Category(Bool) { setCategory[Bool](fn _ => Bool, fn _ => boolSet) }
def swap: Iso(C, false, true) { equivSetIso((Bool, boolSet), (Bool, boolSet), colorSwap) }
def p: Path(Rezk(C), fst(rezkUnit(C))(false), fst(rezkUnit(C))(true)) {
    fst(rezkPaths(C, false, true))(swap)
}

theorem changed(b: Bool) -> Path(Bool, transport(path i => fst(fst(p(i)))(false), fn x => x)(b), !b) {
    refl
}
```

The [two-label example](../tests/rezk_labels.jhp) uses this calculation
to separate the paths. It also rules out an inverse on objects. An
inverse would take the path between the labels back to an equality
of `false` and `true`.

## Merely representable presheaves

Write $Y$ for the [Yoneda functor](yoneda.md#the-yoneda-embedding).
The object type `Rezk(C)` is its [essential image](../category/essential.jhp).

$$
\sum_{P : \mathrm{Presheaf}(C)}
  \left\| \sum_{x : C} \mathrm{Iso}(Y(x),P) \right\|.
$$

The bars denote propositional truncation. A presheaf carries evidence
that it has a presentation, without a chosen representing object.
Keeping an actual choice would retain the duplicate labels in our
example. Although `Presheaf(C)` lives in `Type1`, natural transformations
and their inverse laws live in `Type` for small $C$. Hence the type of
presentations is small enough for `Trunc`.

- `rezkCompletion(C)` takes every natural transformation between these
  presheaves as an arrow. Membership in the full subcategory is a
  proposition, so `rezkUnivalent(C)` follows from presheaf univalence.
- `rezkUnit(C)` sends $x$ to $Y(x)$ with the truncated presentation
  by $x$ and the identity. `rezkFullyFaithful` follows from Yoneda.
  `rezkEssentiallySurjective` returns the stored truncated presentation.
- For $d:x\cong y$, `rezkPathAction` identifies transport of $h:z\to x$
  along the corresponding path with the composite $d\circ h$.

## When the source is already univalent

For a fully faithful, essentially surjective functor into a univalent
category, `weakEquivalenceCriterion` identifies source univalence with
invertibility of the object map. In the forward direction, full
faithfulness gives equivalences on paths. Thus every fiber of the
object map is a [proposition](../foundations/fiberpaths.jhp). We can
then eliminate a truncated presentation into that fiber.

For the completion this yields `rezkCriterion`. Its inverse on objects
computes on the image of the unit.

```jihoop check
import "@libmath/category.jhp" *

theorem recover[A: Type](C: Category(A), U: IsUnivalent(C), x: A) -> {
    let inverse = fst(snd(fst(rezkCriterion(C))(U)))
    Path(A, inverse(fst(rezkUnit(C))(x)), x)
} { refl }
```

## The universal property

Let $J:C\to\widehat C$ denote the unit of the Rezk completion.
For any univalent category $E$, precomposition with $J$ is an
equivalence

$$
J^*:\operatorname{Fun}(\widehat C,E)\simeq\operatorname{Fun}(C,E).
$$

Import [`@libmath/rezk.jhp`](../rezk.jhp) for the universal property,
including [pointwise left Kan extensions](kan.md). The two levels of
$E$ can be chosen independently. The inverse `rezkExtend` computes on
represented objects.

```jihoop check
import "@libmath/rezk.jhp" *

theorem universal.{c, v}[A: Type, T: Type.{c}](C: Category(A), E: Category.{c, v}(T), W: IsUnivalent(E))
    -> Equiv(Functor.{1, 0, c, v}[Rezk(C), T](rezkCompletion(C), E), Functor.{0, 0, c, v}[A, T](C, E)) {
    rezkUniversal.{c, v}[A, T](C, E, W)
}

theorem extendAt.{c, v}[A: Type, T: Type.{c}](C: Category(A), E: Category.{c, v}(T),
    W: IsUnivalent(E), G: Functor.{0, 0, c, v}[A, T](C, E), x: A)
    -> Path(T, fst(rezkExtend.{c, v}[A, T](C, E, W, G))(fst(rezkUnit(C))(x)), fst(G)(x)) { refl }
```

The [fiber theorem](../category/rezkuniversal.jhp) `rezkUnique` says
that for each $G:C\to E$ the type of pairs $(H,p)$ with $p:HJ=G$ is
contractible. This includes the path witnessing the restriction.
For any $H,L:\widehat C\to E$, `rezkTransformations` also gives

$$
\operatorname{Nat}(H,L)\simeq\operatorname{Nat}(HJ,LJ).
$$

Here **any target works**. Even with the two-label category as target,
a natural transformation on the restrictions extends uniquely.
The [same example](../tests/rezk_extension.jhp) proves that extending
the identity functor into that target is impossible. It would turn a
path between the images of the labels back into a path between the labels.

## Extension and restriction as an adjoint equivalence

Choose the operation according to your input.

- For a diagram $G:C\to E$, use `rezkUniversal` to move between the two
  types of functors. Its inverse is `rezkExtend`.
- When $H,L$ are already defined on $\widehat C$, the inverse of
  `rezkTransformations` lifts $t:HJ\to LJ$ to $H\to L$ for any $E$.
- Given two diagrams on $C$, a map $t:G\to K$ and a univalent target $E$,
  `rezkExtendTransformation` extends both diagrams and the map.
  Given a presentation $d:Y(x)\cong P$, the resulting component is $t_x$.

```jihoop check
import "@libmath/rezk.jhp" *

theorem component[A: Type, T: Type](C: Category(A), E: Category(T), W: IsUnivalent(E),
    G: Functor[A, T](C, E), K: Functor[A, T](C, E), t: Transformation[A, T](C, E, G, K),
    x: A, P: Presheaf(C), d: Iso(allPresheaves(C), representable(C, x), P)) -> {
    let n = rezkExtendTransformation[A, T](C, E, W, G, K, t)
    let y = rezkPresented(C, x, P, d)
    Path(Hom(E, fst(G)(x), fst(K)(x)), fst(n)(y), fst(t)(x))
} {
    rezkExtendTransformationAt[A, T](C, E, W, G, K, t, x, P, d)
}
```

The last operation is the action of a single functor $L$. With
`w = rezkAdjointEquivalence[A, T](C, E, W)` in the example above,
`fst(w)` is $L$ and `snd(w)` gives an
[adjoint equivalence](../category/rezkadjoint.jhp) $L\dashv J^*$.
Both natural transformations are invertible and satisfy the triangle
identities. For a presentation $d:Y(x)\cong P$ and $H:\widehat C\to E$,
the [component calculations](../tests/rezk_components.jhp) give

$$
\eta_{G,x}=\mathrm{id}_{Gx},\qquad
\varepsilon_{H,P}=H(d),\qquad
\varepsilon^{-1}_{H,P}=H(d^{-1}).
$$

In the [two-label example](../tests/rezk_map.jhp), $G$ keeps all Boolean
functions. $K$ changes coordinates by negation at the `true` label.
The transformation $G\to K$ acts by the identity at `false` and by
negation at `true`. Present the same presheaf $Y(\mathrm{true})$ by
each label using the identity on `Bool`. The two components differ.
Naturality holds because the extension of $K$ changes coordinates by
negation between these presentations.

## Why no choice is required

The [general theorem](../category/weakextension.jhp) works for any
fully faithful and essentially surjective $F:C\to D$. It needs small
objects in $C$ and small hom-types in $D$ to form the truncations,
with no univalence assumption on either $C$ or $D$.

1. At $y:D$, an isomorphism $d:Fx\cong y$ gives a universal section of
   $D(F-,y)$. Thus $Gx$ is the apex of a weighted colimit.
2. For univalent $E$, the type of these colimits is a proposition.
   [`weakLanValues`](../category/weaklan.jhp) eliminates the truncated
   presentation into this type. The resulting pointwise extension $H$
   has an invertible unit $G\to HF$, giving a path $HF=G$.
3. Given a functor $L$ with $G=LF$, the functor $L$ itself realizes the
   pointwise extension. Its leg at $d$ is $L(d)$, an isomorphism.
   Universality of this specified cocone is always a proposition.
   Therefore [restriction of transformations](../category/weakrestriction.jhp)
   works even without univalence of $E$. For univalent $E$ the comparison
   of the two pointwise extensions gives the other inverse law $H=L$.

The same hypotheses give [`weakAdjointEquivalence`](../category/weakadjoint.jhp).
Step 2 makes the unit of the [Kan adjunction](kan.md) invertible.
Step 3 makes restriction fully faithful, so the counit is invertible too.

## Computing with a presentation

For presentations $d:Y(x)\cong P$ and $e:Y(y)\cong Q$, the
[computation rules](../category/rezkbeta.jhp) evaluate the extension on
$h:P\to Q$ by applying $G$ to the arrow represented by $e^{-1} h d$.
Given $t:HJ\to LJ$, its extension at $P$ computes to
$L(d)\circ t_x\circ H(d^{-1})$.

Return to the two labels. The functor $G$ forgets the labels and keeps
all Boolean functions. Present $Y(\mathrm{true})$ once by the identity
and once by the swap from `false`. Between these two presentations, the
identity of the underlying presheaf now acts by Boolean negation.

```jihoop check
import "@libmath/rezk.jhp" *
import "@libmath/foundations/sets.jhp" { boolSet }
import "@libmath/topology/sheets.jhp" { colorSwap }

def C: Category(Bool) { setCategory[Bool](fn _ => Bool, fn _ => boolSet) }
def X: SetObject { (Bool, boolSet) }
def swap: Iso(C, false, true) { equivSetIso(X, X, colorSwap) }
def G: Functor.{0, 0, 1, 0}[Bool, SetObject](C, allSets) {
    (fn _ => X, (fn x => fn y => fn h => h, (fn x => refl, fn x => fn y => fn z => fn f => fn g => refl)))
}

theorem change(b: Bool) -> {
    let P = representable(C, true)
    let y = rezkPresented(C, false, P, fst(yonedaIso(C, false, true))(swap))
    let H = rezkExtend.{1, 0}[Bool, SetObject](C, allSets, allSetsUnivalent, G)
    let m = mapArrow.{1, 0, 1, 0}[Rezk(C), SetObject](rezkCompletion(C), allSets, H)
    Path(Bool, m(fst(rezkUnit(C))(true), y, idNat(C, P), b), !b)
} { refl }
```

Run `jbuild test rezk rezk-errors` for the examples and rejection cases.
With matching versions of `jihoop` and `jproof`, `jbuild test rezk-replay`
checks the completion, both extension properties and the computation rules
independently.
