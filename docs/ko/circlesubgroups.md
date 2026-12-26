# 원 덮개와 ℤ의 부분군

전체 공간이 연결된 원 덮개에서 기준점 위의 시트를 하나 고릅니다.
정방향과 역방향을 부호로 구분하면 몇 바퀴를 돌아야 이 시트로 돌아올까요?
그런 정수들은 ℤ의 부분군을 이룹니다. 모든 부분군이 이 방법으로
얻어지며 부분군만 알면 덮개와 선택한 시트를 함께 복원할 수 있습니다.
[deck.jhp](../../deck.jhp)에서 이 분류를 사용하세요.

## 부분군 읽기

`ConnectedCircleCovers`는 원 위의 타입족과 증명 두 개를 묶습니다.
기준점의 섬유가 집합이며 전체 공간의 연결 성분이 정확히 하나라는
증명입니다. `MarkedCircleCovers`에는 `base` 위의 시트도 하나 지정합니다.
[circleSubgroups](../../topology/circleclassification.jhp)의 정방향 사상은
정수 `z`가 부분군에 속한다는 명제를 `z`바퀴 돌고 도착한 시트에서
지정한 시트로 가는 경로로 계산합니다.

```jihoop check
import "@libmath/deck.jhp" *

theorem classify : Equiv(MarkedCircleCovers, Subgroups(integerGroup)) { circleSubgroups }

theorem read(C: MarkedCircleCovers, z: Int)
    -> Path(Type, fst(fst(circleSubgroups)(C))(z), TurnFixed(z, fst(fst(C)), snd(C))) { refl }
```

0바퀴를 돌면 상수 경로를 따른 운반으로 출발점에 돌아옵니다.
돌아오는 두 경로를 잇거나 한 경로를 뒤집어도 출발점에 돌아옵니다.
이 법칙으로 전체 공간이 연결되지 않아도
[turnSubgroup](../../topology/turnsubgroup.jhp)을 정의할 수 있습니다.
타입족 전체를 복원할 때 연결성이 쓰입니다.

작은 군의 [부분군들](../../algebra/subgroups.jhp)은 집합을 이룹니다.
두 부분군은 서로를 포함할 때 정확히 같습니다. 따라서 이 분류에 의해
표시가 있는 연결 원 덮개도 집합을 이룹니다.

## 부분군으로 덮개 만들기

부분군 `H`가 주어지면 ℤ/H의 잉여류들을 `base` 위의 시트로 삼습니다.
한 바퀴마다 1의 잉여류를 더하므로 0에서 `z`바퀴 돌면 `z`의 잉여류에
도착합니다. 0으로 돌아오는 경로에
[사영의 핵](../../algebra/groupkernel.jhp)을 적용하면 `z`가 `H`에
속한다는 증명을 얻습니다.

```jihoop check
import "@libmath/deck.jhp" *

theorem build(H: Subgroups(integerGroup), t: Circle)
    -> Path(Type, fst(fst(fst(snd(snd(circleSubgroups)))(H)))(t), CosetCover(H, t)) { refl }

theorem returnTest(H: Subgroups(integerGroup), z: Int)
    -> Equiv(TurnFixed(z, CosetCover(H), cosetSheet(H, intZero)), fst(H)(z)) {
    cosetReturn(H, z)
}
```

[회전](../../topology/cosetrotation.jhp)과 그 역은 대표원에서 각각
`up`과 `down`으로 계산됩니다. 역법칙까지 포함한 동치 전체를 오른쪽
평행이동과 비교하려면 `cosetRotationRight`를 쓰세요. `IntMod(d)`에서는
`residueRotationRight(d)`를 사용합니다.

```jihoop check
import "@libmath/deck.jhp" *

theorem advance(H: Subgroups(integerGroup), z: Int)
    -> Path(CosetCover(H, base), fst(cosetRotation(H))(cosetSheet(H, z)), cosetSheet(H, up(z))) { refl }

theorem retreat(H: Subgroups(integerGroup), z: Int)
    -> Path(CosetCover(H, base), fst(fst(snd(cosetRotation(H))))(cosetSheet(H, z)), cosetSheet(H, down(z))) { refl }
```

반대로 타입족 `P`와 그 위에 지정한 시트 `r`에서 시작해 봅시다.
두 경로가 같은 시트에 도착할 조건은 회전 수의 차가
`r`의 [안정자](../../topology/turnsubgroup.jhp)에 속하는 것입니다.
따라서 잉여류를 기준점의 섬유에 단사로 보낼 수 있습니다. 전체 공간이
연결되어 있으므로 이 사상은 전사이기도 합니다. 또 한 바퀴 돌기와
교환하므로 원 전체에 걸친 동치로 확장됩니다.

```jihoop check
import "@libmath/deck.jhp" *

theorem onTurns(P: Circle -> Type, s: IsSet(P(base)), r: P(base),
    c: BasedConnected(Sigma(t: Circle, P(t)), (base, r)), z: Int)
    -> Path(P(base), fst(cosetModel(P, s, r, c, base))(cosetSheet(turnSubgroup(P, s, r), z)),
        turnOrbit(P, r, z)) { refl }
```

[지정점이 있는 타입족의 유니밸런스](../../foundations/pointfamily.jhp)는
이 동치를 원래 덮개로 돌아오는 경로로 바꿉니다.
표시를 잊은 뒤에는 한 덮개에 여러
[자기동형](circleclassification.md#유한-덮개의-공간)이 있을 수 있습니다.
[표시 없는 분류](circlemoduli.md)에는 각 부분군 위의 시트들이 이루는
토서 전체가 남습니다.

## 덮개 회전하기

안정자가 `H`이면 [덱 군](../../topology/turndeck.jhp)은 ℤ/H입니다.
대표원이 `z`인 잉여류는 `z`바퀴 회전을 따라 타입족을 당겨오는 방식으로
작용합니다. `base` 위의 어느 시트에서나 이 작용은 그 회전 수만큼
운반하는 것과 같습니다.
[지정한 시트에서 평가](circleclassification.md#정규-덮개)하면 동치를
얻으므로 같은 잉여류를 나타내는 두 정수는 같은 덱 변환을 줍니다.
대표원을 더하면 해당 회전을 합성하게 됩니다.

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

## 주기 복원하기

이 분류에는 정수가 부분군에 속하는지 결정하는 절차가 필요 없습니다.
생성원 `m`이 주어지면 `mℤ`의
[잉여류 덮개](../../topology/cosetcover.jhp)는 계산만으로 `CyclicCover(m)`이
됩니다. 0은 보편 덮개를 주며 −2와 2가 생성하는 부분군은 같습니다.
`mℤ`가 `nℤ`에 포함될 조건은 `n`이 `m`을 나누는 것이므로 포함과 나눗셈의
방향은 반대입니다.
술어로 부분군을 지정했을 때도 [생성원 판정법](circleperiod.md#생성원-찾기)을
적용할 수 있습니다.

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

[ExactTurnPeriod](../../topology/principalturn.jhp)는 안정자가 `mℤ`라는
조건과 동치입니다. 연결 덮개에서 시트의 수가 `n`이라는 사실만 알아도
[유한 덮개 계산](circleclassification.md#유한-덮개의-공간)을 적용하면
번호를 지정하지 않고도 `n`이 생성원임을 보일 수 있습니다.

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
