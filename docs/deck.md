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

## Maps from the fibers of a function

Given `f : X -> Y` and a family `P` over `Y`, evaluate a map out
of each fiber at `(x, refl)`. This gives a section of `P` pulled back
along `f`. To go back, take `(x, p)` in the fiber at `y` and transport
the value at `x` along `p`. [mapsFromFibers](../topology/fibersections.jhp)
applies `pathYoneda` separately at each `x`.

```jihoop check
import "@libmath/deck.jhp" *

theorem atPoint(X: Type, Y: Type1, f: X -> Y, P: Y -> Type1, g: (y: Y) -> FiberOf(X, Y, f, y) -> P(y), x: X)
    -> Path(P(f(x)), fst(mapsFromFibers.{0, 1, 1}[X, Y](f, P))(g, x), g(f(x), (x, refl))) { refl }

theorem atFiber(X: Type, Y: Type1, f: X -> Y, P: Y -> Type1, h: (x: X) -> P(f(x)), y: Y, t: FiberOf(X, Y, f, y))
    -> Path(P(y), fst(snd(snd(mapsFromFibers.{0, 1, 1}[X, Y](f, P))))(h, y, t),
        transport(path i => P(snd(t)(i)), h(fst(t)))) {
    mapsFromFibersBeta.{0, 1, 1}[X, Y](f, P, h, y, t)
}
```

If the source family models the fibers up to equivalence,
`mapsFromFiberModelAt` identifies the value at every point mapping to
`(x, refl)`. The [cyclic cover calculation](cyclic.md#higher-fibers)
uses this rule for the sheet labelled zero.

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

Use `representedBiInv` when only the inverse laws for this transport
map are needed. [Finite covers](circleclassification.md#the-space-of-finite-covers)
use it to keep transport computable without expanding the inverse
construction at each cover. In [centerFiber](../foundations/totalspace.jhp)
both inverses still compute by transporting back to the center.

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

## The order of deck transformations

A loop `p` of a family acts on each fiber by `deckAt(F, p, a, x)`.
For any family, `deckAtRefl` and `deckAtInverse` give the identity and
inverse laws. The law `deckAtConcat` applies two transformations in
traversal order. The action commutes with transport along paths in
the base by `deckAtAlong`.

When the total space contracts, [universalDeckLoops](../topology/universaldeck.jhp)
decodes `p` as the loop in the base that reaches the same sheet from
a chosen starting point. This is an equivalence of the full loop spaces.

Write `s` for that base loop. To see the action on a sheet reached by
a loop `r`, first apply the deck transformation to the starting point
and then lift `r`. The final sheet is reached by `s` followed by `r`.
Thus each transformation prefixes its own loop, and the second
transformation puts its prefix first.

When base loops form a set, [universalDeckIso](../topology/deckgroup.jhp)
reverses the decoded loop to obtain a group isomorphism in traversal
order. For a small base, `universalDeckPi1` identifies this group with
the fundamental group.

```jihoop check
import "@libmath/deck.jhp" *

theorem general(X: Type1, a: X, F: X -> Type, z: F(a), c: IsContr(Sigma(x: X, F(x))))
    -> Equiv(Path(X -> Type, F, F), Path(X, a, a)) { universalDeckLoops.{1, 0}[X](a, F, z, c) }

theorem fundamental(X: Type, a: X, F: X -> Type, z: F(a), c: IsContr(Sigma(x: X, F(x))), s: IsSet(Path(X, a, a)))
    -> GroupIso(DeckLoops(F), Pi1(X, a), universalDeckGroup(a, F, z, c, s), fundamentalGroup(X, a)) {
    universalDeckPi1(a, F, z, c, s)
}
```

## Integer and word translations

For the circle the [image of zero](../topology/decklabels.jhp) already
defines a group isomorphism. Addition is commutative, so the order of
the two shifts has no effect.

```jihoop check
import "@libmath/deck.jhp" *

theorem move(n: Int, x: Int)
    -> Path(Int, transport(path i => integerShift(n, i, base), x), addInt(n, x)) {
    integerShiftAction(n, x)
}

theorem moveTwice(n: Int, m: Int)
    -> Path(IntegerDeck, integerShift(addInt(n, m)), concat(integerShift(n), Cover, integerShift(m))) {
    integerShiftAdd(n, m)
}
```

At period zero, [cyclicZeroDeckIso](../topology/cyclictranslations.jhp)
identifies the deck group in residue coordinates with the group of
integer shifts. Converting coordinates before or after the shift
gives the same result over every point of the circle.

```jihoop check
import "@libmath/deck.jhp" *

theorem integers(p: CyclicLoops(intZero), t: Circle, x: CyclicCover(intZero, t))
    -> Path(Cover(t), fst(cyclicZero(t))(transport(path i => p(i, t), x)),
        deckAt(Cover, fst(fst(cyclicZeroDeckIso))(p), t, fst(cyclicZero(t))(x))) {
    cyclicZeroDeckAction(p, t, x)
}
```

On the [figure eight](eight.md), lifting a loop appends a word on the
right. A deck transformation adds its word on the left. Acting first
by `A` and then by `B` puts `BA` in front of the starting word.
The words `BA` and `AB` differ even after reduction, so those two
transformations do not commute.

```jihoop check
import "@libmath/deck.jhp" *

theorem prefixAction(w: Word, x: Word)
    -> Path(Word, transport(path i => wordShift(w, i, crossing), x), mulWord(w, x)) {
    wordShiftAction(w, x)
}

theorem composition(x: Word, y: Word)
    -> Path(WordDeck, concat(wordShift(x), EightCover, wordShift(y)), wordShift(mulWord(y, x))) {
    wordShiftConcat(x, y)
}

theorem noncommuting : Path(WordDeck,
    concat(wordShift(generatorA), EightCover, wordShift(generatorB)),
    concat(wordShift(generatorB), EightCover, wordShift(generatorA))) -> Empty { wordDeckOrder }
```

The equivalence `wordDeckLabels` reads the prefix directly. The group
isomorphism `wordDeckIso` reads its inverse. Inversion reverses the
product a second time, restoring traversal order.

```jihoop check
import "@libmath/deck.jhp" *

theorem corrected(p: WordDeck)
    -> Path(Word, fst(fst(wordDeckIso))(p), inverseWord(transport(path i => p(i, crossing), emptyWord))) { refl }

theorem preserveOrder(p: WordDeck, q: WordDeck)
    -> Path(Word, fst(fst(wordDeckIso))(concat(p, EightCover, q)),
        mulWord(fst(fst(wordDeckIso))(p), fst(fst(wordDeckIso))(q))) {
    snd(fst(wordDeckIso))(p, q)
}
```
