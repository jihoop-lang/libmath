# 주기와 배중률

원의 모든 연결 덮개에는 [안정자](circlemoduli.md)가 있습니다. 이 ℤ의
부분군을 언제나 수 하나로 나타낼 수 있을까요? 그럴 수 있다는
[명제](../../topology/circleprincipality.jhp)는 작은 명제에 대한 배중률과
동치입니다. 양수는 시트 수를 나타내고 0은 보편 덮개를 나타냅니다.

```jihoop check
import "@libmath/deck.jhp" *

theorem allPeriods : Equiv(ExcludedMiddle, (C: ConnectedCircleCovers)
    -> Sigma(n: Nat, Mere(Path(Circle -> Type, fst(C), CyclicCover(Above(n)))))) {
    circlePrincipality
}
```

여기서 `Mere`는 순환 덮개로 가는 경로의 존재만 요구합니다. 경로 자체를
고르면 시트까지 하나 지정할 수 있기 때문입니다. 이 동치의 정방향 사상은
`ExcludedMiddle`을 명시적으로 입력받습니다. 아래에서 부분군이나 덮개
하나에 대해 보이는 결과들은 구성적으로 증명합니다.

## 생성원 찾기

`IntegerGenerator(H)`는 자연수 `n`과 H가 nℤ라는 증명으로 이루어집니다.
그런 수가 둘 있으면 서로를 나누므로 두 수는 같습니다.
[integerGeneratorCriterion](../../algebra/intgenerator.jhp)은 이 유일한
생성원을 찾기 위해 두 가지 판정을 요구합니다.

1. 각 정수 `z`가 H에 속하는가?
2. H에 양수가 하나라도 있는가?

```jihoop check
import "@libmath/deck.jhp" *

theorem criterion(H: Subgroups(integerGroup))
    -> Equiv(IntegerGenerator(H), Prod((z: Int) -> Decidable(fst(H)(z)), Decidable(HasPositiveMember(H)))) {
    integerGeneratorCriterion(H)
}
```

양수 원소가 없다면 음수 원소도 없습니다. 부호를 바꾸면 양수가 되기
때문입니다. 따라서 H는 영부분군입니다. 양수 원소가 있다면 그 수를
상한으로 두고 [탐색](../../data/natsearch.jhp)하여 가장 작은 양수 원소를
찾습니다. 이 수가 H를 생성합니다. H의 임의의 원소를 이 수로 나눈
나머지는 H에 속하면서 이 수보다 작으므로 0이어야 합니다.
[같은 증명](../../algebra/firstmultiple.jhp)을 시트가 처음 제자리로
돌아오는 양의 회전 수에도 적용합니다.

생성원이 유일하므로 양수 원소가 존재한다는 사실만 있어도 됩니다.
아래에서는 짝수들의 부분군에 대해 상한으로 6을 주면 2가 계산됩니다.
인덱스 `k`는 양수 `k + 1`을 나타냅니다.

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

## 덮개 판별하기

부호가 있는 법 `m`이 주어지면 안정자와 mℤ를 비교합니다.
[이 판정법](../../topology/circleperiod.jhp)은 0에도 적용됩니다.
안정자의 음이 아닌 생성원과 덮개의 주기 사이의 대응은 계산으로
수 자체를 보존합니다. 생성원의 타입은 `Type1`에, `CirclePeriod(C)`는
`Type2`에 속합니다. 주기의 유일성을 증명하는 `circlePeriodProp`은
[propOfEquiv](../../foundations/proposition.jhp)를 써서 서로 다른 우주
사이에 명제성을 옮깁니다.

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

## 명제 판정하기

작은 명제 P가 주어지면 “`z`가 0이 아니면 P가 성립한다”라는 조건으로
[부분군](../../algebra/intprincipality.jhp)을 정의합니다. 덧셈에 대해
닫혀 있는지 확인하려면 합이 0이 아니라고 가정합니다. 첫 번째 항이
0이면 두 번째 항이 0이 아니고, 그렇지 않으면 첫 번째 항이 0이
아닙니다. 어느 쪽이든 P를 얻습니다.

1이 이 부분군에 속한다는 명제는 P와 동치입니다. 생성원을 알면 나눗셈으로
소속 여부를 판정할 수 있으므로 이 부분군의 생성원으로 P를 판정할 수
있습니다. 역으로 배중률을 가정하면 모든 부분군에 대해 앞의 두 판정을
할 수 있습니다.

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

이 부분군의 잉여류 덮개로 옮기면 주기로 P를 판정할 수 있습니다.
P의 증명이 있으면 주기는 1이고 반증이 있으면 주기는 0입니다.
P를 변수로 남겨 둬도 두 값 모두 계산됩니다.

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
