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

## 표시를 잊으면

기점 조건이 없는 사상 X → K(G, 1)에는 a 위의 올에서 지정된 원점이
없습니다. d가 표시 u를 v로 옮기면 두 모노드로미는 다음 식을 만족합니다.

```text
h_v(z) · d = d · h_u(z)
```

모든 루프의 동치류 z에 **같은** d를 씁니다.
[표시 변경 증명](../../topology/conjugation.jhp)은 역방향도 다룹니다.
두 표현을 동시에 켤레로 옮기는 원소가 있으면, 복원한 두 타입족에서
표시를 잊었을 때 그 사이의 경로를 얻습니다.

[`FreeClasses(a, G)`](../../topology/unpointed.jhp)는 이 관계로 표현의 몫을
취합니다. 연결된 X에서 `unpointedUniversal`은 이 작은 집합이 큰 사상 공간
X → K(G, 1)의 집합 절단임을 보입니다. 어느 우주에 속한 집합 B를
택하더라도 `unpointed`를 앞에 합성하면 이 몫에서 B로 가는 함수와
사상 공간에서 B로 가는 함수 사이의 동치를 얻습니다.

[원](../../topology/freeclasses.jhp)에서는 G의 원소들의 켤레류가 나옵니다.
자유군에서 ab와 ba는 다르지만 (ab)a = a(ba)이므로 같은 켤레류에 속합니다.

```jihoop check
import "@libmath/classifying.jhp" *

def ab : Word { mulWord(generatorA, generatorB) }
def ba : Word { mulWord(generatorB, generatorA) }

theorem different : Path(Word, ab, ba) -> Empty {
    verdictFalse(decideWord(ab, ba), refl)
}

def rotation : Conjugate(freeGroup, ab, ba) { (generatorA, refl) }

theorem classifyTurns(A: Type, G: Group(A)) -> Equiv(FreeClasses(base, G), ConjugacyClasses(G)) {
    circleFreeClasses(G)
}
```

## 1차 코호몰로지

작은 아벨 군 A에 대해 [`H1(a, c, D)`](../../topology/h1.jhp)는 연결된
기점 공간 (X, a)의 1차 축소 코호몰로지를 나타냅니다. `c`는 연결성의
증명이고 `D`는 A의 아벨 군 구조입니다. 동치 `h1Classes`는 기점을
보존하는 사상 X → K(A, 1)을 각 루프의 주기를 기록하는 준동형으로
보냅니다. 이 준동형들은 점별 덧셈에 대해
[아벨 군](../../algebra/characters.jhp)을 이룹니다. 정의역인 기본군
π₁(X, a)는 비가환이어도 됩니다.

[원의 제거자](../../topology/circle.jhp)는 어느 우주에 속한 타입이든
공역으로 받을 수 있습니다. `turnFamily`는 원에서 `Type1`에 속하는
K(A, 1)로 가는 사상을 사용합니다. 그 모노드로미 `circleCharacter`는
양의 방향 생성자에서 지정한 주기를 가지며, 루프를 뒤집으면 주기의
부호도 바뀝니다.

```jihoop check
import "@libmath/firstcohomology.jhp" *

def step : H1(base, circleConnected, integerAbelian) {
    circleCharacter(integerGroup, intOne)
}

theorem reverse : Path(Int, fst(step)(loopClass(Circle, base, sym(loop))), Below(zero)) {
    refl
}

theorem torusPeriods : Path(Prod(Int, Int),
    fst(fst(torusH1Iso(integerAbelian)))(extendSquare(integerAbelian,
        eightHom(integerGroup, intOne, Below(zero)))), (intOne, Below(zero))) {
    refl
}
```

다음 [계산](../../topology/h1spaces.jhp)은 모두 군의 동형을 줍니다.

| 공간 X | H¹(X; A) | 증명 |
| --- | --- | --- |
| 원 | A | `circleH1Iso` |
| 2차원 구면 | 0 | `sphereH1Iso` |
| 8자 공간 | A × A | `eightH1Iso` |
| 토러스 | A × A | `torusH1Iso` |
| G의 표시 복합체 | Hom(G, A) | `complexH1Iso` |

`pullH1`은 준동형 앞에 π₁(f)를 합성합니다. `pullH1Id`와
`pullH1Compose`는 반변 함자 법칙을 증명합니다. `h1ClassesNatural`은
이 당김이 기점을 보존하는 사상 앞에 f를 합성하는 것과 일치함을
보입니다. [정사각형을 붙이는 사상](eight.md)에 대해서는 `attachH1Iso`가
당김 자체가 동형임을 증명합니다. 정사각형을 붙이면 두 생성자가 가환하게
되는데, A에서 두 생성자의 상은 이미 가환하기 때문입니다. 위 예제는
역사상 `extendSquare`로 서로 다른 부호의 두 주기를 계산합니다.

A가 아벨 군이면 켤레 작용은 모든 준동형을 고정합니다.
[`ordinaryH1`](../../topology/ordinaryh1.jhp)은 기점 조건이 없는 사상의
호모토피류 집합과 H¹ 사이의 동치입니다. 따라서 연결된 X에서는 같은
군으로 보통의 1차 코호몰로지도 계산합니다. `periods`는 표시가 없는
타입족의 주기를 읽고, `periodsMark`는 어떤 표시를 택해도 결과가 같음을
증명합니다. [사용 예제](../../tests/unpointed.jhp)에서 이 법칙과 표시를 잊을
때 위 자유군 예제의 두 동치류가 하나가 되는 과정을 확인할 수 있습니다.

## 기점과 계수 바꾸기

X에서 Y로 가는 사상 f와 X의 기점 a에 대해 `pullH1`은 f(a)를 Y의
기점으로 사용합니다. Y의 기점 b가 이미 정해졌다면
[`pullOrdinaryH1`](../../topology/h1pullback.jhp)을 쓰세요. 복원한 타입족
앞에 f를 합성한 뒤 a에서 주기를 읽습니다. 이 구성에는 b에서 f(a)로
가는 경로가 필요 없습니다. 덧셈을 보존한다는 증명에서만 연결성을
사용해 b = f(a)인 경우로 환원합니다.

`pullOrdinaryHomotopy`는 호모토픽한 두 사상이 같은 준동형을 유도함을
보입니다. `h1AlongEquiv`는 임의의 동치를 군의 동형으로 보냅니다.
항등사상에 적용하면 기점을 바꾸는 `changeH1Base`가 나옵니다.

한편 [계수군 사이의 준동형](../../topology/h1coefficients.jhp) A → B는 A의
값을 갖는 각 주기를 B에서의 상으로 보냅니다. 항등과 합성 법칙은 준동형
전체에 대해 성립합니다. `pullH1Coefficients`는 계수를 바꾸는 연산과
기점을 보존하는 당김이 가환함을 보입니다. 예를 들어 정수 계수를 두 배로
만들면 원의 생성자에 대응하는 주기도 두 배가 됩니다.

```jihoop check
import "@libmath/firstcohomology.jhp" *

theorem arbitraryMap(f: Circle -> Circle, b: Circle, d: BasedConnected(Circle, b),
    A: Type, D: AbelianGroup(A))
    -> GroupHom(H1(b, d, D), H1(base, circleConnected, D),
        h1Group(b, d, D), h1Group(base, circleConnected, D)) {
    pullOrdinaryH1(f, base, b, circleConnected, d, D)
}

def double : GroupHom(Int, Int, integerGroup, integerGroup) {
    sumHom[Int, Int](integerGroup, integerAbelian, idHom(integerGroup), idHom(integerGroup))
}

theorem twice : Path(Int, fst(fst(changeH1Coefficients(base, circleConnected, integerAbelian,
    integerAbelian, double))(circleCharacter(integerGroup, intOne)))(circleGenerator), Above(suc(suc(zero)))) {
    refl
}
```

## 준동형을 따라 토서 확장하기

G에서 H로 가는 군 준동형 k는 기점을 보존하는 사상 K(G, 1) → K(H, 1)을
유도합니다. [구성](../../topology/kmap.jhp)에는 G-토서의 모든 점을 좌표
차트로 사용합니다. u에서 v로 바꿀 때의 전이값은 k(d)이며, d는
d · v = u를 만족하는 유일한 군 원소입니다. 정규 토서에서는 d = u · v⁻¹
이므로 u = ab, v = b를 대입하면 마지막 b가 소거됩니다.

`kMapPoint`는 원래 토서의 표시를 확장한 토서의 표시로 보냅니다.
[수송의 자연성](../../foundations/cubical.jhp)에 의해 경로를 따라 표시를
올리는 연산과 이 사상을 적용하는 연산은 가환합니다. 다음 정사각형이
루프에 미치는 작용을 보여 줍니다. 두 세로변은 k(g)의 표준 루프와
g의 루프의 상이고, 두 가로변은 새 표시가 정하는 프레임입니다.

```jihoop check
import "@libmath/classifying.jhp" *

def coord : Word {
    fst(kMapPoint(freeGroup, freeGroup, idHom(freeGroup), kBase(freeGroup),
        mulWord(generatorA, generatorB)))(generatorB)
}

theorem cancelLast : Path(Word, coord, generatorA) { wordExt(coord, generatorA, refl) }

theorem square(A: Type, B: Type, G: Group(A), H: Group(B), k: GroupHom(A, B, G, H), g: A)
    -> PathP(path i => Path(K1(B, H), kLoop(H, fst(k)(g), i), kMap(G, H, k, kLoop(G, g, i))),
        sym(snd(kMapPointed(G, H, k))), sym(snd(kMapPointed(G, H, k)))) {
    kMapSquare(G, H, k, g)
}
```

같은 군이 작용하는 [토서 사이의 등변 사상](../../topology/equivariant.jhp)은
모두 가역입니다. 이 사실을 원래 차트에서의 값매김에 적용하면
[`kMapCompose`](../../topology/kfunctor.jhp)를 얻습니다. `mapMarkedId`와
`mapMarkedCompose`는 표시까지 포함해서 항등과 합성 법칙을 증명합니다.

임의의 타입족에 대해 [`monodromyMap`](../../topology/kmonodromy.jhp)은
모노드로미 준동형 뒤에 k를 합성하고, [`unpointedMap`](../../topology/kclasses.jhp)은
켤레류에서 같은 연산을 합니다. 아벨 군에서는 [`periodsMap`](../../topology/h1kmap.jhp)이
이 연산을 H¹의 계수 변경과 동일시합니다. `pullOrdinaryCoefficients`는
기점이 바뀔 때도 계수 변경과 당김이 가환함을 보입니다.
[사용 예제](../../tests/kfunctor.jhp)에서 확인할 수 있습니다.
