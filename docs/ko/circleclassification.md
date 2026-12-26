# 순환 덮개를 판별하는 법

원 위의 타입족 `P`에서 한 시트를 한 바퀴 운반하는 방법을 안다고 합시다.
타입족 전체가 [순환 덮개](cyclic.md)인지 어떻게 판별할 수 있을까요?
`base` 위의 시트 `r`에서 출발합니다. 시트가 집합을 이룬다면
[덱 모듈](../../deck.jhp)에서 다음 두 가지를 확인하면 됩니다.

1. 정방향이나 역방향으로 몇 바퀴를 돌아서 모든 시트에 도달할 수 있나요?
2. `r`로 돌아오는 회전 수가 주어진 주기의 배수와 정확히 일치하나요?

## 시트 사이의 경로

전체 공간에서 `(base, r)`과 `(base, s)` 사이의 경로에는 두 좌표가
있습니다. 원으로 사영한 경로가 감기는 횟수는 정수입니다. 다른 좌표는
그만큼 운반한 점과 `s` 사이의 경로입니다.
[turnPaths](../../topology/turnpaths.jhp)의 첫 좌표는 사영의 감김수로
계산됩니다. 역방향으로 얻은 경로를 사영하면 주어진 횟수만큼 원을
도는 경로가 나옵니다. 이 동치는 고차 섬유에서도 성립합니다.

```jihoop check
import "@libmath/deck.jhp" *

theorem paths(P: Circle -> Type1, r: P(base), s: P(base))
    -> Equiv(Path(Sigma(t: Circle, P(t)), (base, r), (base, s)),
        Sigma(z: Int, Path(P(base), turnOrbit.{1}(P, r, z), s))) {
    turnPaths.{1}(P, r, s)
}

theorem connected(P: Circle -> Type, r: P(base))
    -> Equiv(BasedConnected(Sigma(t: Circle, P(t)), (base, r)), Surjective(Int, P(base), turnOrbit(P, r))) {
    turnConnected(P, r)
}
```

모든 연결 성분은 `base` 위의 섬유와 만납니다. 따라서 전체 공간이
연결될 필요충분조건은 `r`의 궤도 사상이 전사라는 것입니다. 각
시트에 도달하는 경로의 존재만 사용하므로 모든 시트에 대해 경로를
하나씩 선택할 필요가 없습니다.

## 주기 판별

[ExactTurnPeriod](../../topology/exactturn.jhp)는 `m`바퀴 뒤에 원래
시트로 돌아오며, 돌아오는 모든 회전 수를 `m`이 나눈다는 뜻입니다.
`m = 0`이면 돌아오는 회전 수가 0뿐입니다. 0이 아닌 생성자의
부호는 어느 쪽이든 가능합니다.

`x`바퀴와 `y`바퀴의 도착점이 같으면
[공통 회전 수를 뺍니다](../../topology/turndifference.jhp). 이제
`y - x`바퀴를 돌면 원래 시트로 돌아오므로 `x`와 `y`는 같은
잉여류를 나타냅니다. 궤도 사상은 전사인
[주기함수](quotients.md#주기함수)이므로
[periodicEquiv](../../algebra/periodic.jhp)가 `IntMod(m)`과 섬유 사이의
동치를 줍니다. 이렇게 구성한 [표준형](../../topology/cyclicmodel.jhp)은
각 대표원에서 운반으로 계산됩니다.

```jihoop check
import "@libmath/deck.jhp" *

theorem orbit(m: Int, P: Circle -> Type, r: P(base), d: IsCyclicAt(m, P, r), z: Int)
    -> Path(P(base), fst(cyclicModel(m, P, r, d, base))(intMod(m, z)), transport(path i => P(turns(z, i)), r)) { refl }

theorem classify(m: Int, P: Circle -> Type)
    -> Equiv(Path(Circle -> Type, CyclicCover(m), P), Sigma(r: P(base), IsCyclicAt(m, P, r))) {
    cyclicModelPaths(m, P)
}
```

`IsCyclicAt(m, P, r)`에는 `base` 위 섬유의 집합성, 전체 공간의
연결성, `r`에서의 정확한 주기가 담깁니다.
[분류 정리](../../topology/cyclicrecognition.jhp)는 타입족 사이의
경로에서 세 조건을 모두 복원합니다. 첫 좌표는 이 경로를 따라
번호가 0인 시트를 운반한 결과입니다.

## 한 시트를 표시하면

[지정점이 있는 타입족의 일가성](../../foundations/pointfamily.jhp)은
시트 하나를 표시한 타입족 사이의 경로를 각 섬유의 동치와 그
동치가 표시를 보존한다는 경로로 바꿉니다.

```jihoop check
import "@libmath/deck.jhp" *

theorem marked(X: Type1, a: X, F: X -> Type, r: F(a), G: X -> Type, s: G(a))
    -> Equiv(Path(Sigma(P: X -> Type, P(a)), (F, r), (G, s)),
        Sigma(e: (x: X) -> Equiv(F(x), G(x)), Path(G(a), fst(e(a))(r), s))) {
    pointedFamilyUnivalence.{1, 0}[X](a, F, r, G, s)
}
```

정의역의 전체 공간이 연결되어 있고 공역의 시트가 집합을 이루면
[표시한 시트에서의 값](../../topology/pointedfamilies.jhp)이 사상
전체를 결정합니다. 특히 `markedCyclicPaths`에 따르면 표시를 보존하는
경로가 존재할 경우 그 경로는 유일합니다.

표시가 없으면 모든 시트가 0의 상이 될 수 있습니다.
[cyclicPathsOfPeriod](../../topology/cyclicperiods.jhp)는
`CyclicCover(n)`에서 주기 `m`인 타입족으로 가는 경로를 한 시트와
`|n| = |m|`의 증명으로 분류합니다.

## 정규 덮개

전체 공간이 연결되어 있고 시트가 집합을 이루면 덱 변환은 한
시트 `r`에서의 값으로 결정됩니다. [정규성](../../topology/regularcover.jhp)은
같은 점 위의 두 시트마다 첫 시트를 둘째 시트로 보내는 덱 변환이
유일하게 존재한다는 뜻입니다. 이를 확인하려면 기준점에서 출발하는
각 루프를 섬유별 자기동치로 확장합니다. `r`에서의 값이 그 루프를
따른 운반과 일치하면 충분합니다.

```jihoop check
import "@libmath/deck.jhp" *

theorem criterion(X: Type, a: X, P: X -> Type, r: P(a), c: BasedConnected(Sigma(t: X, P(t)), (a, r)), s: IsSet(P(a)))
    -> Equiv(RegularCover(P), (p: Path(X, a, a)) -> Sigma(e: (t: X) -> Equiv(P(t), P(t)),
        Path(P(a), fst(e(a))(r), transport(path i => P(p(i)), r)))) {
    regularCoverCriterion[X](a, P, r, c, s)
}
```

연결된 원 덮개는 모두 이 조건을 만족합니다. 루프를 따라 원 전체를
회전시키고 그 회전을 따라 타입족을 당겨 옵니다. 이렇게 만든
[타입족의 루프](../../topology/circleregular.jhp)는 기준 섬유에서
운반으로 작용합니다. 고차 섬유에서도 이 구성은 루프의 합성을
보존합니다. 연결된 덮개의 덱 작용을 구할 때 주기를 선택할
필요가 없습니다.

```jihoop check
import "@libmath/deck.jhp" *
import "@libmath/topology/sheets.jhp" { Color }

theorem motion(P: Circle -> Type1, z: Int, x: P(base))
    -> Path(P(base), deckAt.{0, 1}[Circle](P, circleTransportDeck.{1}(P, turns(z)), base, x), turnOrbit.{1}(P, x, z)) {
    circleTransportAt.{1}(P, turns(z), x)
}

theorem formula(P: Circle -> Type, s: IsSet(P(base)), r: P(base), c: BasedConnected(Sigma(t: Circle, P(t)), (base, r)),
    t: Circle, x: P(t), p: DeckLoops(P))
    -> Path(P(t), fst(connectedCircleOrbit(P, s, r, c, t, x))(p), transport(path i => p(i, t), x)) { refl }

theorem swapAt(t: Circle, x: Color(t), y: Color(t))
    -> IsContr(Sigma(p: DeckLoops(Color), Path(Color(t), deckAt(Color, p, t, x), y))) {
    let c = cyclicModelData(intTwo, Color, false, (cyclicTwo, refl))
    regularDeckMoves(Color, regularCircle(Color, boolSet, false, fst(snd(c))), t, x, y)
}
```

여기서 전체 공간의 연결성이 중요합니다.
[두 비트의 쌍으로 만든 상수 타입족](../../tests/regularcover.jhp)에서
비트를 맞바꾸면 `(false, false)`는 그대로이고 `(false, true)`는
달라집니다. 항등 변환과 이 교환이 한 시트에서 같은 값을 가지므로
그 시트에서의 평가는 단사가 아닙니다.

## 보편 덮개와 이중 덮개

정수 덮개의 정확한 주기는 0이고 두 색을 맞바꾸는 덮개의 주기는
2입니다. 출발점인 덮개의 주기가 −2여도 색 덮개로 가는 경로
하나를 고르는 일은 비트 하나를 고르는 일과 동치입니다.
마지막 정리는 주기의 절댓값을 비교해 다른 색에서도 주기 0이
불가능하다는 것을 증명합니다.

```jihoop check
import "@libmath/deck.jhp" *
import "@libmath/topology/sheets.jhp" { Color }

theorem universal : IsCyclicAt(intZero, Cover, intZero) {
    cyclicModelData(intZero, Cover, intZero, (cyclicZero, refl))
}

theorem double : IsCyclicAt(intTwo, Color, false) {
    cyclicModelData(intTwo, Color, false, (cyclicTwo, refl))
}

theorem reversedDouble : Equiv(Path(Circle -> Type, CyclicCover(Below(suc(zero))), Color), Bool) {
    let A = Path(Circle -> Type, CyclicCover(Below(suc(zero))), Color)
    let H = Path(Nat, absInt(Below(suc(zero))), absInt(intTwo))
    composeEquiv[A, Prod(Bool, H), Bool](cyclicPathsOfPeriod(intTwo, Color, false, double, Below(suc(zero))),
        prodContrRight(Bool, H, (refl, natSet(absInt(intTwo), absInt(intTwo), refl))))
}

theorem doubleNotUniversal(k: IsCyclicAt(intZero, Color, true)) -> Empty {
    let h = fst(cyclicModelPeriod(intTwo, Color, false, double, intZero, true))(k)
    intOneNotZero(path i => Above(predNat(h(~i))))
}
```
