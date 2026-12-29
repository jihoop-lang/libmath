# Categories and the Yoneda lemma

A natural transformation from `Hom(−, a)` to a presheaf `P` is determined
by what it does to the identity of `a`. The [Yoneda lemma](../category/yoneda.jhp)
gives an equivalence

$$
\operatorname{Nat}(\operatorname{Hom}(-,a),P)
\simeq P(a).
$$

The forward map evaluates a transformation $\alpha$ at $\mathrm{id}_a$.
The inverse takes $u\in P(a)$ and sends each arrow $f:x\to a$ to
$P(f)(u)$. Try [changing the wiring](https://jihoop-lang.github.io/libmath/?lang=en&example=yoneda#playground)
and watch the two lamps change places.

Check the proof and run the [two-lamp example](../examples/yoneda.jhp)
from the repository root.

```sh
jihoop check category/yoneda.jhp
jihoop run examples/yoneda.jhp
```

```text
identity    on   off
swap        off  on
both left   on   on
both right  off  off
```

There are two sockets. A wiring assigns each lamp to a socket.
The program saves the two states seen with the identity wiring, then
uses the inverse of the equivalence to compute all four rows.

Each jihoop snippet below stands alone. Save one as `demo.jhp`
and run `jihoop check demo.jhp`.

## Arrows and restriction

[Category.{o, h}(O)](../category/category.jhp) describes a category with
`O` in `Type.{o}` and hom-sets in `Type.{h}`. Write `Category(O)` when
both levels are zero. The object type can have higher
paths, and there is no requirement that isomorphisms correspond to paths
of objects. In the terminology of homotopy type theory this is a
precategory.

For `f : x → y` and `g : y → z`, `compose(C, x, y, z, f, g)` means
`g ∘ f`. The paths `idThen`, `thenId` and `catAssoc` express the category
laws in that order of arguments. [Functor](../category/functor.jhp) packages
an object map, an arrow map and proofs that identities and composition
are preserved. `Functor.{a, u, b, v}` takes the two levels of the source,
then those of the target. `FunctorOn` fixes the object map first.

A [presheaf](../category/presheaf.jhp) assigns a set `sections(C, P, x)`
to each object. The third level in `Presheaf.{o, h, v}(C)` specifies the
universe of those sets. An arrow `f : x → y` acts backwards by restriction.
Writing this operation as `P(f)`, we have `P(g ∘ f) = P(f) ∘ P(g)`.
For the representable presheaf `Y(a) = Hom(−, a)`, restriction takes
`h : y → a` to `h ∘ f : x → a`.

`setValued` presents a presheaf as a functor from `opCategory(C)` to
`allSets`. `fromSetFunctor` recovers the pointwise laws by applying each
path of functions to a section. `asTransformation` and `asNatTrans` do
the same for natural transformations. The inverse laws in
`presheafEquiv` and `natTransEquiv` all hold by computation.

```jihoop check
import "@libmath/category/category.jhp" { Category, Hom, compose }
import "@libmath/category/presheaf.jhp" { restrict }
import "@libmath/category/yoneda.jhp" { representable }

theorem precompose[O: Type](C: Category(O), x: O, y: O, a: O,
    f: Hom(C, x, y), h: Hom(C, y, a))
    -> Path(Hom(C, x, a), restrict(C, representable(C, a), x, y, f, h),
        compose(C, x, y, a, f, h)) { refl }
```

## Recovering every component

For a transformation $t$ and a section $u$, the two maps are

$$
\begin{aligned}
\operatorname{eval}(t) &= t_a(\mathrm{id}_a),\\
\operatorname{lift}(u)_x(f) &= P(f)(u).
\end{aligned}
$$

A value `t : NatTrans(C, Y(a), P)` pairs the component functions
`fst(t)` with a naturality proof `snd(t)`. The forward map
`yonedaEval` returns `tₐ(idₐ)`. For a section `u : P(a)`, the inverse
`yonedaLift` sends `f : x → a` to `P(f)(u)`. Its naturality follows
from the composition law for restriction.

```jihoop check
import "@libmath/category/category.jhp" { Category, Hom, catId }
import "@libmath/category/presheaf.jhp" { NatTrans, Presheaf, restrict, sections }
import "@libmath/category/yoneda.jhp" { representable, yoneda, yonedaEta }

theorem classify[O: Type](C: Category(O), a: O, P: Presheaf(C))
    -> Equiv(NatTrans(C, representable(C, a), P), sections(C, P, a)) {
    yoneda(C, a, P)
}

theorem recover[O: Type](C: Category(O), a: O, P: Presheaf(C),
    t: NatTrans(C, representable(C, a), P), x: O, f: Hom(C, x, a))
    -> Path(sections(C, P, x), restrict(C, P, x, a, f, fst(t)(a, catId(C, a))), fst(t)(x, f)) {
    path i => fst(yonedaEta(C, a, P, t, i))(x, f)
}
```

- `yonedaBeta` restricts a section along the identity and applies `restrictId`.
- `yonedaEta` uses naturality at `f` and `idₐ` to obtain
  `P(f)(tₐ(idₐ)) = tₓ(idₐ ∘ f) = tₓ(f)`. The lemma `natExt` turns
  these equalities into a path between the complete transformations.
  The proof fields agree because paths in each set of sections form
  a proposition.

The equivalence itself is natural in both arguments.
`yonedaNaturalObject` identifies restriction along `f : a → b` with
precomposition by `Y(f)`. `yonedaNaturalPresheaf` shows that applying
a transformation `P → Q` commutes with evaluation. The inverse satisfies
the corresponding equations in `yonedaLiftNaturalObject` and
`yonedaLiftNaturalPresheaf`. For the covariant form, use
`yoneda(opCategory(C), a, P)` with `P : Presheaf(opCategory(C))`.

## Why naturality matters

In the example, the category has one object and all functions
`Bool → Bool` as arrows. The transformation sends a wiring `h` to
`neg ∘ h`. Changing it to `h ∘ neg` gives the same answer at the
identity. The constant left wiring separates the two choices.
Here is a proof that the second rule cannot be natural.

```jihoop check
import "@libmath/category/category.jhp" { Category, catId, setCategory }
import "@libmath/category/presheaf.jhp" { Components, Naturality, Presheaf }
import "@libmath/category/yoneda.jhp" { representable }
import "@libmath/foundations/decidable.jhp" { boolApart }
import "@libmath/foundations/empty.jhp" { Empty }
import "@libmath/foundations/sets.jhp" { boolSet }
import "@libmath/foundations/unit.jhp" { One, star }

def C : Category(One) { setCategory[One](fn x => Bool, fn x => boolSet) }
def Y : Presheaf(C) { representable(C, star) }
def wrong : Components(C, Y, Y) { fn x => fn h => fn b => h(!b) }

theorem impossible(p: Naturality(C, Y, Y, wrong)) -> Empty {
    boolApart(true, path i => p(star, star, fn b => false, catId(C, star), i, false))
}
```

## The Yoneda embedding

For `P = Y(b)`, the inverse map sends an arrow `g : a → b` to
postcomposition by `g`. The resulting equivalence `yonedaHom` and the
functor `yonedaEmbedding` share this arrow map. `yonedaFullyFaithful`
proves it has both inverse laws at every pair of objects.

`presheafCategory` takes a family of presheaves and admits all natural
transformations between them. `yonedaEmbedding` uses the family indexed
by `a ↦ Y(a)`. The same action on arrows gives `yonedaFunctor` into
`allPresheaves`, whose objects are the presheaves themselves. For a
small category the latter has objects in `Type1` and arrows in `Type`.

```jihoop check
import "@libmath/category/category.jhp" { Category }
import "@libmath/category/functor.jhp" { FullyFaithful }
import "@libmath/category/presheaf.jhp" { Presheaf, allPresheaves }
import "@libmath/category/yoneda.jhp" { yonedaFunctor, yonedaFunctorFullyFaithful }

theorem embedding[O: Type](C: Category(O))
    -> FullyFaithful.{0, 0, 1, 0}[O, Presheaf(C)](C, allPresheaves(C), yonedaFunctor(C)) {
    yonedaFunctorFullyFaithful(C)
}
```

More generally, `yoneda(C, a, P)` takes a presheaf with values in the
same universe as the hom-sets. See the [example for sections](geometry.md#the-zariski-topology-and-its-structure-sheaf)
where all three levels are one.

For example, take the [group category](../category/groupcategory.jhp) on the
integers and the additive group of the field of two elements. Signed
parity gives a natural transformation between their representables.

```jihoop check
import "@libmath/algebra/f2.jhp" { f2Add }
import "@libmath/algebra/group.jhp" { Group }
import "@libmath/algebra/intgroup.jhp" { integerGroup }
import "@libmath/algebra/parity.jhp" { oddInt, parityHom }
import "@libmath/category/category.jhp" { Category }
import "@libmath/category/groupcategory.jhp" { groupCategory }
import "@libmath/category/presheaf.jhp" { NatTrans }
import "@libmath/category/yoneda.jhp" { representable, yonedaEval, yonedaHom }
import "@libmath/data/integer.jhp" { Int }

type Index = Z | Bit
def A(x: Index) -> Type { match x { Z => Int, Bit => Bool } }
def G(x: Index) -> Group(A(x)) { match x { Z => integerGroup, Bit => fst(f2Add) } }
def C : Category(Index) { groupCategory(A, G) }

def reduce : NatTrans(C, representable(C, Z), representable(C, Bit)) {
    fst(yonedaHom(C, Z, Bit))(parityHom)
}

theorem readBack(z: Int) -> Path(Bool, fst(yonedaEval(C, Z, representable(C, Bit), reduce))(z),
    oddInt(z)) { refl }
```

The [jihoop tests](../tests/yoneda.jhp) also restrict predicates along
this homomorphism. [CheckYoneda.agda](../tests/CheckYoneda.agda) proves
the two inverse laws, naturality and full faithfulness independently
in safe Cubical Agda. See [independent checks](tests.md#independent-mathematical-checks)
for the command and the limits of this comparison.

## Isomorphic representables

Suppose `Y(x)` and `Y(y)` are naturally isomorphic. Evaluate the forward
transformation at the identity of `x` and the backward one at the identity
of `y`. These two arrows are inverse. The equivalence `yonedaIso(C, x, y)`
packages this construction and its inverse, postcomposition in each direction.

```jihoop check
import "@libmath/category.jhp" { Category, Hom, Iso, allPresheaves, catId, representable, yonedaIso }

theorem recover[O: Type](C: Category(O), x: O, y: O,
    d: Iso(allPresheaves(C), representable(C, x), representable(C, y)))
    -> Path(Hom(C, x, y), fst(fst(snd(snd(yonedaIso(C, x, y))))(d)), fst(fst(d))(x, catId(C, x))) {
    refl
}
```

The argument works for every fully faithful functor. `reflectIso` lifts
the two arrows using fullness. Faithfulness then reflects their two
inverse laws. In `fullyFaithfulIso`, the round trips follow from equality
of the forward arrows alone. The proof `catIsoExt` uses uniqueness of the
inverse and the fact that every hom type is a set.

`coreCategory(C)` keeps all the objects of `C` and takes `Iso(C, x, y)`
as its hom type. Every such arrow is invertible by `coreInverse`.
`forgetCore` sends it to its forward map, and `coreFunctor` restricts
any functor to the cores. See [the two directions and a Boolean swap](../tests/category_iso.jhp).

### Products of automorphisms and loops

[Endomorphisms](../category/automorphisms.jhp) of an object form the
monoid `endomorphismMonoid(C, x)`. Taking the same construction in the
core gives `automorphismGroup(C, x)`. Multiplication applies the left
factor first. Any functor induces a group homomorphism `automorphismMap`.
For a fully faithful functor, `fullyFaithfulAut` makes this a group
isomorphism. For Yoneda its inverse evaluates a natural automorphism
at the identity, just as `yonedaIso` does.

In a univalent category the paths from `x` to itself already form a set.
The group isomorphism `objectLoopIso(C, U, x)` sends concatenation in
`objectLoopGroup(C, U, x)` to composition. Its inverse computes by
`isoToPath`. The product laws also hold for different endpoints.

```jihoop check
import "@libmath/category.jhp" { Category, IsUnivalent, Iso, isoCompose, isoToPath, isoToPathCompose }
import "@libmath/foundations/cubical.jhp" { concat }

theorem join[O: Type](C: Category(O), U: IsUnivalent(C), x: O, y: O, z: O,
    d: Iso(C, x, y), e: Iso(C, y, z))
    -> Path(Path(O, x, z), isoToPath(C, U, x, z, isoCompose(C, x, y, z, d, e)),
        concat(isoToPath(C, U, x, y, d), z, isoToPath(C, U, y, z, e))) {
    isoToPathCompose(C, U, x, y, z, d, e)
}
```

For [pairs of Booleans](../tests/automorphisms.jhp), swapping the two
bits and then toggling the first sends $(a,b)$ to $(\neg b,a)$. Reversing
the order gives $(b,\neg a)$. Transport of $(0,0)$ distinguishes the
two loops. Run `jihoop test categorical_replay/automorphisms` with
matching versions of `jihoop` and `jproof` to check the proof independently.

### Paths between representables

For a fully faithful functor $F$ between univalent categories,
[`fullyFaithfulPaths`](../category/embedding.jhp) proves that applying the functor
to a path of objects gives an equivalence on path types. Its inverse
reads the isomorphism of the target path, reflects it along $F$, and
uses univalence in the source. The comparison `mapIdToIso` shows that
this inverse works for the usual path action $p \mapsto F \circ p$.

The [category of presheaves](../category/univalentpresheaves.jhp) is
univalent on any base. `presheafIsoAt` evaluates an isomorphism on the
sections over one object. [functorIsoPath](../category/univalentfunctors.jhp)
uses these component isomorphisms and their naturality squares to
construct a path of set-valued functors. Reading it back as a path of
presheaves gives `presheafIsoPath`. For the inverse laws, `presheafPathExt`
shows that two presheaf paths agree if they induce the same functions
on sections. Applying `fullyFaithfulPaths` to Yoneda now identifies
paths in a univalent category with paths of its representables.

```jihoop check
import "@libmath/category.jhp" { Category, IsUnivalent, Presheaf, representable, yonedaPaths }

theorem action[O: Type](C: Category(O), U: IsUnivalent(C), x: O, y: O, p: Path(O, x, y))
    -> Path(Path(Presheaf(C), representable(C, x), representable(C, y)),
        fst(yonedaPaths(C, U, x, y))(p), path i => representable(C, p(i))) {
    refl
}
```

In [the Boolean example](../tests/yoneda_paths.jhp), negation induces
a loop of the presheaf represented by `Bool`. When only the inverse
of univalence is needed, call [presheafIsoPath](../category/univalentpresheaves.jhp)
directly on the natural isomorphism. It computes the same path as
`isoToPath` with `allPresheavesUnivalent`. Transporting a section
$f : X \to \mathsf{Bool}$ along the loop gives $x \mapsto \neg f(x)$
by `presheafIsoAction`.

To read the original permutation back, apply the inverse of
`yonedaPaths`. It evaluates the loop's action on the identity section.
Transport around the recovered loop of sets computes by `refl`.

```jihoop check
import "@libmath/category.jhp" *
import "@libmath/foundations/sets.jhp" { boolSet }
import "@libmath/topology/sheets.jhp" { colorSwap }

def X : SetObject { (Bool, boolSet) }
def Y : Presheaf.{1, 0, 0}(allSets) { representable(allSets, X) }
def swap : Iso(allSets, X, X) { equivSetIso(X, X, colorSwap) }
def loop : Path(Presheaf.{1, 0, 0}(allSets), Y, Y) {
    presheafIsoPath.{1, 0, 0}(allSets, Y, Y, fst(yonedaIso(allSets, X, X))(swap))
}

theorem recoverSwap(b: Bool) -> {
    let e = yonedaPaths(allSets, allSetsUnivalent, X, X)
    let p = fst(snd(snd(e)))(loop)
    Path(Bool, transport(path i => fst(p(i)), b), !b)
} { refl }
```

With matching versions of `jihoop` and `jproof` on `PATH`, run
`jihoop test categorical_replay/yoneda_paths`. The
[check](../tests/checks/categorical_replay.jhp) also verifies the round trip for
arbitrary objects, keeping the object and arrow universes independent.

### Restricting the objects

[`fullSubcategory(C, P)`](../category/full.jhp) takes pairs $(x,p)$ with
$p : P(x)$ as objects and keeps all arrows between them.
`fullInclusionFullyFaithful` follows because the inclusion acts by the
identity on each hom type. When each $P(x)$ is a proposition,
`subtypePathEquiv` also recovers paths of pairs from paths of objects.
Consequently `fullSubcategoryUnivalent` lifts univalence of $C$.
[Inhabited sets](../tests/univalent_categories.jhp) give an example in
which the two witnesses at the ends of the lifted path differ.

For a contravariant functor such as [the spectrum](affine.md#paths-of-coordinate-rings),
`isoOppositeEquiv` views an isomorphism from $x$ to $y$ as one from $y$
to $x$ in the opposite category. To keep the endpoints in their original
order, `oppositeIsos` takes the inverse first.

## Paths of functors

The objects of `functorCategory(C, D)` are functors, and its arrows are
natural transformations. `composeTransformation` composes components in
`D` and pastes their naturality squares. `evaluationFunctor` at an object
`x` returns the value of a functor or the component of a transformation
at `x`.

An isomorphism in this category is a `NaturalIso`. To construct one with
`naturalIso`, give a natural transformation and an inverse with both
triangle laws for each component. The inverse components are natural by
`inverseSquare`. Conversely, `naturalIsoAt` evaluates a natural isomorphism
at any object. `naturalIsoPointwise` packages both directions as an equivalence.

If the target category is [univalent](univalence.md#univalent-categories),
`functorCategoryUnivalent` makes the functor category univalent as well.
For example, naturally isomorphic set-valued diagrams determine a path.

```jihoop check
import "@libmath/category.jhp" { Category, Functor, NaturalIso, SetObject, allSets, allSetsUnivalent, naturalIsoPath }

theorem diagramPath[O: Type](C: Category(O),
    F: Functor.{0, 0, 1, 0}[O, SetObject](C, allSets),
    G: Functor.{0, 0, 1, 0}[O, SetObject](C, allSets),
    d: NaturalIso.{0, 0, 1, 0}[O, SetObject](C, allSets, F, G))
    -> Path(Functor.{0, 0, 1, 0}[O, SetObject](C, allSets), F, G) {
    naturalIsoPath.{0, 0, 1, 0}[O, SetObject](C, allSets, allSetsUnivalent, F, G, d)
}
```

The proof first turns each component into an object path.
`homPathEquiv` identifies dependent paths of arrows with commuting
squares, so naturality supplies the arrow part of `functorPath`.
`naturalIsoPathBeta` and `naturalIsoPathEta` prove both round trips.

In the [Boolean example](../tests/functor_category.jhp), the source has
one object and every function on Booleans as an arrow. One diagram uses
each function unchanged. The other acts by `b ↦ !f(!b)`. Negation
intertwines the two actions. In the resulting path of diagrams, transport
moves `true` to `false` and carries each arrow to its conjugate.
