# libmath documentation

This manual uses the original Jihoop 0.30 syntax. To work with the `.jhl`
modules, use the [Jihoop 0.32 guide](https://github.com/jihoop-lang/libmath/blob/main/LAMBDA.md).

Start with the [mathematics library](math.md) to check your first proof
and find modules under `@libmath/`. Edit the examples online or
install [Jihoop 0.30.0](https://github.com/jihoop-lang/jihoop/releases/tag/v0.30.0)
to check them locally.
From this repository, run `export JIHOOP_DOCS="$PWD/docs"` to browse the manual
with `jihoop doc math` and search it with `jihoop search Yoneda`.

## Start here

- [Mathematics library](math.md) groups the modules under `@libmath/`
  by subject and shows how to check proofs that use them.
- [Library reference](api.md) lists public declarations and their source locations.

## Foundations and types

- [Proving univalence](univalence.md) relates equivalences between types to paths in a universe.
- [Loops in the universe](universe.md) computes permutations and classifies double covers.
- [Coverings and frame torsors](coverings.md) classifies covers by monodromy
  and computes sections, components and fundamental groups.
- [Cyclic covers of the circle](cyclic.md) relates signed degree to
  deck groups, divisibility, lifts and paths of families.
- [Recognizing cyclic covers](circleclassification.md) recovers the period
  and classifies paths to an arbitrary family.
- [Circle covers and subgroups of ℤ](circlesubgroups.md) reconstructs a
  marked connected cover from its return times and computes its deck group.
- [Connected circle covers without a chosen sheet](circlemoduli.md)
  classifies each component by torsors for the quotient group.
- [Maps of connected circle covers](covermaps.md) recovers a map
  from the image of a single sheet and an inclusion of stabilizers.
- [Periods and excluded middle](circleperiod.md) finds the least
  generator and explains when a period can be assigned to every cover.
- [Path families and universal covers](deck.md) recovers maps and paths of families
  by evaluating at one point.
- [Higher inductive types](hit.md) covers cells, induction, winding numbers,
  and the equivalence between a torus and a pair of circles.
- [Mutual and indexed families](families.md) covers simultaneous induction,
  length-indexed vectors, the double cover and indexed identity types.
- [Nested recursion](nested.md) covers folds and induction over trees
  with children in user-defined containers.
- [Inductive-inductive types](inductive.md) covers contexts, typed terms
  and interpretation of one family over another.
- [Set truncation and quotients](quotients.md) explains how recursive
  path fields identify parallel paths, how to descend operations to
  classes and why ℤ/2ℤ is isomorphic to the additive group of 𝔽₂.

## Mathematics

- [Transfinite cardinals](cardinal.md) numbers pairs of naturals, constructs a
  missing sequence, and compares aleph and beth numbers through iterated limits.
- [Groups, rings and fields](algebra.md) covers group univalence, the
  fundamental groups of the circle, torus and sphere, and the field
  of two elements.
- [The figure eight](eight.md) derives its free fundamental group,
  decides equality of loops and computes the map to the torus.
- [Monodromy](classifying.md) classifies pointed maps into K(G, 1)
  by homomorphisms from the fundamental group and computes first cohomology.
- [Second delooping](delooping.md) constructs K(A, 2) for an abelian group
  and recovers the group from squares with constant edges.
- [Categories and the Yoneda lemma](yoneda.md) reconstructs a natural
  transformation from its value at the identity and proves that the
  Yoneda embedding is fully faithful.
- [Rezk completion](rezk.md) turns isomorphisms into paths while
  retaining the different actions of those paths on sections.
- [Pointwise left Kan extensions](kan.md) builds a functor out of weighted
  colimits and computes the extension of a set from one point.
- [Monads and Kleisli composition](monad.md) derives the laws of `bind`
  and builds a Writer monad from any monoid.
- [Adjunctions and monad algebras](adjunctions.md) recovers a monad from
  two adjunctions and classifies the adjunctions between products and exponentials.
- [Algebraic geometry and schemes](geometry.md) builds the Zariski
  spectrum, local rings, the structure sheaf, affine charts and morphisms.
- [Recovering affine coordinates](affine.md) recovers functions on
  distinguished opens and interprets equations as closed subschemes.
- [Gluing schemes along open immersions](gluing.md) constructs a scheme
  from two charts, its maps and its ring of global functions.
- [Differentials and tangent spaces](differential.md) computes directions
  at a crossing using polynomials, dual numbers and Kähler differentials.
- [De Rham cohomology and the Hodge filtration](derham.md) compares closed
  and exact forms, constructs products and computes the first two pages.
- [The projective line and Čech cohomology](projective.md) computes the
  Hodge table on two affine charts and reads the top class by its residue.
- [Line bundles and global sections](bundles.md) constructs a line bundle
  from two frames and computes the sections of each twist.
- [Twists and residue duality on the projective line](twists.md) computes
  all twists on the two charts and proves that the pairing is perfect.
- [Derived algebraic geometry](derived.md) constructs homotopy modules,
  simplicial structure sheaves and resolved tensor products. Examples
  include a square-zero extension and a derived self-intersection.
- [Simplicial polynomial algebras](resolution.md) builds the functorial
  polynomial construction for ordinary and simplicial inputs.
- [The cotangent complex](cotangent.md) recovers Kähler differentials,
  computes first homology for split quotients and fills positive cycles
  for polynomial algebras.
- [Derived Hodge pages](hodge.md) follows the conormal class through two
  differentials and computes the third page for polynomial algebras.

## Verification

- [Checking the proofs](tests.md) covers individual modules, examples and independent Agda checks.

## Programs to read

| Source | What to look for |
| --- | --- |
| [groups](../examples/modules/groups.jhp) | Apply one parameterized module to integers and bits |
| [univalence.jhp](../examples/univalence.jhp) | Transport between two different runtime representations |
| [tactics.jhp](../examples/tactics.jhp) | Proving that a traffic light returns to its starting color after three ticks |
| [circle.jhp](../examples/circle.jhp) | A double cover that exchanges two values on each turn |
| [winding.jhp](../examples/winding.jhp) | Signed counts for four loops in the circle |
| [torus.jhp](../examples/torus.jhp) | Two winding numbers from a path of groups |
| [eight.jhp](../examples/eight.jhp) | Reducing words with a cancellation table computed from paths |
| [grove.jhp](../examples/grove.jhp) | Trees and forests with a size index |
| [sheets.jhp](../examples/sheets.jhp) | Transport in an indexed double cover |
| [orientation.jhp](../examples/orientation.jhp) | Changing the sign of a winding number along a loop of groups |
| [f2.jhp](../examples/f2.jhp) | Addition and multiplication in a checked field |
| [scheme.jhp](../examples/scheme.jhp) | Gluing functions on the two charts of Spec(𝔽₂ × 𝔽₂) |
| [node.jhp](../examples/node.jhp) | Tangent vectors at the crossing of two lines and on each axis |
| [differential.jhp](../examples/differential.jhp) | An explicit nonzero first cohomology class over dual numbers |
| [plane.jhp](../examples/plane.jhp) | Classes of two-forms with two square-zero variables |
| [projective.jhp](../examples/projective.jhp) | Residues of overlap forms on the projective line |
| [shift.jhp](../examples/shift.jhp) | The action of two idempotents on π₁ of a square-zero extension |
| [cardinal.jhp](../examples/cardinal.jhp) | Flipping diagonal bits to construct a missing row |
| [derived.jhp](../examples/derived.jhp) | The differential and homotopy classes of a derived self-intersection |
| [yoneda.jhp](../examples/yoneda.jhp) | Reconstructing the states of two lamps for every wiring |
| [state.jhp](../examples/state.jhp) | Storing and restoring a lamp's state with the State monad |
| [writer_algebra.jhp](../examples/writer_algebra.jhp) | Applying or ignoring the same log in two Writer algebras |
| [monad.jhp](../examples/monad.jhp) | Combining lamp commands in order with the Writer monad |
| [rose.jhp](../examples/rose.jhp) | Folding a list of child trees at each node |
| [context.jhp](../examples/context.jhp) | Interpreting a function whose result type depends on its input |
