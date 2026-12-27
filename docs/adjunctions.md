# Adjunctions and monad algebras

A [monad](monad.md) can arise from different pairs of functors.
The Kleisli category describes computations. The Eilenberg–Moore
category describes how to evaluate them. Both constructions recover
the same monad. Each jihoop example stands alone.

## Transposes and triangles

Suppose `F : C → D` and `G : D → C`. An
[adjunction](../category/adjunction.jhp) supplies natural transformations
$\eta : \mathrm{Id} \Rightarrow GF$ and $\varepsilon : FG \Rightarrow \mathrm{Id}$.
The two triangle identities say that inserting the unit and removing
the counit leaves the original arrow unchanged at each object.

$$
\varepsilon_{Fx} \circ F(\eta_x) = \mathrm{id}_{Fx},
\qquad G(\varepsilon_y) \circ \eta_{Gy} = \mathrm{id}_{Gy}.
$$

A second presentation, `HomAdjunction`, gives an equivalence between
$D(Fx,y)$ and $C(x,Gy)$ natural in both `x` and `y`. For an arrow
$h : Fx \to y$, [transposeAlong](../category/adjunction.jhp) computes
$G(h) \circ \eta_x$. The inverse sends $k : x \to Gy$ to
$\varepsilon_y \circ F(k)$. Naturality and the triangles prove both
round trips. In the [other direction](../category/fromhom.jhp), evaluate
the equivalence at $\mathrm{id}_{Fx}$ to obtain the unit. Apply the inverse
to $\mathrm{id}_{Gy}$ for the counit.

[adjunctionPresentations](../category/adjunctionpath.jhp) proves that
these constructions are inverse on the entire structures. For example,
agreeing on every forward transpose suffices to identify two natural
families of equivalences, since the inverse data and naturality proofs
are propositions. The object and arrow levels of the two categories
can all differ.

```jihoop check
import "@libmath/category.jhp" *

theorem compare[A: Type, B: Type](C: Category(A), D: Category(B),
    F: Functor[A, B](C, D), G: Functor[B, A](D, C))
    -> Equiv(Adjunction[A, B](C, D, F, G), HomAdjunction[A, B](C, D, F, G)) {
    adjunctionPresentations[A, B](C, D, F, G)
}
```

[Products and exponentials](../category/exponential.jhp) give a concrete
example. Fix a set `W`. The transpose of a function `W × X → Y` takes an
`x` and returns the function sending `w` to the value at `(w, x)`.
The unit pairs `w` with `x`. The counit evaluates a function at `w`.

```jihoop check
import "@libmath/category.jhp" *
import "@libmath/foundations/product.jhp" { Prod }
import "@libmath/foundations/sets.jhp" { boolSet }

def bit : SetObject { (Bool, boolSet) }

theorem pack(x: Bool, w: Bool)
    -> Path(Prod(Bool, Bool), fst(fst(exponentialAdjunction(bit)))(bit, x, w), (w, x)) { refl }

theorem apply(h: Bool -> Bool, w: Bool)
    -> Path(Bool, fst(fst(snd(exponentialAdjunction(bit))))(bit, (w, h)), h(w)) { refl }
```

Try switching `(w, x)` to `(x, w)` in `pack`. Both pairs have the same
type, but the endpoints of the path no longer agree. The
[tests](../tests/checks/adjunction.jhp) also reject a natural unit that flips
the Boolean in the product and an invertible family that fails the
postcomposition square.

## Constructing a left adjoint from universal arrows

Suppose only $G:D\to C$ is given. For each $x:C$, choose $Fx:D$ and
$\eta_x:x\to G(Fx)$ such that every $k:x\to Gy$ factors uniquely as
$G(h)\circ\eta_x$. This is a
[`UniversalArrow`](../category/universalarrow.jhp).
The factorization determines the action of $F$ on every $f:x\to x'$.
Factor $\eta_{x'}\circ f$ to obtain $F(f)$. Uniqueness then proves the functor laws.

```jihoop check
import "@libmath/rezk.jhp" *

theorem free[A: Type, B: Type](C: Category(A), D: Category(B), G: Functor[B, A](D, C),
    U: (x: A) -> UniversalArrow[A, B](C, D, G, x)) -> {
    let F = universalLeftAdjoint[A, B](C, D, G, U)
    Adjunction[A, B](C, D, F, G)
} { universalAdjunction[A, B](C, D, G, U) }
```

The unit at $x$ is the supplied $\eta_x$. The counit at $y$ is the
factor of $\mathrm{id}_{Gy}$. Both formulas hold by computation.
If $F$ and a natural unit are already available, `adjunctionByUnit`
uses the same universal property directly.

[Full faithfulness](../category/adjointcriterion.jhp) of the left
adjoint is equivalent to invertibility of the unit. For the forward
direction, lift $\varepsilon_{Fx}$ through $F$. The triangle identities
and naturality make this lift the inverse of $\eta_x$.
Dually the right adjoint is fully faithful exactly when the counit is
invertible. `AdjointEquivalence` packages the adjunction with both
conditions, and `adjointUnitIso` and `adjointCounitIso` recover the
natural isomorphisms.

The [unique functor from sets to the terminal category](../tests/initial_adjunction.jhp)
illustrates the distinction. Its left adjoint selects the empty set.
The unit is invertible, while an inverse to the counit at `Bool` would
give a function `Bool -> Empty`. Run `jihoop test kan/arrows kan/initial`
to check the general construction and the example.

## Recovering a monad from an adjunction

For `F` left adjoint to `G`, [adjunctionMonad](../category/adjunctionmonad.jhp)
uses the endofunctor `GF` and the adjunction unit. Multiplication
$G(\varepsilon_{Fx})$ removes the middle `FG` from `GFGF`. The two triangles
give the unit laws. Naturality of the counit at $\varepsilon_{Fx}$ gives
associativity after applying `G`.

Start instead with a monad `M` on `C`. In the
[Kleisli adjunction](../category/kleisliadjunction.jhp), `kleisliFree`
sends `f` to `η ∘ f`. Its right adjoint `kleisliForget` acts by `bind`.
The two hom-sets are both $C(x, T(y))$, so transposition is the identity.
The composite functor has the original object map. Agreement on arrows
uses the right unit law.

[kleisliRecovery](../category/kleislirecovery.jhp) gives a path from
the induced monad to `M`, including both transformations and all laws.
Project multiplication along this path. An object of `C` stays fixed
along the path, so both endpoints have exactly the same type.

```jihoop check
import "@libmath/category.jhp" *

theorem recoverJoin[O: Type1](C: Category.{1, 0}(O), M: Monad(C), x: O)
    -> Path(Hom(C, monadObj(C, M, monadObj(C, M, x)), monadObj(C, M, x)),
        mu(C, kleisliMonad(C, M), x), mu(C, M, x)) {
    path i => mu(C, kleisliRecovery(C, M, i), x)
}
```

Replacing the proof with `refl` fails. The reconstructed multiplication
extends an identity arrow, so the proof uses the functor identity law
and the identity law in `C`.

## The Eilenberg–Moore category

An [algebra](../category/eilenbergmoore.jhp) for `M` consists of an
object `x` and an action $a : T(x) \to x$ satisfying

$$
a \circ \eta_x = \mathrm{id}_x,\qquad
a \circ \mu_x = a \circ T(a).
$$

The first equation says that a pure value evaluates to itself. The
second equates two ways to evaluate two layers. A map of algebras
$f : (x,a) \to (y,b)$ satisfies $f \circ a = b \circ T(f)$.
These are the arrows of `eilenbergMoore(C, M)`. If `C` has levels
`o, h`, the category of algebras has levels `max(o, h), h`. An object
contains a structure arrow. Each hom-set adds only an equation on
arrows.

The [free algebra](../category/freealgebra.jhp) on `x` is
$(T(x),\mu_x)$. To extend $f : x \to y$ to an algebra map into
$(y,b)$, apply `T` to `f` and then evaluate by `b`. Restricting this
extension to generators recovers `f`. `freeAlgebraUnique` states that
any algebra map with the same restriction is equal to this extension.

```jihoop check
import "@libmath/category.jhp" *

theorem extension[O: Type](C: Category(O), M: Monad(C), x: O, Y: MonadAlgebra(C, M),
    f: Hom(C, x, fst(Y)))
    -> Path(Hom(C, x, fst(Y)), compose(C, x, monadObj(C, M, x), fst(Y),
        eta(C, M, x), fst(freeAlgebraLift(C, M, x, Y, f))), f) {
    freeAlgebraBeta(C, M, x, Y, f)
}

theorem recover[O: Type1](C: Category.{1, 0}(O), M: Monad(C))
    -> Path(Monad(C), eilenbergMooreMonad(C, M), M) {
    eilenbergMooreRecovery(C, M)
}
```

The unit of the free and forgetful adjunction is `η`. The counit
evaluates each algebra by its own action. On the free algebra this
is precisely `μ`. Thus the [recovery path](../category/eilenbergrecovery.jhp)
keeps every object, arrow, unit and multiplication component constant.

### Evaluating a Writer log

A [Writer algebra](../category/writeralgebra.jhp) interprets log entries
by a monoid action. For a Boolean log, `true` records a flip and two
flips cancel. `writerRegular` applies the flip to the previous value.
`writerDiscard` ignores the log. Both extend the identity on pure values,
each into a different algebra.

```jihoop check
import "@libmath/category.jhp" *
import "@libmath/algebra/f2.jhp" { f2Add, xor2 }
import "@libmath/algebra/monoid.jhp" { Monoid, monoidSet }
import "@libmath/data/nat.jhp" { Nat, zero }

def flips : Monoid(Bool) { fst(fst(f2Add)) }
def C : Category(Nat) { writerCategory[Bool, Bool](flips, monoidSet(flips)) }
def M : Monad(C) { writerMonad[Bool, Bool](flips, monoidSet(flips)) }

theorem applyLog(u: Bool, x: Bool)
    -> Path(Bool, fst(freeAlgebraLift(C, M, zero, writerRegular(flips), fn y => y))((u, x)), xor2(u, x)) {
    refl
}
```

Run `jihoop run examples/writer_algebra.jhp`, then add `-- on`. The
[example](../examples/writer_algebra.jhp) extends the identity with
both actions. The [negative tests](../tests/checks/eilenberg_errors.jhp) reject an
action that always turns the lamp on for `true`. Two such actions would
leave a lamp on even when the combined log is empty.

## State by currying

The [product and exponential adjunction](../category/exponential.jhp)
gives [stateMonad(W)](../category/state.jhp) on `allSets`. It maps `X`
to `W → W × X`. If the first computation returns `(w', x)`, Kleisli
composition runs the next computation on `x` in state `w'`. The
[lamp example](../examples/state.jhp) stores a new value and returns
the old one. The flip acts on the new value and preserves the saved result.

```jihoop check
import "@libmath/category.jhp" *
import "@libmath/foundations/product.jhp" { Prod }
import "@libmath/foundations/sets.jhp" { boolSet }

def bit : SetObject { (Bool, boolSet) }
def lamp : Category.{1, 0}(SetObject) { kleisli(allSets, stateMonad(bit)) }
def exchange : Hom(lamp, bit, bit) { fn next => fn old => (next, old) }
def toggle : Hom(lamp, bit, bit) { fn saved => fn state => (!state, saved) }

theorem flipAfterWrite(next: Bool, old: Bool)
    -> Path(Prod(Bool, Bool),
        compose(lamp, bit, bit, bit, exchange, toggle, next, old), (!next, old)) { refl }
```

Run `jihoop run examples/state.jhp` and `jihoop run examples/state.jhp -- on`.
Both runs finish the flip with the lamp off. The last row runs `exchange`
twice, which restores the original state in each run.

## Comparing an adjunction with its algebras

For $F \dashv G$, let `M` be the induced monad. The
[comparison functor](../category/algebracomparison.jhp)
$K : D \to C^M$ sends `y` to the algebra $(Gy, G(\varepsilon_y))$.
The right triangle gives its unit law. Naturality at the counit gives
the multiplication law. `comparisonOnFree` identifies $K \circ F$ with
the free algebra functor. `comparisonForget` identifies $U \circ K$
with `G`, where `U` forgets the algebra action.

For the [state monad](../category/statealgebra.jhp), $K(Y)$ has carrier
`W → Y`. A computation returns a new state and a function. The action
evaluates the function in that new state.

```jihoop check
import "@libmath/category.jhp" *
import "@libmath/foundations/sets.jhp" { boolSet }

def bit : SetObject { (Bool, boolSet) }
def M : Monad(allSets) { stateMonad(bit) }
def E : Category.{1, 0}(MonadAlgebra(allSets, M)) { eilenbergMoore(allSets, M) }

theorem univalent : IsUnivalent(E) { eilenbergMooreUnivalent(allSets, M, allSetsUnivalent) }

theorem readAfterFlip : Path(Bool, algebraAction(allSets, M, stateAlgebra(bit, bit),
    fn w => (!w, fn b => b), false), true) { refl }

theorem full : FullyFaithful.{1, 0, 1, 0}[SetObject, MonadAlgebra(allSets, M)](
    allSets, E, stateComparison(bit)) {
    stateComparisonFullyFaithful(bit, false)
}
```

Why supply an initial state `w₀` to `stateComparisonFullyFaithful`?
Given an algebra map `m : (W → X) → (W → Y)`, recover a function
`X → Y` by sending `x` to `m(fn _ => x, w₀)`. Its action square at
`fn w => (w₀, fn _ => h(w))` proves that this function acts pointwise
on every `h`. For empty `W`, the two constant Boolean maps induce equal
algebra maps, as the [counterexample](../tests/state_comparison.jhp) proves.

### Which algebras come from state evaluation?

Every state algebra admits a [representation](../category/stateclassification.jhp).
On the carrier $X$, write the action as $a$ and set $p_w(x) = a(\lambda v.\,(w,x))$.
The multiplication law implies $p_v(p_w(x)) = p_w(x)$, since the
second write wins. Let $Y$ consist of the common fixed points of all
the maps $p_w$. Each such point $x$ is unchanged by any write.
The two maps between $X$ and $W \to Y$ are

* `stateObserve`, which sends $x$ to $w \mapsto p_w(x)$, and
* `stateAssemble`, which sends $h$ to $a(\lambda w.\,(w,h(w)))$ after
  taking the underlying element of each $h(w)$.

The inverse laws use multiplication and the unit. `stateRepresentation`
gives the algebra isomorphism. [algebraSquarePath](../category/univalentalgebras.jhp)
takes a carrier isomorphism and a commuting action square directly to a
path of algebras. `stateRepresentationTransport` computes transport
along the resulting carrier path as `stateObserve`.

```jihoop check
import "@libmath/category.jhp" *
import "@libmath/foundations/sets.jhp" { boolSet }

def bit : SetObject { (Bool, boolSet) }
def A : MonadAlgebra(allSets, stateMonad(bit)) { stateAlgebra(bit, bit) }

theorem observe(h: Bool -> Bool, v: Bool, w: Bool)
    -> Path(Bool, fst(stateObserve(bit, A, h, v))(w), h(v)) { refl }

theorem assemble(h: Bool -> Bool) -> Path(Bool -> Bool,
    stateAssemble(bit, A, fn v => stateConstant(bit, bit, h(v))), h) { refl }
```

This representation also works for empty $W$. A chosen $w_0$ lets us
recover the original parameter of `stateAlgebra(W, Y)` by evaluating
each fixed function at $w_0$ to obtain its value in $Y$. Hence `stateClassification(W, w₀)`
is an equivalence between the type of sets and the type of state algebras.

For small $W$, [two criteria](../category/stateinhabited.jhp) give
the exact hypothesis. `stateComparisonCriterion` identifies mere
inhabitation `Trunc(fst(W))` with full faithfulness.
`stateObjectCriterion` identifies it with invertibility of the object map.
Both converses use the same test parameter $Y = \lVert W \rVert$.
The function $w \mapsto |w|$ is fixed by all writes. The object inverse
recovers an element of $Y$ from that invariant. Full faithfulness
instead lifts the algebra map that returns this function on every
input, producing a function from `Bool` to $Y$.

### Paths of algebras

If `C` is univalent, so is [its category of algebras](../category/univalentalgebras.jhp).
An isomorphism preserves the action if its forward arrow does. Inverting
the action square gives the corresponding equation for its inverse.
The square supplies the dependent path of actions along the underlying
object path. [univalentByLift](../category/embedding.jhp) gives both
round trips, using that the forgetful functor detects equality of
arrows and equality of paths. [Slice categories](../category/univalentslice.jhp)
use the same argument.

`setAlgebraTransport` computes transport of elements for any monad on sets.
For Boolean states and results, changing the result by negation
transports `h` to `fn w => !h(w)`. Negating the input instead would
read a different state. The [negative tests](../tests/checks/eilenberg_errors.jhp)
reject that map as an algebra morphism.

## Kleisli arrows as maps of free algebras

A Kleisli arrow $f : x \to M y$ gives a map between the free algebras
on $x$ and $y$. Its underlying arrow is `bind(C, M, x, y, f)`. Restricting
it to the generators recovers $f$, so every map between these algebras
comes from a unique Kleisli arrow.

```jihoop check
import "@libmath/category.jhp" *

theorem embedding[O: Type](C: Category(O), M: Monad(C)) ->
    FullyFaithful[O, MonadAlgebra(C, M)](
        kleisli(C, M), eilenbergMoore(C, M), freeAlgebraEmbedding(C, M)) {
    freeAlgebraFullyFaithful(C, M)
}
```

Given $F \dashv G$ with $M = GF$, the
[Kleisli comparison](../category/kleislicomparison.jhp)
$L : \mathrm{Kl}(M) \to D$ sends $x$ to $Fx$ and $f$ to
$\varepsilon_{Fy} \circ F(f)$. This is exactly the inverse transpose,
which explains why $L$ is fully faithful.

* `kleisliComparisonFree` identifies $L \circ \text{kleisliFree}$ with $F$.
* `kleisliComparisonForget` identifies $G \circ L$ with `kleisliForget`.
* [kleisliFactor](../category/kleisliadjunction.jhp) writes $f$ as a
  pure lift followed by the Kleisli counit at $y$. Once the object map
  is fixed to $F$, the images of these two kinds of arrows determine
  $L$ uniquely by `kleisliComparisonUnique`.

Now follow $L$ by the comparison $K : D \to C^M$ from the previous
section. [comparisonTriangle](../category/kleisliembedding.jhp)
gives a path of functors from $K \circ L$ to `freeAlgebraEmbedding`.
On objects the path is constant. On arrows it records how applying
$G$ to the inverse transpose gives `bind`.

### When is the Kleisli category univalent?

The free Kleisli functor leaves objects unchanged. If `C` is univalent,
[the criterion](../category/univalentkleisli.jhp) says that
$\mathrm{Kl}(M)$ is univalent precisely when each Kleisli isomorphism
comes from a unique isomorphism in `C` by pure lifting.
`identityKleisliUnivalent` proves this for the identity monad.

For Boolean state, `exchange` is its own inverse. Every pure lift
preserves the incoming state. With input `true` and state `false`,
`exchange` writes `true`. The path `p` below would identify a pure
lift with `swap`, giving a path from `false` to `true`.

```jihoop check
import "@libmath/category.jhp" *
import "@libmath/foundations/decidable.jhp" { boolApart }
import "@libmath/foundations/empty.jhp" { Empty }
import "@libmath/foundations/sets.jhp" { boolSet }

def bit : SetObject { (Bool, boolSet) }
def M : Monad(allSets) { stateMonad(bit) }
def K : Category.{1, 0}(SetObject) { kleisli(allSets, M) }
def exchange : Hom(K, bit, bit) { fn next => fn old => (next, old) }
def swap : Iso(K, bit, bit) { (exchange, (exchange, (refl, refl))) }

theorem notUnivalent : IsUnivalent(K) -> Empty {
    fn U => {
        let lifts = fst(kleisliUnivalenceCriterion(allSets, M, allSetsUnivalent))(U)
        let p = snd(snd(lifts(bit, bit)))(swap)
        boolApart(false, path i => fst(fst(p(i))(true, false)))
    }
}
```

In the algebra category, the image of `swap` yields a loop of the free
algebra on `bit`. [Transport along its carrier path](../tests/kleisli_swap.jhp)
sends a computation `h` to `fn w => (snd(h(w)), fst(h(w)))`. The
constant computation returning `(false, true)` moves, so the loop
differs from `refl`.

## How unique is an adjoint?

Suppose `G` and `J` are both right adjoint to `F`. Transpose the counit
$\varepsilon^G_y : FGy \to y$ using the adjunction with `J`. This gives
a map $\alpha_y : Gy \to Jy$. It is the unique map satisfying
$\varepsilon^J_y \circ F(\alpha_y) = \varepsilon^G_y$.
The components form a [natural isomorphism](../category/rightadjoint.jhp).
Exchanging the two adjunctions gives its inverse.

If `C` is [univalent](univalence.md#univalent-categories), the comparison
gives a path in the type of pairs $(G, F \dashv G)$. The equation above
supplies a dependent path of counits. The corresponding equation
$\alpha_{Fx} \circ \eta^G_x = \eta^J_x$ supplies one for the units.
[rightAdjointProp](../category/univalentadjunctions.jhp) uses both
paths to identify the pairs. The dual result for left adjoints follows
by [reversing arrows](../category/oppositeadjunction.jhp).

```jihoop check
import "@libmath/category.jhp" *
import "@libmath/foundations/proposition.jhp" { IsProp }

theorem oneRight[A: Type, B: Type](C: Category(A), D: Category(B), U: IsUnivalent(C),
    F: Functor[A, B](C, D)) -> IsProp(RightAdjoint[A, B](C, D, F)) {
    rightAdjointProp[A, B](C, D, U, F)
}

theorem oneLeft[A: Type, B: Type](C: Category(A), D: Category(B), V: IsUnivalent(D),
    G: Functor[B, A](D, C)) -> IsProp(LeftAdjoint[A, B](C, D, G)) {
    leftAdjointProp[A, B](C, D, V, G)
}
```

What if both functors stay fixed? Consider `Bool × -` and `Bool → -`.
The [swap example](../tests/adjoint_swap.jhp) replaces the unit by
$x \mapsto (w \mapsto (\neg w, x))$ and the counit by
$(w,h) \mapsto h(\neg w)$. Each triangle negates the input twice.
The two units disagree at `false`, so the two adjunction structures
are distinct. When the right adjoint may vary, the path of pairs
projects to a loop of the exponential functor. Evaluating this loop
at `Bool` sends `h` to `fn w => h(!w)` by transport. Apply it to the
identity at `false` to distinguish the loop from reflexivity.

## Classifying the choices

Fix a reference adjunction $F \dashv G$. For any `J`, the comparison
above extends to an [equivalence](../category/adjunctioniso.jhp)

$$
\mathrm{Adjunction}(F,J) \simeq \mathrm{NaturalIso}(G,J).
$$

The inverse postcomposes each transpose with the given isomorphism.
This proves `adjunctionSet` for every fixed pair of functors. If `C`
is univalent, `adjunctionPaths` identifies the choices with paths from
`G` to `J` in the functor category.

Take `F = W × -` and `J = V → -` on sets. By [Yoneda](yoneda.md) applied
to the opposite category, every natural isomorphism from `W → -` to
`V → -` acts by precomposition with a unique equivalence `e : V ≃ W`.
Consequently [productAdjunctions](../category/exponentialisos.jhp)
classifies all adjunctions between these two functors. In the structure
built by `productAdjunctionBy`, the unit pairs `e(v)` with `x` and the
counit evaluates at `e⁻¹(w)`. For any structure, `productAdjunctionRead`
recovers `e(v)` as the first coordinate of the unit applied to any `x`.

For `W = V = Bool` there are exactly two choices. Evaluate the
permutation at `false` to distinguish them.

```jihoop check
import "@libmath/category.jhp" *
import "@libmath/foundations/equivalence.jhp" { composeEquiv }
import "@libmath/foundations/sets.jhp" { boolSet }
import "@libmath/topology/boolaut.jhp" { boolPermutation, boolPermutations }

def bit : SetObject { (Bool, boolSet) }
def choices : Equiv(ProductAdjunction(bit, bit), Bool) {
    composeEquiv[ProductAdjunction(bit, bit), Equiv(Bool, Bool), Bool](
        productAdjunctions(bit, bit), boolPermutations)
}

theorem usual : Path(Bool, fst(choices)(exponentialAdjunction(bit)), false) { refl }
theorem flip : Path(Bool, fst(choices)(productAdjunctionBy(bit, bit, boolPermutation(true))), true) { refl }
```

The [parameter tests](../tests/product_adjunctions.jhp) also construct
a choice for two different presentations of a two-element set and rule
out a choice for `W = One` and `V = Bool`.
