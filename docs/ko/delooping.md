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

## 구면의 2차 코호몰로지

[구면 제거자](../../topology/sphere.jhp)는 임의 우주에 속하는 타입을
공역으로 받을 수 있습니다. 사상 S² → X는 X의 점 x 하나와 네 변이
모두 x에 머무는 정사각형 하나로 결정됩니다. 점을 고정하면 이중 루프
공간이 남습니다. [기점 보존 사상의 동치](../../topology/sphereuniversal.jhp)는
극점의 상에서 x로 가는 경로를 따라 정사각형을 x로 옮겨 증명합니다.

```jihoop check
import "@libmath/secondcohomology.jhp" *

theorem based(X: Type3, x: X)
    -> Equiv(PointedMap.{0, 3}(Sphere, pole, X, x), DoubleLoop(X, x)) {
    pointedSphereEquiv(x)
}

theorem sphere(A: Type, D: AbelianGroup(A))
    -> GroupIso(SphereH2(D), A, sphereH2Group(D), fst(D)) {
    sphereH2Iso(D)
}
```

X = K(A, 2)이면 기점 보존 사상 공간 `SphereH2(D)` 자체가 집합입니다.
정사각형을 붙여 사상의 덧셈을 정의합니다.
[군 동형 증명](../../topology/sphereh2.jhp)은 H²(S², A) ≅ A를 보이면서
이 덧셈이 A의 연산과 일치함을 확인합니다. 이 과정에서 쓰는
[동치를 따른 군 구조의 이전](../../algebra/pullgroup.jhp)은 두 타입이
서로 다른 우주에 있어도 적용됩니다.

기점 보존 조건을 잊어도 코호몰로지류는 같습니다.
`sphereH2Class(D, f)`는 임의의 사상 f에 값을 부여합니다.
`sphereH2Forget`은 기점에서의 루프 공간이 연결되어 있으므로 f(pole)에서
기점으로 가는 경로를 어느 것으로 잡아도 값이 같음을 보입니다.
[보편 성질](../../topology/ordinaryh2.jhp)에 따르면 작은 집합 B에 값을
갖는 모든 불변량은 A를 통해 유일하게 분해됩니다. 이렇게 하면 함수 타입
전체의 작은 절단이 존재한다고 가정하지 않고도 보통 코호몰로지를 계산할 수
있습니다.

```jihoop check
import "@libmath/secondcohomology.jhp" *

theorem ordinary(A: Type, B: Type, D: AbelianGroup(A), s: IsSet(B))
    -> Equiv(A -> B, (Sphere -> K2(A, D)) -> B) {
    sphereH2Universal[A, B](D, s)
}

theorem integral(n: Int) -> Path(Int,
    sphereH2Class(integerAbelian, fst(sphereH2Rep(integerAbelian, n))), n) {
    sphereH2ClassBeta(integerAbelian, n)
}
```

## 원다발과 정수 코호몰로지류

[구면 위의 표지된 원다발](universe.md#구면-위의-원다발)은 아벨 군을 이룹니다.
두 다발을 더할 때는 [타입들의 정사각형을 표지된 경계를 따라 붙입니다](../../topology/familygroup.jhp).
두 축을 바꾸면 교환법칙이 증명됩니다. 이 군은
[H²(S², ℤ)와 동형](../../topology/bundleh2.jhp)이며 호프 다발이 양의 생성원을 나타냅니다.

```jihoop check
import "@libmath/secondcohomology.jhp" *

theorem integral : GroupIso(CircleBundle, SphereH2(integerAbelian), circleBundleGroup, sphereH2Group(integerAbelian)) {
    circleBundleH2
}

theorem generator : Path(SphereH2(integerAbelian), bundleClass(hopfBundle), sphereH2Rep(integerAbelian, intOne)) {
    bundleClassHopf
}

theorem realize(c: SphereH2(integerAbelian)) -> Path(SphereH2(integerAbelian), bundleClass(integralBundle(c)), c) {
    integralBundleClass(c)
}
```

역방향의 `integralBundle`은 필요한 차수를 갖는 구면 사상을 따라 호프 다발을
당깁니다. `bundleClassSections`는 단면 공간을 원과 코호몰로지류가 0이라는
명제의 곱으로 나타냅니다. [구면을 반사하는 것](../../topology/bundleinverse.jhp)과
표지를 반사하는 것은 같은 역원 다발을 줍니다.

```jihoop check
import "@libmath/secondcohomology.jhp" *

theorem natural(F: CircleBundle, g: PointedMap(Sphere, pole, Sphere, pole))
    -> Path(SphereH2(integerAbelian), bundleClass(pullSphereFamily(Circle, F, g)),
        pullPointedH2(integerAbelian, bundleClass(F), g)) {
    bundleClassPull(F, g)
}

theorem flip(F: CircleBundle)
    -> Path(CircleBundle, pullSphereFamily(Circle, F, (reflectSphere, refl)), changeSphereMark(ua(circleReflection), F)) {
    bundleReflections(F)
}
```

작은 1-타입 X에서는 `sphereFamilyH2(X, h)`가 X의
[호모토피 중심](universe.md)을 계수로 같은 비교를 제공합니다.
`characteristicPull`은 이런 표지된 타입족에 대한 모든 가법적 특성류가
당김과 호환됨을 증명합니다. 비교의 양쪽 모두 점을 보존하는 사상의 차수를
곱하는 연산이기 때문입니다.

## 토러스의 2차 코호몰로지

기준점을 보존하는 사상 T² → Y에 대해 [토러스 제거자](../../topology/torusuniversal.jhp)는
두 루프와 그 루프들을 변으로 갖는 정사각형을 기록합니다. ΩY가 연결되고
Ω²Y가 집합이면 [`torusSplitting`](../../topology/torustile.jhp)에 의해
기준점을 보존하는 사상들의 공간 전체가 ΩY × ΩY × Ω²Y와 동치입니다.

정사각형을 독립적으로 고를 수 있는 이유를 보려면 먼저 한 변의 루프를 닫힌
경로를 따라 움직여 보세요. 에크만–힐튼 정리의 증명에 쓰인 정사각형으로
타일이 제자리로 돌아오는 정육면체를 구성합니다. 두 좌표를 바꾸면 다른
변에도 같은 증명이 적용됩니다. 따라서 모노드로미가 자명하고,
[임의의 두 변으로 운반한 결과](../../topology/trivialization.jhp)는
그 변들에 이르는 경로에 의존하지 않습니다.

Y = K(A, 2)이면 두 루프 공간은 각각 연결되어 있고 정사각형은 A의 원소
하나를 결정합니다. 이로써 H²(T², A) ≅ A를 얻습니다. 기준점을 보존하는
사상들의 공간이 집합일 필요충분조건은 A가 자명군인 것입니다.

```jihoop check
import "@libmath/secondcohomology.jhp" *

theorem split(A: Type, D: AbelianGroup(A))
    -> Equiv(Prod(TorusEdges(k2Base(D)), K2Squares(D)), TorusMaps(D)) {
    torusFactors(D)
}

theorem integralMaps(s: IsSet(TorusMaps(integerAbelian))) -> Empty {
    intOneNotZero(fst(torusMapsSetCriterion(integerAbelian))(s, intOne, intZero))
}

theorem classes(A: Type, D: AbelianGroup(A), B: Type, s: IsSet(B))
    -> Equiv(A -> B, (Torus -> K2(A, D)) -> B) {
    torusH2Universal[A, B](D, s)
}
```

[`torusH2Read`](../../topology/torush2.jhp)는 기준점을 보존하는 사상의 류를 읽습니다.
`sameTorusH2`에 따르면 두 값이 같다는 것은 두 사상 사이에 기준점을 보존하는
호모토피가 단순히 존재한다는 것과 동치입니다. 임의의 사상에는
[`torusH2Class`](../../topology/torusordinary.jhp)를 적용합니다. 기준점에
이르는 경로를 어떻게 골라도 같은 류를 얻습니다. 위 정리에 따라 작은 집합
B에 값을 갖는 모든 불변량은 이 류를 통해 유일하게 분해됩니다.

[두 원을 한 점으로 축약](../../topology/toruscollapse.jhp)하면 타일을 생성
정사각형으로 보내는 사상 T² → S²를 얻습니다. 이 사상을 따른 당김은
군 동형 `collapseH2Iso`입니다. [두 축을 교환](../../topology/torusmaps.jhp)하면
정사각형이 전치되어 류의 부호가 바뀝니다. [`transposeInverse`](../../topology/squaretranspose.jhp)는
절단하기 전의 모든 이중 루프에 대해 이 성질을 증명합니다.
[감김수 공식](../../topology/torusdegree.jhp) `torusH2Wind`에 따르면
두 원을 각각 m번, n번 감는 사상의 당김은 mn배입니다. 0과 음의 감김수도 포함합니다.

```jihoop check
import "@libmath/secondcohomology.jhp" *

def integral : Torus -> K2(Int, integerAbelian) { fst(torusH2Rep(integerAbelian, intOne)) }

theorem reversed : Path(Int, torusH2Class(integerAbelian, fn t => integral(swapTorus(t))), Below(zero)) {
    concat(torusH2Swap(integerAbelian, integral), Below(zero),
        path i => negInt(torusH2ClassBeta(integerAbelian, intOne, i)))
}
```

## 현수의 2차 코호몰로지

기준점이 있는 타입 (X, x)에 대해 기준점을 보존하는 사상 ΣX → Y를 주는 것은
기준점을 보존하는 사상 X → ΩY를 주는 것과 동치입니다.
[두 극과 자오선](../../foundations/suspension.jhp)에서 시작해 북극의 상을
Y의 기준점으로 고정합니다. 그러면 남극의 상과 x를 지나는 자오선의 상이
수축 가능한 쌍을 이룹니다. [현수와 루프 공간의 수반](../../topology/suspensionloop.jhp)은
이 쌍을 제거합니다. 반대 방향에서는 `suspensionLoopBeta`가 각 자오선에서
주어진 루프를 계산으로 복원합니다. Y의 우주 높이는 임의로 둘 수 있습니다.

X가 연결되어 있을 때 Y = K(A, 2)를 대입하면
[현수 동형](../../topology/suspensionh2.jhp) H²(ΣX, A) ≅ H¹(X, A)를 얻습니다.
기준점을 보존하는 사상들의 공간은 이미 집합입니다. 군 연산은 π₁(X, x)에서
A로 가는 준동형의 값을 점별로 더하는 연산에서 옵니다.

```jihoop check
import "@libmath/suspension.jhp" *

theorem shift(X: Type, x: X, c: BasedConnected(X, x), A: Type, D: AbelianGroup(A))
    -> GroupIso(SuspH2(X, D), H1(x, c, D), suspH2Group(x, c, D), h1Group(x, c, D)) {
    suspH2Iso(x, c, D)
}

theorem unbased(X: Type, x: X, c: BasedConnected(X, x), A: Type, D: AbelianGroup(A), B: Type, s: IsSet(B))
    -> Equiv(H1(x, c, D) -> B, (Susp(X) -> K2(A, D)) -> B) {
    suspH2Universal[X, A, B](x, c, D, s)
}

theorem threeSphere(A: Type, D: AbelianGroup(A))
    -> GroupIso(SuspH2(Sphere, D), One, suspH2Group(pole, spherePathConnected, D), trivialGroup) {
    suspSphereH2Iso(D)
}
```

ΣX 위의 임의의 사상 F에 대해 `suspH2Class`는 대응하는 준동형을 복원하고,
`suspH2ClassBeta`는 각 준동형의 대표를 검증합니다. 기준점 보존 여부와
관계없이 [Σf를 따른 당김](../../topology/suspensionnatural.jhp)은
준동형에 π₁(f)를 앞에서 합성하는 것과 일치합니다.

| X | H²(ΣX, A) | [군 동형](../../topology/suspensionspaces.jhp) |
| --- | --- | --- |
| 원 | A | `suspCircleH2Iso` |
| 2차원 구면 | 0 | `suspSphereH2Iso` |
| 8자 공간 | A × A | `suspEightH2Iso` |
| 토러스 | A × A | `suspTorusH2Iso` |

## 차수와 당김

[사상 S² → S²의 차수](../../topology/spheremaps.jhp)를 정의할 때 극점의
상에서 다시 극점으로 돌아오는 경로를 지정할 필요가 없습니다. S²의 루프
공간이 연결되어 있으므로 어떤 경로를 골라도 같은 정수를 얻습니다.
차수는 호모토피류를 결정하며 `sphereDegreeMap(n)`은 각 정수 n을 차수로
갖는 사상을 만듭니다.

```jihoop check
import "@libmath/secondcohomology.jhp" *

theorem classify : Equiv(SetTrunc(Sphere -> Sphere), Int) { sphereMapClasses }

theorem composition(f: Sphere -> Sphere, g: Sphere -> Sphere)
    -> Path(Int, sphereMapDegree(fn x => f(g(x))),
        mulInt(sphereMapDegree(f), sphereMapDegree(g))) {
    sphereMapDegreeCompose(f, g)
}
```

개별 사상에 대해서는 `sameMapDegree(f, g)`가 차수의 같음을
`Trunc(Path(Sphere -> Sphere, f, g))`와 동일시합니다. 이 절단은
호모토피가 존재한다는 사실을 기록하며 같은 두 사상 사이에 서로 다른
호모토피가 있을 수 있습니다.

위의 곱셈 법칙과 [H²에 대한 작용](../../topology/h2degree.jhp)은
하나의 [당김 정리](../../topology/sphereaction.jhp)에서 나옵니다.
정사각형 붙이기를 군의 곱셈으로 보내는 불변량은 π₂(S²)를 통해 분해됩니다.
각 정사각형에서의 값은 생성 정사각형에서의 값에 차수를 지수로 써서
[정수 거듭제곱](algebra.md#정수-지수와-정수환의-보편-성질)을 취한 것입니다.

```jihoop check
import "@libmath/secondcohomology.jhp" *

theorem pull(A: Type, D: AbelianGroup(A), f: Sphere -> K2(A, D), g: Sphere -> Sphere)
    -> Path(A, sphereH2Class(D, fn x => f(g(x))),
        intPower(fst(D), sphereH2Class(D, f), sphereMapDegree(g))) {
    sphereH2Degree(D, f, g)
}
```

덧셈 표기로 쓰면 차수만큼 곱하는 연산입니다. `pullSphereH2`는 이 작용을
준동형으로 묶습니다. `pullSphereH2Id`와 `pullSphereH2Compose`는 반변
함자의 법칙을 증명합니다. [사용 예](../../tests/spheredegree.jhp)에서는
정수 계수의 코호몰로지류 2를 차수 −1인 사상으로 당겨 −2를 얻습니다.

## 두 가지 방향

구면의 자기 사상이 동치일 필요충분조건은 차수의 절댓값이 1이라는
것입니다. [정수 단위의 판정법](../../algebra/intunits.jhp)으로 가능한
두 단위를 계산합니다. 역으로 차수의 역원을 알면 역함수 후보를 만들 수
있습니다. 양쪽 합성의 차수가 모두 1이므로 각 합성과 항등사상 사이에
호모토피가 존재합니다. [양쪽 역함수의 존재는 명제](../../foundations/reindex.jhp)이므로
절단된 두 호모토피를 증명에 사용할 수 있습니다.

```jihoop check
import "@libmath/secondcohomology.jhp" *

theorem criterion(f: Sphere -> Sphere)
    -> Equiv(BiInv(Sphere, Sphere, f), Path(Nat, absInt(sphereMapDegree(f)), suc(zero))) {
    sphereEquivalenceCriterion(f)
}

def checkDegree(n: Int) -> Bool {
    verdict(decideSphereAtDegree(sphereDegreeMap(n), n, sphereDegreeMapBeta(n)))
}

theorem accepts : Path(Bool, checkDegree(Below(zero)), true) { refl }
theorem rejects : Path(Bool, checkDegree(Above(suc(suc(zero)))), false) { refl }
```

`decideSphereAtDegree`는 증명한 차수 값을 인자로 받아 사상 자체가 추상적이어도
수치 판정을 계산할 수 있습니다. [두 대표 사상](../../topology/sphereorientation.jhp)은
항등사상과 생성 정사각형의 한 차원을 뒤집은 반사입니다. 불 값 `true`는
방향을 뒤집는다는 뜻입니다. `sphereH2Reflection`은 반사가 H²(S², A)의
모든 원소를 그 덧셈 역원으로 보냄을 증명합니다.

## 우주 안의 루프

작은 타입 X에 대해 [단일가성](univalence.md)은 우주에서 X를 기점으로
하는 루프를 X의 자기 동치와 동일시합니다. 자기 동치의 집합 절단을 취하면
작은 모형 `UniversePi1(X)`를 얻습니다.
[이 군](../../topology/universegroup.jhp)은 경로를 잇는 순서대로 자기 동치를
합성합니다. `universeUniversal`은 임의 우주의 집합으로 가는 사상의 분해에
관한 보편 성질을 증명합니다.

구면을 기점으로 할 때 [부호](../../topology/sphereaut.jhp)는 우주의 기본군을
두 원소 군과 동일시합니다. 루프를 따라 옮길 때 방향이 뒤집히면 부호가
`true`입니다. 두 루프를 이은 경로의 부호는 두 부호의 배타적 논리합입니다.

```jihoop check
import "@libmath/secondcohomology.jhp" *

theorem twoSigns : GroupIso(UniversePi1(Sphere), Bool, universeGroup(Sphere), fst(f2Add)) {
    sphereAutIso
}

theorem observe(B: Type2, s: IsSet(B)) -> Equiv(Bool -> B, Path(Type, Sphere, Sphere) -> B) {
    sphereLoopUniversal.{2}[B](s)
}

theorem reflection : Path(Bool, sphereLoopSign(ua(sphereReflection)), true) {
    sphereLoopSignReflection
}
```

이 계산은 자기 동치 공간의 연결 성분을 구합니다.
[사용 예](../../tests/orientations.jhp)에서는 반사에 해당하는 루프와 상수
루프를 구별하고 반사를 두 번 합성했을 때의 부호도 확인합니다.
