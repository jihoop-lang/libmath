# Circle covers and subgroups of ℤ

Pick a sheet over the base point of a connected circle cover. Which
signed walks return to that sheet? The answer is a subgroup of ℤ.
Every subgroup occurs, and it determines the cover together with its
chosen sheet. Use [deck.jhp](../deck.jhp) for this classification.

## Read the subgroup

A `ConnectedCircleCovers` value consists of a family over the circle, a
proof that its reference fiber is a set and a proof that the total
space has exactly one component. In `MarkedCircleCovers` you also
specify a sheet over `base`. The forward map of
[circleSubgroups](../topology/circleclassification.jhp) computes
membership of an integer `z` as a path from the endpoint of the
`z`-turn walk to that chosen sheet.

```jihoop check
import "@libmath/deck.jhp" *

theorem classify : Equiv(MarkedCircleCovers, Subgroups(integerGroup)) { circleSubgroups }

theorem read(C: MarkedCircleCovers, z: Int)
    -> Path(Type, fst(fst(circleSubgroups)(C))(z), TurnFixed(z, fst(fst(C)), snd(C))) { refl }
```

The zero walk returns by constant transport. Following two return
walks gives another. Reversing a return walk also returns. These laws
give [turnSubgroup](../topology/turnsubgroup.jhp) even for a
disconnected family. Connectedness enters when we reconstruct the
entire family.

[Subgroups](../algebra/subgroups.jhp) of any small group form a set.
Two subgroups are equal exactly when each contains the other.
The classification therefore makes the marked covers a set too.

## Build the cover

Given `H`, take the cosets ℤ/H as sheets over `base`. The loop adds
the class of one, so a walk of `z` turns takes the zero coset to
the class of `z`. The [kernel of the projection](../algebra/groupkernel.jhp)
recovers membership in `H` from the path back to zero.

```jihoop check
import "@libmath/deck.jhp" *

theorem build(H: Subgroups(integerGroup), t: Circle)
    -> Path(Type, fst(fst(fst(snd(snd(circleSubgroups)))(H)))(t), CosetCover(H, t)) { refl }

theorem returnTest(H: Subgroups(integerGroup), z: Int)
    -> Equiv(TurnFixed(z, CosetCover(H), cosetSheet(H, intZero)), fst(H)(z)) {
    cosetReturn(H, z)
}
```

On representatives the [rotation](../topology/cosetrotation.jhp)
and its inverse compute by `up` and `down`. To identify the entire
equivalence with right translation, including its inverse laws, use
`cosetRotationRight`. For `IntMod(d)` use `residueRotationRight(d)`.

```jihoop check
import "@libmath/deck.jhp" *

theorem advance(H: Subgroups(integerGroup), z: Int)
    -> Path(CosetCover(H, base), fst(cosetRotation(H))(cosetSheet(H, z)), cosetSheet(H, up(z))) { refl }

theorem retreat(H: Subgroups(integerGroup), z: Int)
    -> Path(CosetCover(H, base), fst(fst(snd(cosetRotation(H))))(cosetSheet(H, z)), cosetSheet(H, down(z))) { refl }
```

In the other direction, start with `P` and its chosen sheet `r`. Two
walks reach the same sheet precisely when their difference belongs
to the [stabilizer](../topology/turnsubgroup.jhp) of `r`. This gives
an injection from the cosets to the reference fiber. Connectedness
of the total space makes it surjective. The injection commutes with
a single turn, so it extends to an equivalence over the entire circle.

```jihoop check
import "@libmath/deck.jhp" *

theorem onTurns(P: Circle -> Type, s: IsSet(P(base)), r: P(base),
    c: BasedConnected(Sigma(t: Circle, P(t)), (base, r)), z: Int)
    -> Path(P(base), fst(cosetModel(P, s, r, c, base))(cosetSheet(turnSubgroup(P, s, r), z)),
        turnOrbit(P, r, z)) { refl }
```

[Univalence for pointed families](../foundations/pointfamily.jhp)
turns this equivalence into the return path for the classification.
The mark matters. After forgetting it, a cover can have many
[automorphisms](circleclassification.md#the-space-of-finite-covers).
The [unmarked classification](circlemoduli.md) retains the entire
torsor of sheets over each subgroup.

## Rotate the cover

If `H` is the stabilizer, the [deck group](../topology/turndeck.jhp)
is ℤ/H. A coset represented by `z` acts by pulling back the family
along a rotation of `z` turns. Its action at `base` is transport along
that walk, on every sheet. Equal cosets act identically because
[evaluation at the marked sheet](circleclassification.md#regular-covers)
is an equivalence. Adding representatives composes the rotations.

```jihoop check
import "@libmath/deck.jhp" *

theorem deckGroup(P: Circle -> Type, s: IsSet(P(base)), r: P(base),
    c: BasedConnected(Sigma(t: Circle, P(t)), (base, r)))
    -> GroupIso.{0, 1}(Cosets(integerGroup, fst(turnSubgroup(P, s, r))), DeckLoops(P),
        turnQuotient(turnSubgroup(P, s, r)), turnDeckGroup(P, s)) {
    turnDeckIso(P, s, r, c)
}

theorem representative(P: Circle -> Type, s: IsSet(P(base)), r: P(base),
    c: BasedConnected(Sigma(t: Circle, P(t)), (base, r)), z: Int)
    -> Path(DeckLoops(P), fst(fst(turnDeckIso(P, s, r, c)))(cosetSheet(turnSubgroup(P, s, r), z)),
        circleTransportDeck(P, turns(z))) { refl }
```

## Recover a period

The classification needs no decision procedure for subgroup
membership. If you do have a generator `m`, the
[coset cover](../topology/cosetcover.jhp) at `mℤ` reduces to
`CyclicCover(m)` by computation. Zero gives the universal cover.
The subgroups generated by −2 and 2 agree. Inclusions reverse
divisibility since `mℤ` lies in `nℤ` exactly when `n` divides `m`.
The [generator criterion](circleperiod.md#find-a-generator) also
works for a subgroup specified by a predicate.

```jihoop check
import "@libmath/deck.jhp" *

theorem generated(m: Int) -> Path(Circle -> Type, CosetCover(multiplesSubgroup(m)), CyclicCover(m)) { refl }

theorem reverseTwo : Path(Subgroups(integerGroup), multiplesSubgroup(Below(suc(zero))), multiplesSubgroup(intTwo)) {
    fst(snd(snd(multiplesEquality(Below(suc(zero)), intTwo))))(refl)
}

theorem universal(t: Circle) -> Equiv(CosetCover(multiplesSubgroup(intZero), t), Cover(t)) { cyclicZero(t) }

theorem divisibility(m: Int, n: Int)
    -> Equiv(SubgroupInclusion(integerGroup, multiplesSubgroup(m), multiplesSubgroup(n)), IntDivides(n, m)) {
    multiplesInclusion(m, multiplesSubgroup(n))
}
```

[ExactTurnPeriod](../topology/principalturn.jhp) says exactly that
the stabilizer is `mℤ`. For a connected cover with a mere count of
`n` sheets the [finite calculation](circleclassification.md#the-space-of-finite-covers)
gives this equality with generator `n`, without selecting a numbering.

```jihoop check
import "@libmath/deck.jhp" *

theorem returns(m: Int, P: Circle -> Type, s: IsSet(P(base)), r: P(base))
    -> Equiv(ExactTurnPeriod(m, P, r), Path(Subgroups(integerGroup), turnSubgroup(P, s, r), multiplesSubgroup(m))) {
    exactTurnSubgroup(m, P, s, r)
}

theorem counted(n: Nat, P: Circle -> Type, h: Trunc(Equiv(Slot(n), P(base))), s: IsSet(P(base)), r: P(base),
    c: BasedConnected(Sigma(t: Circle, P(t)), (base, r)))
    -> Path(Subgroups(integerGroup), turnSubgroup(P, s, r), multiplesSubgroup(Above(n))) {
    fst(exactTurnSubgroup(Above(n), P, s, r))(snd(snd(finiteCircleModel(n, P, h, r, c))))
}
```
