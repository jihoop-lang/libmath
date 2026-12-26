# 모노드로미로 기점 보존 사상 분류하기

작은 군 G와 기점 a가 있는 연결된 타입 X를 고정합니다. X에서
[K(G, 1)](algebra.md#군의-분류-공간)로 가는 기점 보존 사상은 X 위의
G-토서 타입족에 a 위 섬유의 원소 하나를 지정한 것과 같습니다.
[분류 정리](../../topology/pointed.jhp)는 이 사상 공간 전체를 준동형
π₁(X, a) → G의 집합과 동일시합니다. G가 아벨군이 아니어도 적용됩니다.

```jihoop check
import "@libmath/classifying.jhp" *

theorem classify(X: Type, a: X, c: BasedConnected(X, a), A: Type, G: Group(A))
    -> Equiv(PointedMap.{0, 1}(X, a, K1(A, G), kBase(G)),
        GroupHom(Pi1(X, a), A, fundamentalGroup(X, a), G)) {
    classifyPointed(a, G, c)
}

theorem torusMaps(A: Type, G: Group(A))
    -> IsSet(PointedMap.{0, 1}(Torus, origin, K1(A, G), kBase(G))) {
    pointedMapsSet(origin, G, torusConnected)
}
```

`BasedConnected(X, a)`는 각 x에 대해 `Trunc(Path(X, a, x))`를 요구합니다.
따라서 a에서 출발하는 경로들을 한꺼번에 선택할 필요가 없습니다.
[연결성 보조정리](../../topology/connected.jhp)는 이 조건을
`SetTrunc(X)`의 수축 가능성과 양방향으로 변환합니다. 같은 모듈에서
원, 구면, 토러스, 8자 공간, 표시 복합체의 연결성을 증명합니다.

## 루프 읽기

a에서 지정한 원소를 u라고 합시다. u를 루프 p를 따라 운반한 뒤, 왼쪽
작용으로 u를 그 결과로 보내는 유일한 g를 찾습니다. 이 g가 p의
[모노드로미](../../topology/monodromy.jhp)입니다. 운반과 군 작용의 순서를
바꿔도 결과가 같으므로 p와 q를 차례로 지나면 같은 순서의 곱을 얻습니다.
G가 집합이므로 이 계산을 루프의 동치류 위에 정의할 수 있습니다.
`monodromyNatural`은 f를 따라 타입족을 당기는 것이 준동형 앞에
π₁(f)를 합성하는 것과 같음을 증명합니다.

## 타입족 복원하기

준동형 h에서 시작해 a부터 x까지의 경로 p를 x에서의 좌표 차트로
사용합니다. p에서 q로 차트를 바꾸는 공식은 다음과 같습니다.

```text
t(p, q) = h([p · q⁻¹])
f(q)    = f(p) · t(p, q)
```

섬유의 원소는 모든 차트에서 위 공식을 만족하는
[좌표 함수](../../topology/coordinates.jhp) f입니다. 좌표 변환은 오른쪽
곱셈이므로 이 함수들에 왼쪽 곱셈으로 작용할 수 있습니다. 군 법칙으로
t(p, p) = 1과 t(p, r) = t(p, q) · t(q, r)를 얻습니다. 임의의 차트에서
함숫값을 읽으면 G와의 동치를 얻습니다. 섬유가 토서임을 증명할 때는
차트가 존재한다는 사실만으로 충분합니다.

[markedFromRep](../../topology/representation.jhp)는 a에서의 상수 경로가
주는 좌표 함수를 지정합니다. 루프의 각 초기 구간을 따라 이 원소를
들어 올리고 끝점을 읽으면 h가 복원됩니다. 역으로 주어진 타입족에서
차트 p에 대한 v의 좌표는 지정한 원소를 p를 따라 들어 올린 결과를
v로 보내는 유일한 군 원소입니다. 이 좌표들은 각 섬유에서 군 작용과
지정한 원소를 보존하는 동치를 줍니다. 두 역함수 법칙은 표시한 타입족
전체와 준동형 전체를 비교합니다.

## 자유군에서 순서 확인하기

[표시 복합체](algebra.md#군을-기본군으로-실현하기)에서 항등원을 지정하면
각 생성자는 자기 자신으로 대응합니다. 아래 계산에서 루프를 지나는
순서와 돌아오는 경로의 역원을 확인할 수 있습니다.

```jihoop check
import "@libmath/classifying.jhp" *

def b : GroupComplex(Word, freeGroup) { groupPoint(Word, freeGroup) }
def read : ComplexPi1(freeGroup) -> Word {
    fst(monodromy(b, freeGroup, regularMarked(freeGroup)))
}

theorem word : Path(Word, read(complexClass(freeGroup, mulWord(generatorA, generatorB))),
    mulWord(generatorA, generatorB)) { refl }

theorem changeChart : Path(Word, pathTransition(b, freeGroup, fst(complexPi1Iso(freeGroup)),
    b, refl, groupLoop(Word, freeGroup, generatorA)), inverseWord(generatorA)) { refl }
```

[regularMonodromy](../../topology/classifier.jhp)는 모든 군에서 이 계산이
정규 덮개의 계산과 일치함을 증명합니다. 더 일반적으로 `classifyPresentation`은
G의 표시 복합체에서 K(H, 1)로 가는 기점 보존 사상을 준동형 G → H와
동일시합니다. [사용 예제](../../tests/monodromy.jhp)에서 두 역함수
법칙과 자연성을 확인할 수 있습니다.
