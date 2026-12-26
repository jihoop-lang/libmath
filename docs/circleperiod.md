# Periods and excluded middle

Every connected circle cover has a [stabilizer](circlemoduli.md).
Can we always replace that subgroup of ℤ by a single number? The
[answer](../topology/circleprincipality.jhp) is equivalent to excluded
middle for small propositions. A positive number counts the sheets.
Zero represents the universal cover.

```jihoop check
import "@libmath/deck.jhp" *

theorem allPeriods : Equiv(ExcludedMiddle, (C: ConnectedCircleCovers)
    -> Sigma(n: Nat, Mere(Path(Circle -> Type, fst(C), CyclicCover(Above(n)))))) {
    circlePrincipality
}
```

Here `Mere` asks only for the existence of a path to the cyclic
model. Choosing an actual path could also select a sheet.
`ExcludedMiddle` is an explicit input to the forward direction of the
equivalence. The results below for an individual subgroup or cover are
constructive.

## Find a generator

`IntegerGenerator(H)` consists of a natural number `n` and a proof
that H equals nℤ. Two such numbers divide one another, so they are
equal. To find this unique generator,
[integerGeneratorCriterion](../algebra/intgenerator.jhp) asks for
two decisions.

1. For each integer `z`, does `z` belong to H?
2. Does H contain any positive integer?

```jihoop check
import "@libmath/deck.jhp" *

theorem criterion(H: Subgroups(integerGroup))
    -> Equiv(IntegerGenerator(H), Prod((z: Int) -> Decidable(fst(H)(z)), Decidable(HasPositiveMember(H)))) {
    integerGeneratorCriterion(H)
}
```

If there is no positive member, negating a negative member would
produce one, so H is the zero subgroup. Otherwise use a positive
witness as a bound and [search](../data/natsearch.jhp) for the
first positive member. It generates H. Indeed, the remainder on
dividing any member by this first one belongs to H and is smaller,
so it vanishes. [The same proof](../algebra/firstmultiple.jhp)
handles the first positive return of a sheet.

A mere positive witness suffices because the generator is unique.
The example below supplies 6 as the upper bound for the even
integers. The search computes 2. Index `k` represents the positive
number `k + 1`.

```jihoop check
import "@libmath/deck.jhp" *
import "@libmath/algebra/intdecide.jhp" { decideIntDivides }

def evenPositive : HasPositiveMember(multiplesSubgroup(intTwo)) {
    let H = multiplesSubgroup(intTwo)
    let two = suc(suc(zero))
    let five = suc(suc(suc(two)))
    let six = Above(suc(five))
    let h = inc(FiberOf(Int, Int, mulInt(intTwo), six), (Above(suc(two)), refl))
    inc(Sigma(k: Nat, positiveMember(H, k)), (five, h))
}

theorem leastEven : Path(Nat, fst(findIntegerGenerator(multiplesSubgroup(intTwo), decideIntDivides(intTwo),
    proved(HasPositiveMember(multiplesSubgroup(intTwo)), evenPositive))), suc(suc(zero))) { refl }
```

## Test a cover

For a specified signed modulus `m`, compare the stabilizer with mℤ.
[This test](../topology/circleperiod.jhp) also applies at zero. The
nonnegative generators of the stabilizer correspond to periods of
the cover, preserving the number by computation. The generator lives
in `Type1` and `CirclePeriod(C)` in `Type2`. The proof of uniqueness
in `circlePeriodProp` uses [propOfEquiv](../foundations/proposition.jhp)
to transfer propositionality across these levels.

```jihoop check
import "@libmath/deck.jhp" *

theorem given(C: ConnectedCircleCovers, m: Int)
    -> Equiv(Path(Subgroups(integerGroup), circleStabilizer(C), multiplesSubgroup(m)),
        Mere(Path(Circle -> Type, fst(C), CyclicCover(m)))) {
    circleCyclicAt(C, m)
}

theorem generate(C: ConnectedCircleCovers)
    -> Equiv(IntegerGenerator(circleStabilizer(C)), CirclePeriod(C)) {
    circlePeriodGenerator(C)
}

theorem period(C: ConnectedCircleCovers, n: Nat, h: Path(Subgroups(integerGroup), circleStabilizer(C),
    multiplesSubgroup(Above(n)))) -> Path(Nat, fst(fst(circlePeriodGenerator(C))((n, h))), n) { refl }
```

## Recover a decision

Given a small proposition P, define a [subgroup](../algebra/intprincipality.jhp)
by the condition “if `z` is nonzero then P holds”. To check closure
under addition, suppose the sum is nonzero. If the first summand
is zero then the second is nonzero, and otherwise the first is
nonzero. Either way we obtain P.

Membership at 1 is equivalent to P. A generator makes membership
decidable by divisibility, so a generator for this subgroup decides
P. Conversely, excluded middle supplies both decisions for every
subgroup.

```jihoop check
import "@libmath/deck.jhp" *

theorem principal : Equiv(ExcludedMiddle, (H: Subgroups(integerGroup)) -> IntegerGenerator(H)) {
    integerPrincipality
}

theorem readAtOne(P: Type, s: IsProp(P)) -> Equiv(fst(truthSubgroup(P, s))(intOne), P) {
    truthAtOne(P, s)
}

theorem condition(P: Type, s: IsProp(P)) -> Equiv(IntegerGenerator(truthSubgroup(P, s)), Decidable(P)) {
    truthGenerator(P, s)
}
```

Pass to the coset cover of this subgroup. Its period decides P.
A proof of P gives period 1, and a refutation gives period 0. Both
values compute even with P left as a variable.

```jihoop check
import "@libmath/deck.jhp" *

theorem readDecision(P: Type, s: IsProp(P))
    -> Equiv(CirclePeriod(cosetRepresentative(truthSubgroup(P, s))), Decidable(P)) {
    truthCoverPeriod(P, s)
}

theorem singleton(P: Type, s: IsProp(P), p: P)
    -> Path(Nat, fst(fst(snd(snd(truthCoverPeriod(P, s))))(proved(P, p))), suc(zero)) { refl }

theorem universal(P: Type, s: IsProp(P), n: P -> Empty)
    -> Path(Nat, fst(fst(snd(snd(truthCoverPeriod(P, s))))(refuted(P, n))), zero) { refl }
```
