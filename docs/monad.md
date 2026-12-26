# Monads and Kleisli composition

The [Writer example](../examples/monad.jhp) returns two things from each
button press. The value tracks whether the number of flips is odd.
The log is a command to run on a lamp. Try it with the lamp initially
off, then on.

```sh
jihoop check category/monad.jhp
jihoop check category/kleisli.jhp
jihoop run examples/monad.jhp
jihoop run examples/monad.jhp -- on
```

The first run prints

```text
start off
buttons      lamp  flips
on   flip    off   odd
flip on      on    odd
flip flip    off   even
on   off     off   even
```

The first two rows have the same flip count. Their logs differ because
turning the lamp on and then flipping it leaves it off, while flipping
it and then turning it on leaves it on. Two flips restore the initial
state, so the third row changes when you pass an argument.

Each jihoop snippet below stands alone. Save one as `demo.jhp` and
run `jihoop check demo.jhp`.

## A unit and a multiplication

The object and arrow levels of a [category](yoneda.md#arrows-and-restriction)
`C : Category.{o, h}(O)` can differ. In the same two levels,
[Monad(C)](../category/monad.jhp) packages an endofunctor `T : C → C`, two
natural transformations and three laws. The unit `η : Id ⇒ T` puts a
value into one layer of `T`. Multiplication `μ : T ∘ T ⇒ T` flattens two
layers into one. The components at `x` are `eta(C, M, x)` and
`mu(C, M, x)`.

For every arrow `f : x → y`, naturality gives

$$
\begin{aligned}
T(f)\circ\eta_x &= \eta_y\circ f,\\
T(f)\circ\mu_x &= \mu_y\circ T(T(f)).
\end{aligned}
$$

[Transformation](../category/functor.jhp) pairs a family of components with
its naturality proof. The first equation gives the square for the unit.
`unitSquare` proves that both paths from `x` to `T(y)` give the same arrow.

Read each path in the order of the arguments to `compose`. In jihoop,
`compose(C, x, y, z, f, g)` means `g ∘ f`.

```jihoop check
import "@libmath/category/category.jhp" { Category, Hom, compose }
import "@libmath/category/monad.jhp" { Monad, eta, monadMap, monadObj, monadUnit }

theorem unitSquare[O: Type](C: Category(O), M: Monad(C), x: O, y: O, f: Hom(C, x, y))
    -> Path(Hom(C, x, monadObj(C, M, y)),
        compose(C, x, monadObj(C, M, x), monadObj(C, M, y), eta(C, M, x), monadMap(C, M, x, y, f)),
        compose(C, x, y, monadObj(C, M, y), f, eta(C, M, y))) {
    snd(monadUnit(C, M))(x, y, f)
}
```

The second square is `snd(monadMultiplication(C, M))(x, y, f)`.
The three laws are paths of arrows at every object.

| Proof | Equation | Meaning |
| --- | --- | --- |
| `monadLeftUnit` | μ(x) ∘ η(T x) = id(T x) | Adding an outer layer and flattening does nothing. |
| `monadRightUnit` | μ(x) ∘ T(η(x)) = id(T x) | Adding an inner layer and flattening does nothing. |
| `monadAssoc` | μ(x) ∘ μ(T x) = μ(x) ∘ T(μ(x)) | Either way of flattening three layers gives the same result. |

For the identity monad, both transformations have identity components.
The two unit proofs use the category's identity law. Both sides of the
associativity equation are the very same composite.

```jihoop check
import "@libmath/category/category.jhp" { Category, Hom, catId }
import "@libmath/category/monad.jhp" { eta, identityMonad }

theorem trivialUnit[O: Type](C: Category(O), x: O)
    -> Path(Hom(C, x, x), eta(C, identityMonad(C), x), catId(C, x)) { refl }
```

## From multiplication to bind

For a computation `f : x → T y`, its [Kleisli extension](../category/kleisli.jhp)
`bind(C, M, x, y, f)` is the arrow `f* = μᵧ ∘ T(f) : T x → T y`.
Mapping `f` gives a second layer. Multiplication combines the layers.

| Proof | Equation |
| --- | --- |
| `unitBind` | f* ∘ ηₓ = f |
| `bindUnit` | (ηₓ)* = id(T x) |
| `bindBind` | g* ∘ f* = (g* ∘ f)* |

The first proof moves the unit past `f` by naturality and applies
`monadLeftUnit`. The second is `monadRightUnit`. For the third, `muBind`
uses naturality of multiplication and `monadAssoc` to show that
`g* ∘ μᵧ = (g*)*`. Functoriality then gives the result.

The category `kleisli(C, M)` keeps the objects of `C`. Its arrows
from `x` to `y` are computations `x → T y`, its identity is `ηₓ`, and
composing `f` followed by `g` gives `g* ∘ f`. The three extension laws
prove the category laws. For example, the following path inserts an
identity computation before `f`.

```jihoop check
import "@libmath/category/category.jhp" { Category, Hom, compose }
import "@libmath/category/kleisli.jhp" { kleisli, unitBind }
import "@libmath/category/monad.jhp" { Monad, eta, monadObj }

theorem start[O: Type](C: Category(O), M: Monad(C), x: O, y: O, f: Hom(C, x, monadObj(C, M, y)))
    -> Path(Hom(C, x, monadObj(C, M, y)),
        compose(kleisli(C, M), x, x, y, eta(C, M, x), f), f) {
    unitBind(C, M, x, y, f)
}
```

## Writer for any monoid

Take a [monoid](algebra.md) of logs `W` with product `·` and identity
`e`, and a set `A` of values. [Writer](../category/writer.jhp) uses a small
category indexed by natural numbers. Its objects are the sets
`A`, `W × A`, `W × (W × A)`, and so on, with all functions between
them. Moving to the next index adds a log. This family stays closed
under `T` without needing a small type of all sets.

When $f(a)=(v,b)$ the operations are given by

$$
\begin{aligned}
T(g)(w,a) &= (w,g(a)),\\
\eta(a) &= (e,a),\\
\mu(u,(v,a)) &= (u\cdot v,a),\\
\operatorname{bind}(f)(u,a) &= (u\cdot v,b).
\end{aligned}
$$

The monad proofs apply the two unit laws and associativity of the
monoid to the log, keeping the value fixed. The outer log comes first.
The example uses the monoid of functions on booleans with product
`f · g = g ∘ f`. No commutativity assumption is needed.

Here is another choice. Use Boolean conjunction to record whether
every step succeeded. A failed step leaves the combined log false
even if the next step succeeds.

```jihoop check
import "@libmath/algebra/f2.jhp" { f2Mul }
import "@libmath/category/category.jhp" { Category }
import "@libmath/category/kleisli.jhp" { bind }
import "@libmath/category/monad.jhp" { Monad }
import "@libmath/category/writer.jhp" { writerCategory, writerMonad }
import "@libmath/data/nat.jhp" { Nat, zero }
import "@libmath/foundations/product.jhp" { Prod }
import "@libmath/foundations/sets.jhp" { boolSet }

def C : Category(Nat) { writerCategory[Bool, Bool](f2Mul, boolSet) }
def M : Monad(C) { writerMonad[Bool, Bool](f2Mul, boolSet) }
def step(b: Bool) -> Prod(Bool, Bool) { (true, !b) }

theorem remember(b: Bool) -> Path(Prod(Bool, Bool),
    bind(C, M, zero, zero, step, (false, b)), (false, !b)) { refl }
```

The [jihoop tests](../tests/monad.jhp) project the three monad laws
back to equations on logs. A [counterexample](../tests/monad_bad.jhp)
shows why two unit laws alone do not suffice. [CheckMonad.agda](../tests/CheckMonad.agda)
independently checks Kleisli composition and Writer in safe Cubical
Agda. See [independent checks](tests.md#independent-mathematical-checks)
for the command and scope.

## Adjunctions and transposes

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
[tests](../tests/adjunction.jtest) also reject a natural unit that flips
the Boolean in the product and an invertible family that fails the
postcomposition square.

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
