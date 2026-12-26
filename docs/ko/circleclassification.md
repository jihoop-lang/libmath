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
