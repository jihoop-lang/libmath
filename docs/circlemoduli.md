# Connected circle covers without a chosen sheet

Take a two-sheeted connected cover. Either sheet can serve as the
origin, and walking around the circle exchanges them. Forget the
origin and the exchange survives as a loop in the space of covers.

The [classification](../topology/circlemoduli.jhp) records both the
subgroup H of return times and the set of sheets with its free,
transitive action of ℤ/H. Such a set is a torsor. Write K(ℤ/H, 1)
for the type of these torsors. All the examples use [deck.jhp](../deck.jhp).

```jihoop check
import "@libmath/deck.jhp" *

theorem classify : Equiv(ConnectedCircleCovers,
    Sigma(H: Subgroups(integerGroup), K1(Cosets(integerGroup, fst(H)), turnQuotient(H)))) {
    circleModuli
}

theorem sheets(C: ConnectedCircleCovers)
    -> Path(Type, torsorSet(turnQuotient(circleStabilizer(C)), snd(fst(circleModuli)(C))), fst(C)(base)) { refl }
```

## Determine the component

The [marked classification](circlesubgroups.md) reads H from one
sheet. All sheets have the same return times. Indeed, every sheet is
reachable from the first, and integer turns commute. Consequently
[circleStabilizer](../topology/circlestabilizer.jhp) needs only the
mere existence of a sheet. It returns a subgroup even when no least
positive return time is known.
See [periods and excluded middle](circleperiod.md) for the conditions
under which this subgroup has a nonnegative generator.

Two covers lie in the same component exactly when their stabilizers
are equal. Any invariant with values in a set factors uniquely through
the stabilizer. The target set can live in a larger universe.

```jihoop check
import "@libmath/deck.jhp" *

theorem components(C: ConnectedCircleCovers, D: ConnectedCircleCovers)
    -> Equiv(Path(Subgroups(integerGroup), circleStabilizer(C), circleStabilizer(D)),
        Mere(Path(ConnectedCircleCovers, C, D))) {
    sameCircleCover(C, D)
}

theorem invariant(B: Type2, s: IsSet(B)) -> Equiv(Subgroups(integerGroup) -> B, ConnectedCircleCovers -> B) {
    circleCoverUniversal.{2}[B](s)
}
```

Here `Mere` records existence alone. For a full path, fix a sheet
`x` of the source. Along with equality of stabilizers, specify its
image in the target. The [forward map](../topology/circlecoverpaths.jhp)
computes that image by transport. Each path space is a set.
For [arbitrary maps over the circle](covermaps.md), the corresponding
condition on stabilizers is inclusion.

The same argument applies to other families. Use
[projectionPathsFrom](../foundations/totalspace.jhp) to lift a path
from a chosen starting point. To factor invariants through a set
of representatives, [componentFactor](../foundations/reflection.jhp)
requires only that mere equality with a representative eliminates
into propositions at the level of the target set.

```jihoop check
import "@libmath/deck.jhp" *

theorem atSheet(C: ConnectedCircleCovers, x: fst(C)(base), D: ConnectedCircleCovers)
    -> Equiv(Path(ConnectedCircleCovers, C, D),
        Prod(fst(D)(base), Path(Subgroups(integerGroup), circleStabilizer(C), circleStabilizer(D)))) {
    connectedCoverPaths(C, x, D)
}

theorem read(C: ConnectedCircleCovers, x: fst(C)(base), D: ConnectedCircleCovers, p: Path(ConnectedCircleCovers, C, D))
    -> Path(fst(D)(base), fst(fst(connectedCoverPaths(C, x, D))(p)), transport(path i => fst(p(i))(base), x)) {
    refl
}

theorem oneType : IsGroupoid(ConnectedCircleCovers) { connectedCoverGroupoid }
```

## Recover a component

Fix H. The type `CircleCoversAt(H)` includes a proof that the
stabilizer is H. The [action on the sheets](../topology/turntorsor.jhp)
of the coset of `z` computes as a walk of `z` signed turns. Any
chosen sheet identifies this torsor with the regular one. The space
of such marked covers contracts by the marked classification, so
the [torsor criterion](../topology/torsorcriterion.jhp) identifies the
whole component with K(ℤ/H, 1).

```jihoop check
import "@libmath/deck.jhp" *

theorem atStabilizer(H: Subgroups(integerGroup))
    -> Equiv(CircleCoversAt(H), K1(Cosets(integerGroup, fst(H)), turnQuotient(H))) {
    circleDelooping(H)
}

theorem motion(H: Subgroups(integerGroup), D: CircleCoversAt(H), z: Int, x: fst(fst(D))(base))
    -> Path(fst(fst(D))(base), torsorAct(turnQuotient(H), fst(circleDelooping(H))(D), cosetSheet(H, z), x),
        turnOrbit(fst(fst(D)), x, z)) { refl }

theorem marked(H: Subgroups(integerGroup)) -> IsContr(Sigma(D: CircleCoversAt(H), fst(fst(D))(base))) {
    markedCircleAtContr(H)
}
```

## Count sheets

For positive `n`, a [count of the sheets](circleclassification.md)
determines the stabilizer nℤ. Conversely, each choice of origin
identifies the sheets with the residues modulo `n`. The count asks
only for the existence of a numbering, so the choice disappears.
[Both directions](../topology/finitecomponent.jhp) preserve the
underlying family.

```jihoop check
import "@libmath/deck.jhp" *

theorem classifyFinite(n: Nat, h: Path(Nat, n, zero) -> Empty)
    -> Equiv(FiniteCircleCovers(n), K1(IntMod(Above(n)), intModGroup(Above(n)))) {
    finiteCircleDelooping(n, h)
}

theorem finiteComponent(n: Nat, h: Path(Nat, n, zero) -> Empty)
    -> Equiv(FiniteCircleCovers(n), CircleCoversAt(multiplesSubgroup(Above(n)))) {
    finiteCircleAtSubgroup(n, h)
}

theorem action(n: Nat, h: Path(Nat, n, zero) -> Empty, C: FiniteCircleCovers(n), z: Int, x: fst(C)(base))
    -> Path(fst(C)(base), torsorAct(intModGroup(Above(n)), fst(finiteCircleDelooping(n, h))(C),
        intMod(Above(n), z), x), turnOrbit(fst(C), x, z)) { refl }
```

A zero modulus gives the [universal cover](cyclic.md). Its stabilizer
is trivial and the sheets are indexed by all integers. There is no
connected cover with zero sheets. The inverse of a proposed
classification at sheet count zero would give one by evaluating
at the regular torsor.

```jihoop check
import "@libmath/deck.jhp" *

theorem trivialStabilizer : Equiv(CircleCoversAt(multiplesSubgroup(intZero)), K1(IntMod(intZero), intModGroup(intZero))) {
    circleDelooping(multiplesSubgroup(intZero))
}
```

```jihoop check
import "@libmath/deck.jhp" *

theorem noSheets(e: Equiv(FiniteCircleCovers(zero), K1(IntMod(intZero), intModGroup(intZero)))) -> Empty {
    let C = fst(snd(snd(e)))(kBase(intModGroup(intZero)))
    finiteCirclePositive(zero, fst(C), fst(snd(C)), snd(snd(C)), refl)
}
```
