# 유도 대수기하학

단체 가환환 S에서 시작합시다. 성분환 π₀(S)는 통상적인 스킴 Spec(π₀(S))를
정의합니다. 고차 호모토피군 πₙ(S)는 각각 그 환 위의 가군입니다. 라이브러리는 이
대상들, 유도 사상과 통상적인 스킴 위의 단체 구조층을 구성합니다.

고전적 스킴에 나타나는 것은 $\pi_0(S)$입니다. 고전적 스킴이 같아도 고차
호모토피군으로 두 표현을 구별할 수 있습니다. 다음 두 예제를 비교해 보세요.

| 표현 | π₀ | π₁ | n ≥ 2일 때 πₙ |
| --- | --- | --- | --- |
| [제곱 영 확장](#1차에-놓인-가군) A ⊕ M[1] | A | M | 0 |
| A[ε]/(ε²) 위의 [자기교차](#유도-자기교차) | A | A | A |

두 예제 모두 임의의 작은 가환환 A에 대해 동작합니다. 첫 예제에서 M은 어떤 작은
A-가군이어도 됩니다. 첫 행의 π₁ ≅ M과 둘째 행의 πₙ ≅ A는 모두 A-가군 구조를
보존합니다.

[jihoop을 설치](https://jihoop-lang.github.io/jihoop/?lang=ko#install)한 뒤 저장소 최상위 디렉터리에서 아래 명령을
실행하세요. 각 증명 블록은 별개의 파일로 저장하고
`jihoop check --offline FILE.jhp`로 검사합니다.

```sh
jihoop check --offline derived/core.jhp
jihoop check --offline derived/spec.jhp
jihoop run --offline examples/shift.jhp
jihoop run --offline examples/derived.jhp
```

이원수의 다른 쓰임은 [접벡터](differential.md)와 [드람 코호몰로지](derham.md)에서
볼 수 있습니다. 그곳에서 외미분은 형식의 차수를 올립니다. 여기서 사용하는
무어 미분은 사슬의 차수를 내립니다. 두 계산은 같은 환에 대해 서로 다른 질문에
답합니다.

환 사상 $R\to A$의 표준 다항식 분해를 미분하면
[여접 복합체](cotangent.md)를 얻습니다. 이원수환에서 $A$로 가는
상수항 사상의 경우 1차 호몰로지는 $A$이고 0차 호몰로지는 사라집니다.
[유도 호지 스펙트럼 열](hodge.md)에서는 이 1차 호몰로지류에 외미분을
적용하고 두 번째 페이지 $E_2$와 세 번째 페이지 $E_3$에서 같은 류를 추적합니다.

## 불러올 모듈 선택하기

표에 있는 파일 이름 앞에 `@libmath/derived/`를 붙이세요.
[core.jhp](../../derived/core.jhp)는 표현의 대수적 구조, 호모토피 가군,
약한 동치와 분해를 이용한 텐서곱을 모아 둔 파일입니다. 기존의
`@libmath/derived.jhp`에는 자기교차 증명 전체와 일반적인 성분환, 고전적 아핀
구성이 들어 있습니다.

| 파일 | 용도 |
| --- | --- |
| [maps.jhp](../../derived/maps.jhp) | 아핀 표현을 만들고 엄밀한 사상 합성하기 |
| [reflection.jhp](../../derived/reflection.jhp) | π₀를 계산하고 이산환으로 가는 사상 만들기 |
| [pilinear.jhp](../../derived/pilinear.jhp) | `piModule`, `mapPiLinear`와 호모토피 함자 사용하기 |
| [comparison.jhp](../../derived/comparison.jhp) | 약한 동치 증명과 셋 중 둘 성질 적용하기 |
| [resolvedpi.jhp](../../derived/resolvedpi.jhp) | 분해 모형에서 통상적인 텐서곱 복원하기 |
| [classicaliso.jhp](../../derived/classicaliso.jhp) | 고전적 절단을 주어진 아핀 스킴과 동일시하기 |
| [affine.jhp](../../derived/affine.jhp) | 고전적 절단 함자로 스킴의 사상 얻기 |
| [principal.jhp](../../derived/principal.jhp) | 꼭짓점을 가역으로 만들고 그 결과의 π₀ 계산하기 |
| [locpi.jhp](../../derived/locpi.jhp) | 모든 호모토피 가군을 꼭짓점에서의 국소화와 비교하기 |
| [basiclocal.jhp](../../derived/basiclocal.jhp) | 꼭짓점을 선택하지 않고 성분에 대해 국소화하기 |
| [basicpull.jhp](../../derived/basicpull.jhp) | 단체환 사상을 따라 단면을 당겨 더 작은 기본 열린집합에 제한하기 |
| [weakopen.jhp](../../derived/weakopen.jhp) | 역상에서 약한 동치 보존하기 |
| [vertexbasic.jhp](../../derived/vertexbasic.jhp) | 꼭짓점에서의 국소화와 성분을 이용한 구성 비교하기 |
| [pisections.jhp](../../derived/pisections.jhp) | 임의의 자리스키 열린집합에서 호모토피 류 붙이기 |
| [piopenchange.jhp](../../derived/piopenchange.jhp) | 호모토피 군에 유도된 사상으로 준연접성 증명하기 |
| [spec.jhp](../../derived/spec.jhp) | Spec(π₀) 위의 구조층 구성하기 |
| [shiftaction.jhp](../../derived/shiftaction.jhp) | A ⊕ M[1]의 π₁ 위에 작용하는 π₀ 계산하기 |
| [shiftlinear.jhp](../../derived/shiftlinear.jhp) | π₁을 원래 가군 M과 동일시하기 |
| [shiftspec.jhp](../../derived/shiftspec.jhp) | Spec(A) 위에 A ⊕ M[1] 구현하기 |
| [barlinear.jhp](../../derived/barlinear.jhp) | 자기교차의 πₙ을 A-가군으로서 A와 동일시하기 |

## 표현과 호모토피

`AffinePresentation`은 타입족 `X : Nat -> Type`과 X 위의
[단체환](../../derived/simplicial.jhp) `S`의 쌍입니다.
`affinePresentationCategory`에서 사상 P → Q는 Q의 함수환에서 P의 함수환으로 가는
엄밀한 단체환 사상입니다. 통상적인 환 C에는 `discreteAffine(C)`를 씁니다.
상수환에서 S로 가는 사상은 X₀로 가는 사상으로 결정된다는 것을 `mapsFromConstant`가
증명합니다.

[무어 정규화](#무어-정규화)는 순환을 경계로 나눈 몫을 취해 호모토피를 계산합니다.
대표원에는 `piClass`, 경계를 주는 사슬을 제시할 때는 `piRelate`, 몫에서 나가는
함수를 정의할 때는 `piRec`, 그런 함수 두 개를 비교할 때는 `piExt`를 쓰세요.
`mapPi`는 실제로 이 몫에 유도되는 사상을 사용합니다. `piFunctor(n)`은 모든
차수에서 항등사상과 합성을 보존합니다.

[환 π₀](../../derived/pizero.jhp)의 바탕 타입은
`SimplicialPi[X](S, zero)`입니다. 곱셈은 꼭짓점의 동치류에서 계산됩니다.
`piZeroComponents`는 두 면 X₁ ⇉ X₀에 대한 쌍대동등자의 보편 성질을 증명합니다.
사상 X₀ → C를 갖춘 더 작은 환 C가 이미 `ComponentsRing`을 만족한다면
`componentsIdentify`로 몫을 C와 동일시합니다. 이 증명에는 사상 X₀ → C의 단면이
필요하지 않습니다.

```jihoop check
import "@libmath/derived/core.jhp" {
    AffinePresentation, Module, Nat, SimplicialPi, SimplicialRing, piCarrier, piModule,
    piZeroObject, piZeroRing, suc, times, vertexClass, zero
}

theorem multiplyVertices[X: Nat -> Type](S: SimplicialRing(X), a: X(zero), b: X(zero))
    -> Path(SimplicialPi[X](S, zero),
        times(fst(piZeroRing[X](S)), vertexClass[X](S, a), vertexClass[X](S, b)),
        vertexClass[X](S, times(fst(fst(S)(zero)), a, b))) { refl }

def higherModule(P: AffinePresentation, n: Nat)
    -> Module(piCarrier(zero, P), piCarrier(suc(n), P), snd(piZeroObject(P))) {
    piModule[fst(P)](snd(P), suc(n))
}
```

S에서 상수환으로 가는 사상은 π₀(S)를 통해 유일하게 분해됩니다.
[꼭짓점 선택과의 독립성](../../derived/discrete.jhp)이 모든 단체 연산자에
대해 이를 증명합니다. 보편 사상은 `truncationHom`입니다.

```jihoop check
import "@libmath/algebra/ring.jhp" { CommRing }
import "@libmath/algebra/ringhom.jhp" { RingHom }
import "@libmath/data/nat.jhp" { Nat, zero }
import "@libmath/derived/discrete.jhp" { mapsToConstant }
import "@libmath/derived/pi.jhp" { SimplicialPi }
import "@libmath/derived/pizero.jhp" { piZeroComponents, piZeroRing, vertexHom }
import "@libmath/derived/simplicial.jhp" {
    SimplicialHom, SimplicialRing, constantFamily, constantRing
}

theorem discreteTarget[X: Nat -> Type, B: Type](S: SimplicialRing(X), D: CommRing(B))
    -> Equiv(RingHom(SimplicialPi[X](S, zero), B, piZeroRing[X](S), D),
        SimplicialHom[X, constantFamily(B)](S, constantRing(D))) {
    mapsToConstant[X, SimplicialPi[X](S, zero), B](S, piZeroRing[X](S),
        vertexHom[X](S), piZeroComponents[X](S), D)
}
```

[가군 작용](../../derived/pimodule.jhp)은 n-순환에 꼭짓점의 상수 n-단체를
곱합니다. 왜 이 작용이 꼭짓점의 동치류에만 의존하는지 살펴봅시다. b − a가 변 z의
경계라고 합시다. 순환 x에 대해 [각기둥](../../derived/prism.jhp)은 x의
퇴화와 z의 복사본을 곱한 항 n+1개에 번갈아 부호를 붙여 더합니다. 이웃한 면은
상쇄되고 마지막 면은 (b − a)x입니다. 따라서 ax와 bx가 같은 동치류를 줍니다.
`piActionZero`는 0차에서 곱셈을 복원합니다. 사상 f에 대해 `mapPiLinear`는
`mapPiZero`를 따라 스칼라를 제한한 뒤의 선형성을 줍니다. 계수 사상 A → X₀가 있으면
`piOver`로 A가 X₀ → π₀(S)를 통해 작용하게 할 수 있습니다. `PiModuleIso`는 이
가군을 통상적인 A-가군과 비교합니다.
[순방향과 역방향 사상](../../algebra/moduleiso.jhp)은 모두 선형입니다.

[약한 동치](../../derived/weak.jhp)는 f가 **모든** 차수에서 유도하는
사상에 역함수가 있을 것을 요구합니다. 라이브러리는 항등, 합성과 양쪽 소거 법칙을
증명합니다. `DiscreteRing[X](S)`는 양의 차수의 각 호모토피군이 수축 가능하다는
조건입니다. 약한 동치는 이 조건을 양방향으로 보존합니다.
[절단 판정 기준](../../derived/comparison.jhp)은 이 조건을 S → const
π₀(S)가 약한 동치라는 명제와 동일시합니다.

```jihoop check
import "@libmath/data/nat.jhp" { Nat, zero }
import "@libmath/derived/comparison.jhp" { DiscreteRing, truncationCriterion }
import "@libmath/derived/pi.jhp" { SimplicialPi }
import "@libmath/derived/pimap.jhp" { WeakEquivalence }
import "@libmath/derived/pizero.jhp" { piZeroRing }
import "@libmath/derived/reflection.jhp" { truncationHom }
import "@libmath/derived/simplicial.jhp" { SimplicialRing, constantFamily, constantRing }

theorem discardHigher[X: Nat -> Type](S: SimplicialRing(X), d: DiscreteRing[X](S)) ->
    WeakEquivalence[X, constantFamily(SimplicialPi[X](S, zero))](
        S, constantRing(piZeroRing[X](S)), truncationHom[X](S)) {
    fst(truncationCriterion[X](S))(d)
}
```

예를 들어 [augmentationWeak](../../derived/resolutionmaps.jhp)는 바
분해의 확대 사상이 약한 동치임을 증명합니다. 잉여 사상을 따라 분해의 밑을 바꾸면
π₀ 위에 동형을 유도하는 사상을 얻습니다. 𝔽₂에서 `pullResolutionNotWeak`는 π₁을
이용해 이 사상이 약한 동치일 가능성을 배제합니다.

## 1차에 놓인 가군

[분할 확장](../../algebra/trivialextension.jhp)은 다음 연산을 씁니다.

$$
(a,x)\cdot(b,y) = (ab,\,ay+bx).
$$

순수한 가군 원소 두 개의 곱은 0입니다.
[squareZeroShift](../../derived/shift.jhp)에서는 n+1개 꼭짓점에서 M으로
가는 함수의 가군을 상수 함수로 나눕니다. 마지막 꼭짓점에서 0이 되는 대표원을
택합니다. 단체 연산자는 함수를 당겨 온 뒤 새로운 기점에서의 값을 뺍니다.

- `shiftComponents`는 성분환을 A와 동일시합니다.
- [shiftHomotopy](../../derived/shiftone.jhp)는 한 변의 자유로운 값을
  읽고 π₁ ≅ M의 두 역법칙을 줍니다.
- [shiftModuleIso](../../derived/shiftlinear.jhp)는 이 동형이 스칼라
  작용을 보존함을 증명합니다. 계수 사상은 a를 (a,0)으로 보냅니다.
- [shiftHigher](../../derived/shiftnormal.jhp)는 n ≥ 2에서 πₙ이 수축
  가능함을 보입니다. 처음 두 면이 모든 꼭짓점을 덮고 기점을 유지하므로 정규화한
  사슬이 이미 0입니다.
- [shiftMap](../../derived/shiftmap.jhp)은 선형 사상 M → N을 단체환
  사상으로 바꿉니다. `shiftCoordinateBeta`에 의해 π₁에 유도되는 사상은 원래의 선형
  사상으로 계산됩니다.

```jihoop check
import "@libmath/algebra/module.jhp" { Module, scalar }
import "@libmath/algebra/ring.jhp" { CommRing }
import "@libmath/derived/shiftaction.jhp" { shiftScalar, shiftScalarBeta }

theorem actOnGenerator[A: Type, M: Type](C: CommRing(A), V: Module(A, M, C), a: A, x: M)
    -> Path(M, shiftScalar[A, M](C, V, a, x), scalar[A, M](C, V, a, x)) {
    shiftScalarBeta[A, M](C, V, a, x)
}
```

[두 점 예제](../../examples/shift.jhp)는 A = 𝔽₂ × 𝔽₂로 두고 첫 사영을 통해 M =
𝔽₂를 가군으로 봅니다. π₁에 동치류를 쓰고 π₀의 동치류를 곱한 뒤 M에서 결과를
읽습니다. 두 멱등원은 생성자에 서로 다르게 작용합니다.

```text
A = F2 x F2,  M = F2 via the first projection
A + M[1]    pi_0 = A,  pi_1 = M,  pi_n = 0 for n >= 2
e        e*[0]  e*[1]
(0,0)    0      0
(1,0)    0      1
(0,1)    0      0
(1,1)    0      1
```

[두 점 스킴](geometry.md) 위에서 이에 대응하는 단체층은 다음과 같습니다.

```jihoop check
import "@libmath/algebra/f2.jhp" { f2CommRing }
import "@libmath/algebra/module.jhp" { Module, regularModule, restrictScalars }
import "@libmath/derived/realization.jhp" { SimplicialStructure }
import "@libmath/derived/shiftspec.jhp" { shiftedStructure }
import "@libmath/geometry/scheme.jhp" { affineScheme }
import "@libmath/geometry/twopoints.jhp" { F2Pair, coordinateHom, twoRing }

def onFirstPoint : Module(F2Pair, Bool, twoRing) {
    restrictScalars[F2Pair, Bool, Bool](twoRing, f2CommRing, coordinateHom(false), regularModule(f2CommRing))
}

def twoPointStructure : SimplicialStructure(affineScheme(twoRing)) {
    shiftedStructure[F2Pair, Bool](twoRing, onFirstPoint)
}
```

## 절단과 국소환

[고전적 절단](../../derived/affine.jhp)은 P를 `classicalAffine(P)`로
보내고 화살표를 스킴의 사상으로 보냅니다. 증명은 함자 π₀에 이어 반변 함자 Spec을
사용합니다. `classicalWeakIso`는 임의의 약한 동치에 대해 역방향 스킴 사상을
구성합니다. 상수환에서 `discreteTruncation`은 원래 아핀 스킴을 복원합니다.

```jihoop check
import "@libmath/derived/affine.jhp" { classicalMap }
import "@libmath/derived/classical.jhp" { classicalAffine }
import "@libmath/derived/simplicial.jhp" { AffinePresentation, SimplicialHom }
import "@libmath/geometry/scheme.jhp" { SchemeMorphism }

def truncateMap(P: AffinePresentation, Q: AffinePresentation,
    f: SimplicialHom[fst(Q), fst(P)](snd(Q), snd(P)))
    -> SchemeMorphism(classicalAffine(P), classicalAffine(Q)) {
    classicalMap(P, Q, f)
}
```

이미 π₀의 더 작은 표현을 알고 있다면
[`affineWithComponents`](../../derived/classicaliso.jhp)를 쓰세요. 첫
사영은 주어진 표현이고 둘째는 지정된 스킴에서 그 표현의 고전적 절단으로 가는 스킴
동형입니다. 검사기는 이 동형을 불투명하게 취급합니다. 계수환을 특수화해도 첫
사영은 여전히 계산됩니다.

```jihoop check
import "@libmath/algebra/f2.jhp" { f2CommRing }
import "@libmath/algebra/module.jhp" { Module, regularModule, restrictScalars }
import "@libmath/algebra/ring.jhp" { CommRing }
import "@libmath/data/nat.jhp" { zero }
import "@libmath/derived/classicaliso.jhp" { AffineWithTruncation, affineWithComponents }
import "@libmath/derived/shift.jhp" {
    ShiftRing, shiftComponents, shiftProjection, shiftedAffine, squareZeroShift
}
import "@libmath/derived/simplicial.jhp" { AffinePresentation }
import "@libmath/geometry/scheme.jhp" { affineScheme }
import "@libmath/geometry/twopoints.jhp" { F2Pair, coordinateHom, twoRing }

def shiftedModel[A: Type, M: Type](C: CommRing(A), V: Module(A, M, C)) ->
    AffineWithTruncation(affineScheme(C)) {
    affineWithComponents[ShiftRing(A, M, fst(V)), A](squareZeroShift[A, M](C, V), C,
        fst(shiftProjection[A, M](C, V))(zero), shiftComponents[A, M](C, V))
}

def firstFiber : Module(F2Pair, Bool, twoRing) {
    restrictScalars[F2Pair, Bool, Bool](twoRing, f2CommRing, coordinateHom(false), regularModule(f2CommRing))
}

def withTwoPoints : AffineWithTruncation(affineScheme(twoRing)) {
    shiftedModel[F2Pair, Bool](twoRing, firstFiber)
}

theorem samePresentation : Path(AffinePresentation, fst(withTwoPoints),
    shiftedAffine[F2Pair, Bool](twoRing, firstFiber)) { refl }
```

기저 열린집합 D(f)에 대해 f를 대표하는 꼭짓점 a를 고릅니다.
[주 국소화](../../derived/principal.jhp)는 각 차수에서 a의 상수 단체를
가역으로 만듭니다. `principalComponents`는 임의의 성분환 표현 h : X₀ → A에 대해
π₀를 A[1/h(a)]로 계산합니다. 엄밀한 사상이 0차에서 a를 가역원으로 보내면 이
국소화를 통해 분해됩니다.

```jihoop check
import "@libmath/algebra/localring.jhp" { IsUnit }
import "@libmath/data/nat.jhp" { Nat, zero }
import "@libmath/derived/locuniversal.jhp" { liftSimplicial }
import "@libmath/derived/principal.jhp" { invertsVertex, principalAffine, principalDen }
import "@libmath/derived/simplicial.jhp" { SimplicialHom, SimplicialRing }

def factorOnOpen[X: Nat -> Type, Y: Nat -> Type](S: SimplicialRing(X), a: X(zero),
    T: SimplicialRing(Y), f: SimplicialHom[X, Y](S, T),
    u: IsUnit(fst(T)(zero), fst(fst(f)(zero))(a)))
    -> SimplicialHom[fst(principalAffine[X](S, a)), Y](snd(principalAffine[X](S, a)), T) {
    liftSimplicial[X, Y](S, principalDen[X](S, a), T, f, invertsVertex[X, Y](S, a, T, f, u))
}
```

더 일반적으로 [SimplicialDen](../../derived/localization.jhp)은 차수마다
모든 연산자가 보존하는 곱셈 집합을 지정합니다. `liftSimplicialBeta`가 분해를,
`localDiagramExt`가 유일성을 증명합니다.
[localizedComponents](../../derived/loccomponents.jhp)에는 0차 분모가
목표의 분모로 가고 목표의 각 분모에 원상이 존재한다는 조건도 필요합니다.

Spec(A)의 점 p에 대해 [simplicialStalk](../../derived/stalks.jhp)는 확대
사상 S → const A를 따라 소 필터를 당겨 옵니다. 그 결과 모든 차수에서 국소환을
얻습니다. A = π₀(S)인 표준 확대 사상에서는 이들의 성분환이 통상적인 국소환
Aₚ입니다. [derivedSpec](../../derived/spec.jhp)은 이 줄기들로 단체층을
만듭니다. n차에서는 Spec(Xₙ) 위의 통상적인 구조층의 역상을 씁니다. 연산자 h는 국소
분수 b/s를 h(b)/h(s)로 보냅니다.

```jihoop check
import "@libmath/derived/classical.jhp" { classicalAffine }
import "@libmath/derived/sections.jhp" { sectionFamily, simplicialSections }
import "@libmath/derived/simplicial.jhp" { AffinePresentation, SimplicialRing }
import "@libmath/derived/spec.jhp" { derivedSpec }
import "@libmath/geometry/scheme.jhp" { schemeSpace }
import "@libmath/geometry/space.jhp" { Open }

def sectionsOf(P: AffinePresentation, U: Open(schemeSpace(classicalAffine(P))))
    -> SimplicialRing.{1}(sectionFamily(schemeSpace(classicalAffine(P)), fst(derivedSpec(P)), U)) {
    simplicialSections(schemeSpace(classicalAffine(P)), fst(derivedSpec(P)), U)
}
```

타입 `SimplicialStructure(X)`는 각 줄기의 성분환이 X의 통상적인 구조층의 줄기와
일치하는 단체층을 기록합니다. `discreteStructure`는 임의의 스킴 위에서 상수인 예를
줍니다.
[유도 스킴의 정의](https://www.math.univ-toulouse.fr/~btoen/dagems.pdf#page=19)에
나오는 고차 준연접 조건은 이 레코드의 범위 밖입니다. 라이브러리는 엄밀한 표현을
다룹니다. 약한 동치에 관해 국소화한 범주를 구성하거나 유도 스킴의 일반적인 내림을
증명하지는 않습니다.

### 단체를 순환에 곱하기

$b\in S_n$의 낮은 꼭짓점이 나타내는 류를 $\tau_n(b)$라고 씁니다.
[이 사상](../../derived/simplexclass.jhp)은 모든 단체 연산자와 호환됩니다.
무어 순환 $x$에 대해 $bx$도 순환이고,
[simplexAction](../../derived/simplexaction.jhp)은
$[bx]=\tau_n(b)\cdot[x]$를 증명합니다. 따라서 단체 위에서 값이 변하는
분모도 사용할 수 있습니다.

증명에서는 단체 연산자의 각 절단과 매개변수 $u$의
[최솟값](../../derived/clamp.jhp)을 취합니다. $u$가 최소 절단에서 최대
절단까지 움직이면 낮은 꼭짓점에 고정된 상수 단체와 원래 단체가 이어집니다.
여기에 $x$의 해당 퇴화 단체를 곱해
[정규화된 프리즘](../../derived/scalarboundary.jhp)을 만듭니다. 마지막 면은
$bx$에서 상수 단체와 $x$의 곱을 뺀 값입니다.

$A\oplus M[1]$에서 스칼라 성분이 $a$인 변은 모두 $\pi_1=M$에
$x\mapsto ax$로 작용합니다. 가군 성분을 임의로 두고 $a=1$인
[예제](../../tests/simplexaction.jhp)는 `jihoop test imports/simplexaction`으로 확인합니다.

### 모든 호모토피 가군의 국소화

단체 가환환 $S$의 임의의 꼭짓점 $a$를 고르고 각 차수에서 $a$의 상수 단체를
가역으로 만든 단체환을 $T$라고 합시다. 0을 포함한 모든 $n$에 대해
[piLocalization](../../derived/locpi.jhp)은 다음 $\pi_0(S)[1/[a]]$-가군 동형을 줍니다.

$$
\pi_0(S)[1/[a]]\otimes_{\pi_0(S)}\pi_n(S)\;\cong\;\pi_n(T).
$$

`piLocalizationWithLaw`의 둘째 사영은 $1\otimes x$의 상이 국소화로 유도된
류임을 증명합니다. 같은 차수별 분수 조건을 만족하고 0차에서 $a$를 가역원으로
보내는 다른 단체 사상에도 적용됩니다. 표준 구성에 필요한 두 증명은
[locprincipal.jhp](../../derived/locprincipal.jhp)가 제공합니다.

순환을 들어 올릴 때 먼저 분모를 없앱니다. 분자의 각 면은 어떤 거듭제곱을
곱하면 사라집니다. [유한 개의 조건을 모아서](../../data/slotbound.jhp)
모든 면에 공통인 지수를 얻습니다. 각 동치류의 대표를 일괄적으로 선택할 필요가
없습니다. 반대로 국소화한 두 류가 같으면 그 차이의 경계를 주는 사슬을 들어
올리고 마지막 면에 대한 등식의 분모를 없앱니다. 이렇게 얻은 거듭제곱을 곱하면
원래의 두 류가 같아집니다. [가군의 국소화 판정법](geometry.md#가군의-국소화)을
적용하면 증명이 끝납니다.

일반 정리는 `jihoop check --offline derived/locpi.jhp`로,
[표준 구성에 적용한 예](../../tests/locpi.jhp)는 `jihoop test imports/locpi`로
확인하세요. 후자는 전체 한도 3,200만과 기본 선언별 한도를 사용합니다.

### 차수에 따라 달라지는 분모

각 $D_n\subseteq S_n$이 곱셈에 대해 닫혀 있고 1을 포함하며 모든 단체
연산자가 분모를 분모로 보낸다고 합시다. $T_n=S_n[D_n^{-1}]$로 놓고
표준 사상을 $i$, $D_0$의 $A=\pi_0(S)$에서의 상을 $U$라고 씁니다.
[같은 상의 다른 표현](../../derived/componentden.jhp)을 주어도 됩니다.
[localizedPiFractions](../../derived/localizedpi.jhp)는 모든 $n$에 대해 다음을 증명합니다.

* $u\in U$의 상은 $\pi_0(T)$에서 가역입니다.
* 임의의 $y\in\pi_n(T)$에 대해 $i(u)y=i(x)$인 $u\in U$와 $x\in\pi_n(S)$가 존재합니다.
* $i(x)=i(x')$이면 $ux=ux'$인 $u\in U$가 존재합니다.

여기서 존재는 명제적 절단으로 표현합니다. 분자의 각 면에 서로 다른 분모가
필요할 수 있습니다. [퇴화 사상](../../derived/facesection.jhp)으로 분모들을
같은 차수로 올려 곱하면 [모든 면 조건](../../derived/denfaces.jhp)이
한꺼번에 성립합니다. 경계를 주는 사슬의 경우에는 분모의
[마지막 면](../../derived/denboundary.jhp)이 경계 등식에 들어갑니다.
퇴화 단체를 한 번 더 곱해 정규화 조건을 보존하면서 그 등식의 분모를 없앱니다.

[일반적인 상과 주어진 소 필터에서의 단체환 줄기](../../tests/piden.jhp)에
적용한 예는 `jihoop test imports/piden`으로 확인합니다.

세 가지 조건을 묶은 것이 `PiDenFractions`입니다. 이 증명을
[piDenRingEquiv](../../derived/pidenring.jhp)와
[piDenComparison](../../derived/pideniso.jhp)에 넘기면 다음 동형을 얻습니다.

$$
A[U^{-1}]\cong\pi_0(T),\qquad
A[U^{-1}]\otimes_A\pi_n(S)\cong\pi_n(T).
$$

오른쪽 가군의 스칼라 작용은 첫 번째 환 동형을 따릅니다.
`piDenRingAt`은 $a/1$의 상을 계산합니다. `piDenComparison`의 둘째
사영은 $1\otimes x$가 $\pi_n(i)(x)$로 간다는 증명입니다.
[piDenBaseChange](../../derived/pidenextension.jhp)는 $\pi_0(T)$ 위에서의
스칼라 확장 보편 성질을 줍니다. 특히 $U$를 점 $p$의 소 필터로 놓으면
같은 증명으로 [단체환 줄기](../../derived/stalkpi.jhp)의 호모토피를 구합니다.

[일반 동형](../../tests/pideniso.jhp)과
[줄기에 적용한 예](../../tests/pistalkiso.jhp)는
`jihoop test imports/pideniso imports/pistalkiso`로 검사합니다.

### 모든 기본 열린집합 위의 단체환

$A=\pi_0(S)$라 합시다. 성분 $f\in A$만 주어져도 꼭짓점을 고르지 않고
기본 열린집합을 지정할 수 있습니다. [openDen](../../derived/openden.jhp)은
차수 $m$에서 다음 곱셈적 집합을 사용합니다.

$$
  U_{f,m}=\{b\in S_m\mid D(f)\subseteq D(\tau_m b)\}.
$$

여기서 $\tau_m$은 단체를 그 성분으로 보냅니다. 이 집합은
[$f$의 거듭제곱들의 포화](../../constructive/saturation.jhp)의
[역상](../../derived/preimageden.jhp)입니다. $b$가 이 집합에 속하면
어떤 $f^k$가 $\tau_m b$의 배수라는 명제적 절단을 얻습니다.
지수를 미리 고르거나 소 아이디얼을 가정할 필요가 없습니다.

[basicSimplicial](../../derived/basiclocal.jhp)은 이 집합들에 대해
국소화합니다. 단체 연산자는 분자와 분모에 각각 작용합니다.
$D(g)\subseteq D(f)$이면 $U_{f,m}\subseteq U_{g,m}$이므로
[basicRestrict](../../derived/basicrestriction.jhp)는 엄밀한 단체환 사상입니다.
이 사상은 [$S$에서 오는 사상과 가환](../../derived/basictriangle.jhp)하며
[항등 및 합성 법칙](../../derived/basiclaws.jhp)을 만족합니다. 포함 관계는
$A$에서만 성립해도 됩니다. 성분환의 가역원을 $S_0$로 들어 올린
임의의 원소가 가역원이라는 가정도 쓰지 않습니다.

[basicPiFractions](../../derived/basicfractions.jhp)는 호모토피 군에서
분모의 가역성, 분모 제거, 등식 판정을 증명합니다.
[검사한 예제](../../tests/basicsections.jhp)는 같은 열린집합의 두 표현 사이를
왕복하고, 단체 연산자가 분수에 작용한 결과를 반사성으로 확인합니다.
`jihoop test imports/basicsections`로 실행할 수 있습니다.

### 호모토피 가군의 제한 사상

각 $f\in\pi_0(S)$에 대해 $D(f)$에서 $\pi_n(S)$의
[텐서곱 표현](geometry.md#가군-표현-사이의-제한-사상)을 쓰면 모든 성분의
대표를 고르지 않고도 제한 사상을 정의할 수 있습니다. 꼭짓점 $a$와 앞의 조건을
만족하는 차수별 국소화 $S\to T$가 주어지면 [piChart](../../derived/locchart.jhp)는
$D([a])$에서 $\pi_n(T)$ 자체를 사용합니다. 텐서곱 표현과의 동형은 제한 사상과
가환합니다.

**꼭짓점 환** $S_0$에서 $D(b)\subseteq D(a)$가 성립하면
[vertexRestrict](../../derived/locrestrict.jhp)는 엄밀한 단체환 사상
$S[1/a]\to S[1/b]$를 만들고 항등 및 합성 법칙을 증명합니다.
이 포함은 [성분 환에서도 성립합니다](../../derived/vertexopen.jhp).
포함이 $\pi_0(S)$에서만 주어지면 성분 환의 가역원을 엄밀한 가역원으로
들어 올릴 수 있다는 보장은 없습니다. 이때도 가군의 제한 사상은 존재합니다.

[piArrowUnique](../../derived/piarrow.jhp)는 원래 류의 상과 $\pi_0(S)$의
작용만으로 두 사상이 같은지 판정합니다. `piTriangle`과 함께 적용하면
$S$ 위에서 두 국소화를 잇는 임의의 엄밀한 사상이 호모토피 군에 유도하는
사상은 가군의 제한 사상과 같습니다. [통합 검사](../../tests/pichart.jhp)는
표준 국소화 두 개와 그 사이의 엄밀한 제한 사상도 대입합니다.
`jihoop test imports/pichart`로 실행하며 등록된 전체 한도는 4,800만입니다.

이제 모든 $n$에 대해 $M=\pi_n(S)$에
[기저에서의 층 조건](geometry.md#기저에서의-층-조건)을 적용할 수 있습니다.
[검사한 예제](../../tests/pisheaf.jhp)는 `piModule`에 `tensorSheaf`를
적용하여 이 준연접층을 구성합니다. `piChart`와 함께 쓰면 주어진 모든
기본 국소화에서의 값을 알 수 있습니다. `jihoop test imports/pisheaf`로
확인하세요. 단체환 전체의 내림에는 고차 호모토피의 정합성이 더 필요합니다.

국소화 $S\to T_i$가 주어진 $D([a_i])$들의 덮개에서는 같은 예제의
`recoverPi`가 서로 일치하는 $y_i\in\pi_n(T_i)$로부터 유일한
$x\in\pi_n(S)$를 복원합니다. 결론에는 원래 사상이 호모토피 군에 유도하는
사상이 직접 등장합니다. 교집합에서는 $[a_i][a_j]$에서의 텐서곱 표현으로
비교합니다.

### 자리스키 프레임 위의 호모토피 층

$T_f$를 `basicSimplicial(S,f)`로 두고 $B_f=\pi_0(T_f)$라 합시다.
사상 $A\to B_f$는 $B_f$를 $A[1/f]$로 나타냅니다.
[환의 비교 동형](../../derived/piopenring.jhp)은 $a/1$을 $a$의 상으로 보냅니다.
$D(g)\subseteq D(f)$일 때 이 동형의 [자연성](../../derived/piopennatural.jhp)에
의해 단체환의 제한 사상에 $\pi_0$을 적용한 결과가 통상적인 함수의
제한 사상과 일치합니다.

각 $n$에 대해 $D(f)$에 $\pi_n(T_f)$를 대응시키고 단체환의 제한 사상
$r$이 유도한 $\pi_n(r)$을 사용합니다.
[기저 위의 층 정리](../../derived/piopensheaf.jhp)는 임의의 작은 기본
열린집합 덮개에서 일치하는 원소들을 유일하게 붙입니다. 임의의 열린집합
$U$에서 [piSections](../../derived/pisections.jhp)는 $D(f)\subseteq U$인
모든 기본 열린집합 위의 호환되는 값들을 모읍니다. `piOpenSheaf`는
이것이 층임을 증명하고, `piBasicSections`는 $D(f)$에서 평가하면
$\pi_n(T_f)$를 복원한다는 동치를 줍니다.

준연접성도 이 사상들로 직접 확인할 수 있습니다. $D(g)\subseteq D(f)$일 때
[piOpenBaseChange](../../derived/piopenchange.jhp)와
[piExtensionIso](../../derived/pibaseiso.jhp)는 다음 동형을 줍니다.

$$
 B_g\otimes_{B_f}\pi_n(T_f)\;\cong\;\pi_n(T_g),
 \qquad 1\otimes x\longmapsto\pi_n(r)(x).
$$

$S$에서 출발하는 두 사상이 모두 스칼라 확장을 유도하므로 가환 삼각형에서
[첫 번째 확장을 소거](../../derived/pirestriction.jhp)하면 됩니다.
환의 비교 동형을 통해 계수환을 바꾸면
[piChartRestriction](../../derived/pichartrestriction.jhp)에 의해 이 사상들은
$\pi_n(S)$에 [대응하는 가군 층](geometry.md#가군-표현-사이의-제한-사상)의 제한 사상과 일치합니다. 여기서 증명한 층 조건은
각 호모토피 가군에 대한 것입니다. 단체환 전체의 호모토피 정합적인 내림은
별개의 문제입니다.

[표준 층](../../tests/pibasis.jhp), [텐서곱 동형](../../tests/piquasicoherent.jhp),
[단면과 스칼라 작용의 일치](../../tests/piopennatural.jhp)를
`jihoop test imports/pibasis imports/piquasicoherent imports/piopennatural`로
확인할 수 있습니다.

### 당김과 약한 동치

단체환 사상 $h:S\to T$와 두 원소 $f\in\pi_0(S)$, $g\in\pi_0(T)$가
$D(g)\subseteq D(\pi_0(h)(f))$를 만족한다고 합시다.
[기본 열린집합의 당김](../../derived/basicpull.jhp)은 두 국소화 사이의
단체환 사상을 줍니다. 이 사상과 양쪽의 국소화 사상이 이루는 사각형은
가환합니다. 항등 사상을 따라 당기면 기존의
[제한 사상](../../derived/pullidentity.jhp)과 일치합니다. 두 사상을 연달아
적용할 때는 [overCompose](../../derived/overlaws.jhp)가 필요한 포함 관계를
만들고, [basicPullCompose](../../derived/pullcomposition.jhp)가 두 번 당긴 결과와
합성 사상을 따라 한 번에 당긴 결과가 같음을 증명합니다.

역상 전체를 택해 $g=\pi_0(h)(f)$라 둡시다. $\pi_n(h)$가 동치이면
국소화한 사상도 $n$차에서 동치입니다. [증명](../../derived/weakpower.jhp)에서는
계수환이 달라지는 경우까지 포함해 가환 사각형 양쪽의 분수를 비교합니다.
모든 차수에 적용하면 [약한 동치](../../derived/weakopen.jhp)가 보존됩니다.
더 작은 열린집합을 택하면 공역에 국소화가 한 번 더 일어날 수 있으므로
일반적으로 이 결론을 내릴 수 없습니다.

[당김의 법칙](../../tests/basicpull.jhp)과
[실제 국소화 사이의 약한 동치](../../tests/weakopen.jhp)를
`jihoop test imports/basicpull imports/weakopen`으로 확인할 수 있습니다.

### 두 국소화의 비교

꼭짓점 $a\in S_0$를 택하고 $f=[a]$라 둡시다. 성분을 이용해 국소화하면
0차에서 $a$의 상은 가역원입니다. $D(f)\subseteq D([a])$이기 때문입니다.
따라서 [꼭짓점에서의 보편 성질](../../derived/vertexlocal.jhp)로
$a$의 상수 단체들의 거듭제곱에 대한 국소화에서 $U_{f,m}$에 대한 국소화로
가는 [비교 사상](../../derived/vertexbasic.jhp)을 얻습니다. 이 사상은
$S$에서 출발하는 두 사상과 가환합니다.

두 구성 모두 성분환에서 $f$를 가역으로 만들고, 모든 호모토피군에서
분모 제거와 등식 판정에 대한 같은 조건을 만족합니다.
[weakPowerTriangle](../../derived/weaktriangle.jhp)을 적용하면 비교 사상이
약한 동치임을 알 수 있습니다. $f=0$인 경우도 포함됩니다. 포함 관계가
이미 $S_0$에서 성립하면
[국소화에서 나가는 사상의 유일성](../../derived/localsquare.jhp)에 의해
두 제한 사상이 비교 사상과 가환합니다.

[동치](../../tests/weakvertex.jhp)와 그 [자연성](../../tests/vertexnatural.jhp)을
`jihoop test imports/weakvertex imports/vertexnatural`로 확인할 수 있습니다.

## 분해를 이용한 텐서곱

임의의 대수에서 시작하는 함자적 구성은 [단체 다항식 대수](resolution.md)를 보세요.

R → A와 R → B에 대해 [ResolvedTensor](../../derived/resolved.jhp)는 단체
R-대수 구조를 가지며 각 차수에서 유한 자유 R-가군인 지정된 분해 P → A와 P ← R →
B의 엄밀한 푸시아웃 T를 기록합니다. 차수별 기저 원소 수이 있으면
`standardBasis`를, 이름이 있고 유한하게 열거할 수 있는 인덱스에는 `FiniteBasis`를
쓰세요. [바 구성의 인덱스](../../derived/ranks.jhp)는 크기가 2ⁿ입니다.

[resolvedPiZero](../../derived/resolvedpi.jhp)는 π₀(T)가 통상적인 텐서곱
A ⊗_R B임을 보입니다. 두 환 사상과 가환 사각형, 임의의 가환환으로 가는 유일한
분해를 제공합니다. 증명은 상수환에 대해 푸시아웃의 성질을 검사합니다.
[단위 예제](../../derived/unit.jhp)에서는 P = const R로 두며 모든
차수에서 기저 원소가 하나입니다.

```jihoop check
import "@libmath/algebra/pushout.jhp" { RingTensor }
import "@libmath/algebra/ring.jhp" { CommRing }
import "@libmath/algebra/ringhom.jhp" { RingHom, idRingHom }
import "@libmath/data/nat.jhp" { zero }
import "@libmath/derived/pi.jhp" { SimplicialPi }
import "@libmath/derived/pizero.jhp" { piZeroRing }
import "@libmath/derived/resolvedpi.jhp" { resolvedPiZero }
import "@libmath/derived/simplicial.jhp" { constantFamily, constantRing }
import "@libmath/derived/unit.jhp" { tensorUnit, unitBasis }

theorem ordinaryUnit[R: Type, B: Type](C: CommRing(R), D: CommRing(B), k: RingHom(R, B, C, D))
    -> RingTensor[R, R, B, SimplicialPi[constantFamily(B)](constantRing(D), zero)](
        C, C, D, piZeroRing[constantFamily(B)](constantRing(D)), idRingHom(C), k) {
    resolvedPiZero[R, R, B, constantFamily(B)](C, C, D, idRingHom(C), k, constantRing(D), unitBasis,
        tensorUnit[R, B](C, D, k))
}
```

R = A[ε]/(ε²)일 때 [이원수 모형](../../derived/model.jhp)은 임의의 오른쪽
사상 h : R → B를 받습니다. `dualBaseChange`의 끝점은 h(ε)입니다. 정규화한 미분은
이 끝점을 곱하는 연산이므로 0이 아닐 수도 있습니다. B = R로 두고 h를 항등사상으로
택하면 원래 분해를 복원합니다. B = A로 두고 h를 잉여 사상으로 택하면 다음 예제를
얻습니다.

## 유도 자기교차

$k=\mathbb F_2$, $R=k[\varepsilon]/(\varepsilon^2)$로 둡니다. 사상 $R\to k$는
$\varepsilon$을 0으로 보냅니다. 스킴 위에서는
[이원수 안의 한 점](geometry.md#0이-아닌-멱영원이-있는-점)을 줍니다. Spec(R)
위에서 이 점을 자기 자신과 교차시켜 봅시다.

- 통상적인 당김은 Spec(k)입니다.
- 유도 당김은 단체 함수환 B를 갖습니다. 성분환은 k이고 0을 포함한 **모든** 자연수
  n에 대해 πₙ(B)는 k-가군으로서 k와 동형입니다.

함수환을 써서 차이를 나타내면 다음과 같습니다.

$$
\begin{aligned}
k\otimes_R k &\cong k,\\
\pi_n\!\left(k\otimes_R^{\mathbb L} k\right) &\cong k \qquad (n \ge 0).
\end{aligned}
$$

[계산을 실행](https://jihoop-lang.github.io/libmath/?lang=ko&example=derived#playground)하거나
저장소 최상위 디렉터리에서 예제 전체를 검사하세요.

```sh
jihoop check --offline derived.jhp
jihoop run --offline examples/derived.jhp
```

```text
F2 tensor^L_R F2,  R = F2[e]/(e^2)
n   d_(n+1)(1)    over F2     [0]  [1]
0   e             0           0    1
1   e             0           0    1
2   e             0           0    1
```

[예제](../../examples/derived.jhp)는 밑 바꾸기 전후에 n+1차 생성자에서 n차로
들어오는 미분을 읽습니다. 마지막 두 열에서는 각 계수를 n차의 몫으로 보냈다가 다시
읽습니다. 표는 세 차수를 표본으로 보여 줍니다. 다음
[정리](../../derived/point.jhp)는 n을 인자로 받습니다.

```jihoop check
import "@libmath/algebra/f2.jhp" { f2Add }
import "@libmath/algebra/hom.jhp" { GroupIso }
import "@libmath/data/nat.jhp" { Nat }
import "@libmath/derived/pi.jhp" { simplicialPiGroup }
import "@libmath/derived/point.jhp" { PointPi, pointClass, pointDistinct, pointHomotopy }
import "@libmath/derived/truncation.jhp" { derivedPoint }
import "@libmath/foundations/empty.jhp" { Empty }

theorem allDegrees(n: Nat)
    -> GroupIso(PointPi(n), Bool, simplicialPiGroup[fst(derivedPoint)](snd(derivedPoint), n), fst(f2Add)) {
    pointHomotopy(n)
}

theorem oneSurvives(n: Nat) -> Path(PointPi(n), pointClass(n, true), pointClass(n, false)) -> Empty {
    pointDistinct(n)
}
```

0차의 계수는 각 차수의 최고차항 계수에 통상적인 곱셈으로 작용합니다.
[선형 동형](../../derived/barlinear.jhp)은 `barHomotopy`와 같은 몫 사상과
좌표 사상을 씁니다.

```jihoop check
import "@libmath/algebra/f2.jhp" { f2CommRing }
import "@libmath/algebra/module.jhp" { regularModule }
import "@libmath/algebra/ringhom.jhp" { idRingHom }
import "@libmath/data/nat.jhp" { Nat }
import "@libmath/derived/bar.jhp" { simplicialBar }
import "@libmath/derived/barlinear.jhp" { barModuleIso }
import "@libmath/derived/operators.jhp" { zeroRoot }
import "@libmath/derived/pimodule.jhp" { PiModuleIso }
import "@libmath/derived/power.jhp" { Bar }

theorem regularInEveryDegree(n: Nat) ->
    PiModuleIso[Bool, Bar(Bool), Bool](f2CommRing, simplicialBar(f2CommRing, zeroRoot(f2CommRing)),
        idRingHom(f2CommRing), n, regularModule(f2CommRing)) {
    barModuleIso(f2CommRing, n)
}
```

### 단체환

이 구성은 임의의 작은 가환환 A 위에서 동작합니다. R = A[ε]/(ε²)로 씁니다.
[이원수 확장](../../algebra/dualextension.jhp)은 a + bε을 쌍으로
나타냅니다. 이를 반복하면 각 차수에서 두 환을 얻습니다.

| 환 | n차 | 마지막 면에서의 마지막 변수 |
| --- | --- | --- |
| 분해 P | R[t₁,…,tₙ]/(t₁²,…,tₙ²) | ε |
| 밑 바꾸기 B | A[t₁,…,tₙ]/(t₁²,…,tₙ²) | 0 |

n-단체에는 내부 절단점 n개와 끝점 두 개가 있습니다. 꼭짓점 사이의 단조 사상은
역상을 통해 절단점에 작용합니다.
[Δᵒᵖ를 구간으로 기술하는 방법](https://www.math.uchicago.edu/~may/IMA/Incoming/Joyal/1NoteJan2007.pdf#page=89)에서
[인덱스 범주](../../derived/simplex.jhp)를 얻습니다.
[치환](../../derived/operators.jhp)은 내부 절단점을 변수로, 아래 끝점을
0으로, 위 끝점을 표의 값으로 보냅니다. 첫 면은 t₁을 0으로 두고 내부 면은 이웃한
변수를 동일시하며 퇴화는 빈자리를 하나 넣습니다. 항등과 합성 법칙은 모든 연산자에
대해 성립합니다.

[SimplicialRing](../../derived/simplicial.jhp)은 바탕 타입족 `X`를
고정합니다. 각 차수의 가환환과 `simplexOpposite`에서
[ringCategory](../../category/ringcategory.jhp)로 가는 `FunctorOn`을
저장합니다. 함자 전체를 얻으려면 `simplicialFunctor`를 씁니다. 사상에 대한 작용은
`act`입니다. `actId`와 `actCompose`는 원소에서 두 함자 법칙을 평가합니다.
`SimplicialHom`은 이 함자들 사이의 자연변환입니다.

예를 들어 B₂의 원소를 a + bt₂ + ct₁ + dt₁t₂로 씁니다. 세 면은 a + bt, a + (b+c)t와
a + ct입니다. 처음 두 면이 0일 필요충분조건은 a, b, c가 모두 0인 것입니다. 그러면
마지막 면에서 남은 항 dt₁t₂도 사라집니다.

### 무어 정규화

n차에서는 d₀부터 dₙ₋₁까지의 핵의 교집합을 취합니다. 0차에서는 덧셈군 전체를
취합니다. [무어 미분](../../derived/moore.jhp)은 마지막 면입니다. 단체
항등식에 의해 제곱이 0입니다.

$$
N_n(B)=\bigcap_{0\le i<n}\ker(d_i),\qquad
\partial_n=d_n|_{N_n(B)}\quad(n\ge 1).
$$

[통상적인 부호 규약](https://stacks.math.columbia.edu/tag/0194)은 이 면에 (−1)ⁿ을
곱합니다. 이렇게 해도 핵과 상은 그대로이며 표수가 2이면 이 문서의 공식과
일치합니다.

[정규형](../../derived/normal.jhp)은 귀납법으로 얻습니다. 쌍 (x,y)의 첫
면이 0인 경우는 정확히 x = 0일 때입니다. (0,y)에서 나머지 핵 조건은 y에 대한
조건으로 줄어듭니다. 따라서 정규화한 군은 각 차수에서 기저 원소 t₁⋯tₙ을 하나 갖고
0차에서는 빈 곱을 씁니다. [마지막 면](../../derived/differential.jhp)은
이 계수에 위 끝점을 곱합니다.

1. P에서 미분은 (a,b)를 (0,a)로 보냅니다. 모든 순환 (0,b)는 (b,0)으로 들어 올릴 수
   있으며 확대 사상 R → A의 핵에서도 마찬가지입니다. 이로써
   [완전성](../../derived/resolution.jhp)을 증명합니다.
2. R 위에서 A와 텐서곱하면 미분이 모두 0이 됩니다.
   [텐서곱 계산](../../derived/tensor.jhp)은 기저 원소가 하나인 자유 가군
   위에서 균형 사상의 보편 성질과 순수 텐서에 대한 미분의 작용을 검사합니다.
3. [호몰로지](../../derived/homology.jhp)는 순환군을 들어오는 사상의
   상으로 나눈 몫입니다. 상에는 명제 절단을 사용합니다.
   [동형](../../derived/groups.jhp)은 최고차항 계수를 읽고 이 몫에서 두
   역법칙과 가법성을 증명합니다.

### 모형이 보장하는 것

```jihoop check
import "@libmath/derived.jhp" {
    DualF2, ResolvedSquare, derivedPoint, dualResidue, dualRing, f2CommRing, pointModel
}

theorem resolved : ResolvedSquare[DualF2, Bool, fst(derivedPoint)](
    dualRing, f2CommRing, dualResidue, snd(derivedPoint)) {
    pointModel
}
```

[ResolvedSquare](../../derived/model.jhp)는 확대 사상이 있는 단체 R-대수
P → A와 n차에서 n개 비트로 인덱스를 붙인 명시적인
[자유 가군 좌표](../../derived/free.jhp)를 묶습니다.
[확대 사상](../../derived/augmentation.jhp)은 1차의 두 면에 대한 환의
쌍대동등자와 0차 호몰로지 몫 위의 동형을 유도합니다.
[P의 모든 고차 호모토피군](../../derived/exact.jhp)은 수축 가능합니다.
같은 잉여 사상 R → A를 사용해 [푸시아웃](../../derived/pushout.jhp) P ⊗_R
A를 만듭니다. 보편 성질은 임의의 단체 가환환에 대해 성립합니다.

이를 유도 아핀 올곱으로 해석할 때는 표준적인
[유도 텐서곱에 의한 기술](https://arxiv.org/pdf/1401.1044#page=33)을 사용합니다.
통상적인 환에서 호모토피군은 Tor이며
[자유 분해와 텐서곱](https://stacks.math.columbia.edu/tag/00LY)해 계산합니다.

### cofibrant 분해와의 비교

검사한 증명은 특정 분해와 그 엄밀한 푸시아웃을 다룹니다. 다음은 검사 바깥에서
이루어지는 비교 논증입니다. 자유 기저의 크기에 관한 주장은 **가군**에 대한
것입니다. 표의 환에는 제곱이 0이라는 관계식이 있습니다.

- 확대 사상 P → A는 스칼라 단면이 있으므로 모든 차수에서 전사입니다. 호모토피군에
  필요한 동형도 유도합니다. 따라서 자명한 올뭉치 사상입니다. cofibrant replacement
  Q → A를 A 위의 사상 Q → P로 들어 올릴 수 있습니다. 각 Qₙ은 다항식 R-대수의
  retract이며 R-가군으로서 사영적입니다. Mathew의
  [단체 가환환 강의록 3~7쪽](https://math.uchicago.edu/~amathew/SCR.pdf#page=3)을
  참고하세요.
- 정규화한 부분은 각 차수에서
  [자연스러운 직합 인자](https://stacks.math.columbia.edu/tag/0194)입니다.
  정규화한 사상은 A의 두 사영 분해를 비교합니다.
  [비교 정리](https://stacks.math.columbia.edu/tag/0643)에 의해 이 사상은 사슬
  호모토피 동치입니다.
- R 위에서 A와 텐서곱해도 이 호모토피 동치가 보존됩니다. 또한 분할된 정규화와도
  가환합니다. 따라서 Q ⊗_R A와 P ⊗_R A는 단체환으로서 약하게 동치입니다.

일반적인 cofibrant replacement와의 비교는 검사한 증명의 범위 밖에 남습니다.

### 점에서의 구조층

[주정리](../../derived.jhp) `derivedSelfIntersection`은 공간 Spec(𝔽₂)
위에 단체 가환환의 층을 구성합니다. 각 차수에서는 줄기가 Bₙ인
[국소 상수층](../../derived/sheaf.jhp)을 사용합니다. 모든 단체 연산자는
단면 위에서 단위원을 보존하는 환 사상으로 작용하며 제한과 가환합니다.

[simplicialSections](../../derived/sections.jhp)는 각 열린집합 위에서 이
사상들을 `SimplicialRing.{1}`으로 묶습니다. 그 원소는 `Type1`의 단면입니다. 수준
0에서의 같은 정의가 줄기를 기술합니다. 열린집합 사이의 제한은 자연변환을 주므로
모든 면 및 퇴화와 가환합니다.

```jihoop check
import "@libmath/derived/sections.jhp" { sectionFamily, simplicialRestriction, simplicialSections }
import "@libmath/derived/sheaf.jhp" { SimplicialSheaf }
import "@libmath/derived/simplicial.jhp" { SimplicialHom }
import "@libmath/geometry/space.jhp" { Open, Space, SubOpen }

def restrictDiagram(T: Space, W: SimplicialSheaf(T), U: Open(T), V: Open(T), v: SubOpen(T, V, U))
    -> SimplicialHom.{1}[sectionFamily(T, W, U), sectionFamily(T, W, V)](
        simplicialSections(T, W, U), simplicialSections(T, W, V)) {
    simplicialRestriction(T, W, U, V, v)
}
```

[유일한 점에서의 값매김](../../derived/structure.jhp)은 모든 연산자와
양립하며 각 차수의 전역 단면을 Bₙ과 동일시합니다. 0차의 사상은 b를 b/1로 보냅니다.
정칙 단면을 정칙 단면으로 보내며 통상적인 구조층의 각 줄기가 성분환임을 보입니다.
같은 정리는 단체 줄기를 분해로 얻은 텐서 제곱과 동일시하고 그 덧셈 호모토피군을
모두 계산합니다.

### 점의 통상적인 절단

```jihoop check
import "@libmath/derived/ordinary.jhp" { ordinaryPoint, singlePoint }
import "@libmath/geometry/space.jhp" { Points }

theorem onePoint : Sigma(p: Points(fst(fst(ordinaryPoint))),
    (q: Points(fst(fst(ordinaryPoint)))) -> Path(Points(fst(fst(ordinaryPoint))), p, q)) {
    singlePoint
}
```

쌍대동등자의 성질에 의해 B의 [성분환](../../derived/truncation.jhp)은
A입니다. 𝔽₂에서 꼭짓점 위의 사상은 `pointPiZero`에 의해 호몰로지 계산과
일치합니다. 정리 `pointTruncation`은 `ordinaryPoint`의 실제 구조층을 사용합니다.
[통상적인 자기교차](../../derived/ordinary.jhp)는 양쪽 사영이 모두
항등사상인 스킴 당김의 보편 성질을 갖습니다. Spec(𝔽₂)로 가는 사상은 0과 1에서
일치하므로 모든 줄기에서 일치합니다. `pointNotDiscrete`는 양의 차수의 호모토피가
어떤 상수환의 것과도 동치일 수 없음을 보입니다.

## 검사와 계산

자기교차 증명 전체에는 `@libmath/derived.jhp`를 쓰세요. 더 작게 불러오려면 분해와
푸시아웃은 `@libmath/derived/model.jhp`, 호모토피군은
`@libmath/derived/point.jhp`, 스킴 비교는 `@libmath/derived/ordinary.jhp`를
사용합니다. 위 모듈은 각각 단독으로 [기본 검사 한도](https://jihoop-lang.github.io/jihoop/docs/ko/compiler/) 안에서 검사할 수
있습니다. 큰 예제를 합치면 전체 한도를 높여야 할 수 있습니다.
[모듈 찾기](math.md#모듈-찾기)를 참고하세요.

구체적인 차수에서는 평가 순서가 중요합니다. 예를 들어 jihoop 0.6.0에서 n = 4로
두고 `readPoint(n, pointClass(n, true))`가 `true`인지 `refl`로 검사하면 선언
하나의 기본 한도인 400만 작업 단위를 넘었습니다. 차수를 하나 높일 때마다 펼친 환의
계수 개수가 두 배가 됩니다.

이 계산에는 [`classCoordinate(n, b)`](../../derived/point.jhp)를
사용하세요. n이 아직 변수일 때 같은 사상들을 합성하므로 검사기가 중간 환을 펼치기
전에 합성을 단순화할 수 있습니다. 이렇게 하면 n = 100에서도 임의의 b에 대해
`refl`이 동작합니다.
`jihoop check --offline --cubical-stats derived.jhp`로 증명의 선언별
비용을 확인하세요.

[회귀 테스트](../../tests/checks/derived.jhp)는 바 치환 96개, 100차에서의 왕복, 제곱 영
확장의 면·퇴화·곱 계산 92개, 동치류 위의 유도 사상 16개, 스칼라 작용 16개와
거부되어야 하는 주장 4개를 검사합니다.
[Cubical Agda](../../tests/CheckDerived.agda)는 정규화한 바 구성, 미분, 순환의
들어 올리기와 몫을 독립적으로 검사합니다. 이동한 아이디얼에는 마지막 꼭짓점을
생략한 좌표를 써서 모든 차수 ≥ 2에서 사라짐을 증명하고 1차 몫에서 두 멱등원의
작용을 계산합니다. 이 계산들은
[`jihoop test agda`](tests.md#독립적인-수학-검증)로 실행합니다.

[CheckLocalization.agda](../../tests/CheckLocalization.agda)는 차수별 분수
판정법 두 가지와 각 면에 대한 분모의 올림을 사용해 정규화한 사슬을 들어
올리는 논증을 검사합니다. 먼저 0이 되어야 하는 유한한 수의 면들을 처리하고
마지막 경계 등식을 따로 다룹니다. 원소 두 개인 체 위의 이동한 가군 두 개를
곱한 예제에서는 1차 몫을 계산합니다. $(1,0)$을 가역화하면 첫째 성분의 류는
남고 둘째 성분의 류는 사라집니다. 둘째 성분의 경계를 들어 올릴 때 분모
$1$로는 충분하지 않다는 것도 증명합니다.
