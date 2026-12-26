# 시트를 지정하지 않은 원의 연결 덮개

시트가 두 개인 연결 덮개를 생각해 봅시다. 어느 시트든 원점으로 삼을 수
있고 원을 한 바퀴 돌면 두 시트가 뒤바뀝니다. 원점을 잊어도 두 시트의
맞바꿈은 덮개 공간의 루프로 남습니다.

[분류 정리](../../topology/circlemoduli.jhp)는 제자리로 돌아오는 회전 수의
부분군 H와 시트의 집합을 함께 기록합니다. ℤ/H가 이 집합에 자유롭고
추이적으로 작용합니다. 이런 집합을 토서라고 하고, 그 토서들의 타입을
K(ℤ/H, 1)로 씁니다. 모든 예제는 [deck.jhp](../../deck.jhp)를 사용합니다.

```jihoop check
import "@libmath/deck.jhp" *

theorem classify : Equiv(ConnectedCircleCovers,
    Sigma(H: Subgroups(integerGroup), K1(Cosets(integerGroup, fst(H)), turnQuotient(H)))) {
    circleModuli
}

theorem sheets(C: ConnectedCircleCovers)
    -> Path(Type, torsorSet(turnQuotient(circleStabilizer(C)), snd(fst(circleModuli)(C))), fst(C)(base)) { refl }
```

## 연결 성분 구하기

[표시가 있는 경우](circlesubgroups.md)에는 시트 하나에서 H를 읽습니다.
다른 시트에서도 제자리로 돌아오는 회전 수는 같습니다. 첫 시트에서
어느 시트로든 갈 수 있고, 정수 회전의 순서를 바꿀 수 있기 때문입니다.
그래서 [circleStabilizer](../../topology/circlestabilizer.jhp)에는
시트가 존재한다는 사실만 있으면 됩니다. 가장 작은 양의 주기를
몰라도 부분군을 구할 수 있습니다.
이 부분군이 음이 아닌 생성원을 갖는 조건은
[주기와 배중률](circleperiod.md)에서 살펴봅니다.

두 덮개가 같은 성분에 속할 필요충분조건은 안정자가 같은 것입니다.
집합에 값을 갖는 모든 불변량은 안정자를 거쳐 유일하게 분해됩니다.
값이 놓인 집합은 더 큰 우주에 있어도 됩니다.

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

여기서 `Mere`는 경로의 존재만 기록합니다. 경로 자체를 구하려면 출발
덮개의 시트 `x`를 고릅니다. 두 안정자가 같다는 증명과 함께 `x`가
도착 덮개의 어느 시트로 가는지 지정합니다.
[정방향 사상](../../topology/circlecoverpaths.jhp)은 운반으로 이 시트의
상을 계산합니다. 각 경로 공간은 집합입니다.
[원 위의 임의의 사상](covermaps.md)에 대해서는 안정자의 포함관계가
이에 대응하는 조건입니다.

다른 타입족에도 같은 논법을 쓸 수 있습니다.
[projectionPathsFrom](../../foundations/totalspace.jhp)은 주어진 출발점에서
경로를 들어 올립니다. 대표원들의 집합을 거쳐 불변량을 분해할 때
[componentFactor](../../foundations/reflection.jhp)를 씁니다. 대표원으로
가는 경로가 존재한다는 사실로부터 목표 집합과 같은 우주의 명제를
증명할 수 있으면 충분합니다.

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

## 한 성분 복원하기

H를 고정합니다. `CircleCoversAt(H)`에는 안정자가 H라는 증명이 들어
있습니다. `z`의 잉여류가 [시트에 작용](../../topology/turntorsor.jhp)하는
결과는 부호에 따라 `z`바퀴를 돈 결과로 계산됩니다. 시트를 하나 고르면
이 토서를 정칙 토서와 동일시할 수 있습니다. 이렇게 시트를 표시한
덮개들의 공간은 앞서 본 분류 정리에 의해 축약할 수 있습니다.
따라서 [토서 판정법](../../topology/torsorcriterion.jhp)을 적용하면 이
성분 전체가 K(ℤ/H, 1)와 동치입니다.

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

## 시트 수 세기

[시트 수](circleclassification.md)가 양수 `n`이면 안정자는 nℤ입니다.
반대로 안정자가 nℤ이면 원점을 고를 때마다 시트들과 `n`을 법으로 하는
잉여류 사이에 일대일 대응이 생깁니다. 개수를 셀 때는 번호를 매길 수
있다는 사실만 필요하므로 원점의 선택을 잊을 수 있습니다.
[양방향 사상](../../topology/finitecomponent.jhp)은 모두 원래 타입족을
보존합니다.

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

법이 0이면 [보편 덮개](cyclic.md)를 얻습니다. 안정자는 자명하고 시트에
모든 정수로 번호를 매길 수 있습니다. 시트가 0개인 연결 덮개는 존재할
수 없습니다. 시트 수 0에서도 위 분류가 성립한다면 그 역함수에 정칙
토서를 넣어서 그런 덮개를 얻게 됩니다.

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
