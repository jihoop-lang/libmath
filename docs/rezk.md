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
- `rezkPathAction` identifies transport of $h:z\to x$ along the path of
  $d:x\cong y$ with the composite $d\circ h$.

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

## Colimits weighted by presheaves

To extend a diagram $G:C\to E$ to all merely representable presheaves,
we need to determine its value without choosing a representative.
A [weighted cocone](../category/weighted.jhp) at $t:E$ has one leg
$\ell_x(h):Gx\to t$ for every $h:P(x)$. For $f:x\to y$ and $h:P(y)$,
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

Run `jbuild test weighted rezk rezk-errors` for the constructions and rejection
cases. With matching versions of `jihoop` and `jproof`, use
`jbuild test weighted-replay rezk-replay` to verify the general criterion, univalence
of the completion, the embedding and the two-label calculation independently.
