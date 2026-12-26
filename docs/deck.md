# Path families and universal covers

For a point `a` of a type `X`, the family `x ↦ Path(X, a, x)` has a
contractible total space. Each path can shrink to its starting point
while its other endpoint moves. The [deck module](../deck.jhp) uses
this observation to classify families, maps and their paths. The
fibers can have higher paths.

## Evaluation on paths

A rule sending each path out of `a` to a point of the destination
fiber of `P` is determined by its value on `refl`.
[pathYoneda](../topology/contractiblecover.jhp) gives the equivalence.
Its inverse takes a point of `P(a)` and transports it along each path.
Both formulas compute across different universe levels.

```jihoop check
import "@libmath/deck.jhp" *

theorem evaluate(X: Type1, a: X, P: X -> Type, f: (x: X) -> Path(X, a, x) -> P(x))
    -> Path(P(a), fst(pathYoneda.{1, 0}[X](a, P))(f), f(a, refl)) { refl }

theorem extend(X: Type, a: X, P: X -> Type1, z: P(a), b: X, p: Path(X, a, b))
    -> Path(P(b), fst(snd(snd(pathYoneda.{0, 1}[X](a, P))))(z, b, p),
        transport(path i => P(p(i)), z)) { refl }
```

More generally, a map from `F` to `P` over `X` is a section of
`(x,z) ↦ P(x)` over the total space of `F`. If this space contracts,
[centerSections](../foundations/totalspace.jhp) recovers the section
from its value at the center. This gives `totalEvaluation` for any
target family.

## Families represented by paths

Fix a point `z` of `F(a)`. The [path family criterion](../topology/pathfamilies.jhp)
says that the total space of `F` contracts exactly when transport of
`z` identifies paths from `a` to each `x` with points of `F(x)`.
For example, transporting zero on the circle computes winding, and
transporting the empty word on the figure eight reads a reduced word.

```jihoop check
import "@libmath/deck.jhp" *

theorem integers(p: Loops) -> Path(Int, fst(representedFamily(base, Cover, intZero, circleCoverContr, base))(p), winding(p)) {
    refl
}

theorem words(p: EightLoops)
    -> Path(Word, fst(representedFamily(crossing, EightCover, emptyWord, universalCoverContr, crossing))(p), readLoop(p)) {
    refl
}
```

When the base and fibers share a universe, `classifyPathFamilies(X)`
identifies `X` with the type of families with contractible total space.
Its inverse reads the base point of the center. The map sending a point
to its family of outgoing paths is an embedding. Moving the source
along a path `p` and then evaluating at the identity gives the reverse
of `p`.

```jihoop check
import "@libmath/deck.jhp" *

theorem reverseDirection(X: Type1, a: X, b: X, p: Path(X, a, b))
    -> Path(Path(X, b, a), fst(pathFamilyPaths[X](a, b))(path i => fn x => Path(X, p(i), x)), sym(p)) {
    pathFamilyReverse(p)
}
```

## Paths preserving a point

Suppose the total spaces of both `F` and `G` contract. Every map of
families between them commutes with transport. The criterion above
identifies its source and target with the same path space, so the
map is an equivalence on each fiber. Accordingly, `universalIsos`
recovers a fiberwise equivalence from the image of any one point.

For families in the same universe, `universalFamilyPaths` combines
evaluation with univalence. A path from `F` to `G` is determined by
where it transports `z`. Prescribing this image gives a contractible
type of paths equipped with the specified equality. For the universal
cover of the circle, every prescribed integer occurs this way.

```jihoop check
import "@libmath/deck.jhp" *

theorem unique(n: Int)
    -> IsContr(Sigma(p: Path(Circle -> Type, Cover, Cover), Path(Int, transport(path i => p(i, base), intZero), n))) {
    universalPointedPaths(base, Cover, intZero, circleCoverContr, Cover, n, circleCoverContr)
}
```

See also [paths between cyclic covers](cyclic.md#paths-of-cyclic-covers)
for translation by a residue at an arbitrary period.
