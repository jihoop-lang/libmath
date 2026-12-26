# 아벨군의 두 번째 분류 공간

작은 아벨군 A에 대해 K(A, 2)의 루프 공간은
[K(A, 1)](algebra.md#군의-분류-공간)과 동치입니다. 한 번 더 루프 공간을
취하면 원래의 곱셈을 가진 A를 얻습니다. 다음 증명은
[공개 모듈](../../delooping.jhp)을 사용합니다.

```jihoop check
import "@libmath/delooping.jhp" *

theorem first(A: Type, D: AbelianGroup(A))
    -> Equiv(Path(K2(A, D), k2Base(D), k2Base(D)), K1(A, fst(D))) {
    k2LoopEquiv(D)
}

theorem second(A: Type, D: AbelianGroup(A))
    -> GroupIso(DoubleLoop(K2(A, D), k2Base(D)), A, k2Group(D), fst(D)) {
    k2Pi2Iso(D)
}

theorem higher(A: Type, D: AbelianGroup(A), n: Nat)
    -> IsContr(fst(iteratedLoops(K2(A, D), k2Base(D), suc(suc(suc(n)))))) {
    k2Higher(D, n)
}
```

`K2Squares(D)`의 원소는 네 변을 모두 상수로 고정한 정사각형입니다.
`k2SquaresSet`에 의해 이 타입은 이미 집합입니다. `k2Square`는 군의
원소를 정사각형으로 보내고 `k2Read`는 그 원소를 복원합니다. 두 방향의
왕복 법칙은 `k2ReadBeta`와 `k2SquareEta`입니다.
[사용 예](../../tests/k2.jhp)에서는 첫 번째 법칙으로 정수 1과 0에 대응하는
두 정사각형을 구별합니다.

```jihoop check
import "@libmath/delooping.jhp" *

theorem paste(A: Type, D: AbelianGroup(A), x: A, y: A)
    -> Path(K2Squares(D), k2Square(D, mul(fst(D), x, y)),
        concat(k2Square(D, x), refl(k2Base(D)), k2Square(D, y))) {
    k2Mul(D, x, y)
}
```

## 루프에 표지를 붙이는 이유

A-토서들의 그루포이드 K에서 시작합니다. A가 아벨군이므로 원소 g가 토서 T에
작용하는 사상은 군 작용과 가환합니다. 따라서 이 사상으로 T에서
[g를 표지로 갖는 루프](../../topology/klabels.jhp)를 만들 수 있습니다.
정칙 토서에서는 모든 루프가 이런 표지를 가집니다. K의 연결 성분을 만들
때 표지도 함께 기록하면 표지를 보존하는 자기 동치만 남습니다.

표지가 있는 K에서 자신으로 가는 경로는 토서에 작용합니다. 정칙 토서에서
그 작용을 계산하는 함수가 동치임을 두 단계로 증명합니다.

1. 정칙 토서에서 두 작용을 연결하는 경로는 그 토서의 모든 루프에 대해
   불변입니다. 표지가 필요한 가환 정사각형을 제공합니다.
   [불변 단면의 확장](../../topology/ksections.jhp)을 통해 이 경로를
   모든 토서에 옮긴 뒤 [단일가성](../../topology/looplabels.jhp)으로
   처음의 두 경로를 동일시합니다.
2. 임의의 토서 T를 고정하고 Y를 점별 작용을 갖는 등변 사상 T → Y의
   토서로 보냅니다. T의 원소 t를 하나 고르면 t에서의 값으로 이 연산을
   항등사상과 동일시할 수 있습니다. 가역성과 표지 보존은 명제이므로
   T에 원소가 있다는 사실만 있으면 됩니다. T의 항등사상은 T의 상에
   지정점을 줍니다. 따라서 [역경로](../../topology/labeltranslation.jhp)는
   정칙 토서를 T로 보냅니다.

## 우주와 연결성

[연결 성분 구성](../../foundations/component.jhp)은 각 점 y에 x와 같은
연결 성분에 속한다는 증거를 붙입니다. X가 `Type.{u}`에 속하면
`Mere(X)`에서 `Type.{u}`의 임의의 명제로 제거할 수 있습니다.
`Mere(X)` 자체는 `Type.{u + 1}`에 속합니다. 소속 조건은 명제이므로
이 증거를 잊는 사상은 경로 공간 사이의 동치를 유도합니다.

표지를 붙인 그루포이드는 `Type2`에 속하고 그 연결 성분 K(A, 2)는 `Type3`에
속합니다. [구성 과정](../../topology/k2.jhp)에서 기점이 있는 이 연결
성분과의 경로 `k2Model`을 따로 보관해 경로를 합성할 때 내부 표현을
펼치지 않아도 됩니다. `k2Connected`는 `Type2`의 명제족에 대해 기점에서의
증명을 모든 점으로 확장합니다. `k2LoopsConnected`는 `k2LoopEquiv`와
K(A, 1)의 연결성을 사용하므로 임의 우주에 속하는 명제에 적용할 수
있습니다. 마지막으로 `k2Paths`는 모든 경로 공간이 그루포이드임을 보여
모든 점에서 2-절단성을 증명합니다.
