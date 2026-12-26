# 덮개와 틀 토서

순서를 정하지 않은 두 원소에 불리언으로 이름을 붙이는 방법은 두 가지입니다.
이 방법들은 순열군에 대한 토서를 이룹니다. 한 가지를 고르면 원점이 정해지고
그 선택을 잊으면 다시 대칭이 드러납니다.

[덮개 모듈](../../coverings.jhp)은 임의의 작은 집합 A에 대해 이 구성을 제공합니다.
우주에서 A의 연결 성분은 A와의 동치가 단순히 존재하는 타입 X들로 이루어집니다.
X의 틀은 A에서 X로 가는 동치입니다. 순열은 [틀](../../topology/permutationtorsor.jhp)의
앞에 합성하는 방식으로 작용합니다.

```jihoop check
import "@libmath/coverings.jhp" *

theorem names(A: Type) -> IsContr(Sigma(X: TypeComponent(A), Equiv(A, fst(X)))) {
    framedTypesContr(A)
}

theorem classify(A: Type, s: IsSet(A)) -> Equiv(TypeComponent(A), K1(Equiv(A, A), permutationGroup(A, s))) {
    permutationDelooping(A, s)
}
```

## 틀을 대응시키는 사상이 동치인 이유

유니밸런스는 틀을 기준 타입에서 출발하는 경로로 바꿉니다.
따라서 틀이 주어진 타입들의 전체 공간은 항등 틀을 갖춘 A로 축약됩니다.
이제 [토서족 판정 정리](../../topology/torsorcriterion.jhp)를 적용하면
K(Sym A, 1)과의 동치를 얻습니다.

```jihoop check
import "@libmath/coverings.jhp" *

theorem criterion(X: Type1, A: Type, G: Group(A), f: X -> K1(A, G))
    -> Equiv(BiInv(X, K1(A, G), f), IsContr(Sigma(x: X, torsorSet(G, f(x))))) {
    torsorCriterion.{1}[X, A](G, f)
}
```

사상이 동치일 필요충분조건은
[모든 섬유가 축약 가능하다](../../foundations/fibers.jhp)는 것입니다.
공역 K(G, 1)이 연결되어 있으므로 정칙 토서 위의 섬유만 살펴보면 됩니다.
정칙 토서와의 동일시는 점 하나를 고르는 것과 동치입니다.
따라서 이 섬유는 토서족의 전체 공간과 동치입니다.

## 원의 이중 덮개

A = Bool인 경우 순열군의 원소는 두 개입니다. 이 군 동형에 따라 군을 바꾸면
[순서 없는 두 원소 타입들의 공간](../../topology/covertorsors.jhp)이 K(ℤ/2, 1)과
동치임을 얻습니다. 따라서 [이중 덮개의 공간](universe.md#이중-덮개의-대칭)은
연결 성분을 두 개 가지며 각각 K(ℤ/2, 1)과 동치입니다.
둘째 좌표는 원을 한 바퀴 도는 모노드로미를 나타내는 비트입니다.

```jihoop check
import "@libmath/coverings.jhp" *

theorem two : Equiv(TwoElement, K1(Bool, fst(f2Add))) { twoElementDelooping }

theorem covers : Equiv(DoubleCover, Prod(K1(Bool, fst(f2Add)), Bool)) { doubleCoverDelooping }

theorem code(F: DoubleCover) -> Path(Bool, snd(fst(doubleCoverDelooping)(F)), coverCode(F)) { refl }
```

## 연결된 공간 위의 덮개

작은 타입 X의 점 a를 고정합니다. `BasedConnected(X, a)`는 각 x에 대해
a에서 x로 가는 경로가 단순히 존재함을 말합니다. 집합 A를 시트의 모형으로 삼은
[표시 없는 덮개](../../topology/coverclass.jhp)를 주려면 타입족을 정하고
a 위의 섬유와 A 사이에 동치가 단순히 존재함을 보이면 됩니다.
연결성 덕분에 이 조건이 모든 섬유에 성립합니다. 각 섬유의 틀을 모아
X에서 K(Sym A, 1)로 가는 사상을 얻으며 이 대응은 공간의 동치입니다.

[표시된 덮개](../../topology/coverrepresentation.jhp)에는 a 위의 섬유에서
A로 가는 경로가 주어집니다. 이렇게 이름을 붙이면 모노드로미는
π₁(X, a)에서 Sym A로 가는 군 준동형이 됩니다. 루프 p와 q를 차례로
따라갈 때는 p의 순열을 적용한 뒤 q의 순열을 적용합니다.

```jihoop check
import "@libmath/coverings.jhp" *

theorem families(X: Type, a: X, c: BasedConnected(X, a), A: Type, s: IsSet(A))
    -> Equiv(UnmarkedFamily(X, a, A), X -> K1(Equiv(A, A), permutationGroup(A, s))) {
    classifyCovers(a, c, A, s)
}

theorem marked(X: Type, a: X, c: BasedConnected(X, a), A: Type, s: IsSet(A))
    -> Equiv(MarkedCover(X, a, A), GroupHom(Pi1(X, a), Equiv(A, A), fundamentalGroup(X, a), permutationGroup(A, s))) {
    classifyMarkedCovers(a, c, A, s)
}
```

[이름에 대한 작용](../../topology/coveraction.jhp)을 직접 계산할 수도 있습니다.
이름을 섬유의 원소로 되돌리고 루프를 따라 수송한 다음 도착한 원소의 이름을
읽습니다. 색으로 구분한 이중 덮개에서는 한 바퀴를 돌면 false가 true가 됩니다.

```jihoop check
import "@libmath/coverings.jhp" *

def action : CoverRepresentation(Circle, base, Bool, boolSet) {
    coverRepresentation(base, circleConnected, Bool, boolSet, (Color, refl))
}

theorem turn : Path(Bool, fst(fst(action)(loopClass(Circle, base, loop)))(false), true) {
    coverAction(base, circleConnected, Bool, boolSet, (Color, refl), loop, false)
}
```

`coverFromRepAction`은 임의의 표현에서 만든 덮개의 수송을 계산합니다.
두 작용이 같으면 `coverExt`로 표시된 덮개 사이의 경로를 얻습니다.
`coverPull`은 덮개의 당김이 기본군에 유도된 사상을 앞에 합성하는 것과
일치함을 보입니다. 표시를 잊으면 `coverClassForget`으로 표현의
동시 켤레류를 얻습니다. `coverUniversal`은 표시 없는 덮개의 모든 집합값
불변량이 이 켤레류를 통해 유일하게 분해됨을 보입니다.

## 단면과 고정되는 이름

단면은 기준 섬유에서 값을 하나 정합니다. 어느 루프를 따라 수송해도
이 값은 변하지 않습니다. 거꾸로 이런 값을 x까지 연장하려면
a에서 x로 가는 경로를 따라 수송하면 됩니다. 한 경로를 따라간 뒤
다른 경로를 거꾸로 따라오면 루프가 되므로 두 수송의 결과는 같습니다.
[연장 증명](../../topology/fixedsections.jhp)은 이 일치성과 각 섬유가 집합이라는
사실을 이용해 경로의 단순한 존재만으로 값을 구합니다.

`fixedSections`는 작은 연결 공간 위에서 임의의 우주에 속하는 집합족을
다룹니다. 더 큰 바탕에서는 `sectionsAlong`에 `ConnectedInto`의 증명을
넘겨 경로의 존재로부터 결론을 내릴 수 있는 명제의 우주를 지정합니다.
[토서 제거자](../../topology/ksections.jhp)는 틀의 단순한 존재로부터
이 증명을 얻습니다.

[표시된 덮개](../../topology/coversections.jhp)에서는 기본군의 모든 원소가
고정하는 이름들이 고정점입니다. 정방향 사상은 기준점에서 단면을 평가한 뒤
그 값의 이름을 읽습니다. 역방향 사상은 고정되는 이름으로부터 단면을 만듭니다.

```jihoop check
import "@libmath/coverings.jhp" *

theorem evaluate(X: Type, a: X, c: BasedConnected(X, a), A: Type, s: IsSet(A), F: MarkedCover(X, a, A),
    f: (x: X) -> fst(F)(x)) -> Path(A, fst(fst(coverSections(a, c, A, s, F))(f)), transport(snd(F), f(a))) {
    refl
}

theorem extend(X: Type, a: X, c: BasedConnected(X, a), A: Type, s: IsSet(A), k: CoverRepresentation(X, a, A, s))
    -> Equiv((x: X) -> fst(coverFromRep(a, c, A, s, k))(x),
        Sigma(z: A, (g: Pi1(X, a)) -> Path(A, fst(fst(k)(g))(z), z))) {
    coverFromRepSections(a, c, A, s, k)
}
```

예를 들어 [색으로 구분한 덮개](../../tests/coversections.jhp)는 한 바퀴를 돌면
두 이름이 서로 바뀌므로 단면이 없습니다.

## 덮개의 연결 성분과 기본군

a 위의 섬유에서 두 점 x와 y를 고릅니다. 전체 공간의 (a, x)에서
(a, y)로 가는 경로를 사영하면 루프를 얻습니다. 이 루프는 x의 이름을
y의 이름으로 보냅니다. 거꾸로 이런 루프를 두 점 사이의 경로로
유일하게 들어 올릴 수 있습니다. [경로류로 넘어가면](../../topology/coverlifting.jhp)
다음 동치를 얻습니다.

```jihoop check
import "@libmath/coverings.jhp" *

theorem lift(X: Type, a: X, c: BasedConnected(X, a), A: Type, s: IsSet(A), F: MarkedCover(X, a, A),
    x: fst(F)(a), y: fst(F)(a))
    -> Equiv(SetTrunc(Path(CoverTotal(a, A, F), (a, x), (a, y))),
        Sigma(g: Pi1(X, a), Path(A, fst(fst(coverRepresentation(a, c, A, s, F))(g))(transport(snd(F), x)),
            transport(snd(F), y)))) {
    coverPathClasses(a, c, A, s, F, x, y)
}
```

이 증명은 [setTruncTotal](../../foundations/liftclasses.jhp)을 사용합니다.
각 점에 덧붙이는 데이터가 연결 성분에만 의존하고 집합을 이루면,
데이터를 덧붙이기 전에 연결 성분을 취해도 되고 그 뒤에 취해도 됩니다.
양방향 사상은 대표원에서 직접 계산됩니다.

모든 연결 성분은 기준 섬유와 만납니다. 따라서 이 섬유의 두 점이 같은
연결 성분에 속할 필요충분조건은 두 점의 이름이 같은 궤도에 속하는 것입니다.
x를 고르면 [coverConnected](../../topology/coverconnected.jhp)가
그 이름의 궤도 사상이 전사라는 조건으로 연결성을 판정합니다.
점을 고르지 않은 경우 `coverTransitive`는 작용이 추이적이고 A에 원소가
단순히 존재할 것을 요구합니다. 빈 집합에서도 추이성 조건은 공허하게 참입니다.

x = y일 때 사영된 루프들은 [안정자 부분군](../../topology/coverstabilizer.jhp)을
이룹니다. `coverPi1Iso`는 (a, x)에서 덮개의 기본군과 이 부분군 사이의
동형입니다. 부분군의 포함을 합성하면 사영이 기본군에 유도하는 사상으로
직접 계산됩니다.

```jihoop check
import "@libmath/coverings.jhp" *

theorem project(X: Type, a: X, c: BasedConnected(X, a), A: Type, s: IsSet(A), F: MarkedCover(X, a, A),
    x: fst(F)(a), p: Pi1(CoverTotal(a, A, F), (a, x)))
    -> Path(Pi1(X, a), fst(fst(fst(coverPi1Iso(a, c, A, s, F, x)))(p)),
        pi1Map[CoverTotal(a, A, F), X](fn u => fst(u), (a, x), p)) {
    refl
}
```

[색으로 구분한 덮개](../../tests/coverlifting.jhp)에서는 false에서 출발해
상수 루프를 따르면 false에, 생성 루프를 따르면 true에 도달합니다.
전체 공간은 연결되어 있으며 한 바퀴를 도는 루프를 false에서 시작하고
끝나는 루프로 들어 올릴 수 없습니다.
[인덱스가 있는 타입족을 사용하면](universe.md#원을-두-바퀴-도는-사상)
전체 공간은 원과 동치이고 안정자는 감김수가 짝수인 루프들의 부분군입니다.


## 덮개 사이의 사상

X 위의 두 덮개 사이에 사상을 주려면 두 이름 집합 사이의 함수를 정합니다.
각 루프에 대해 함수를 적용한 뒤 루프를 따라간 결과와 루프를 따라간 뒤
함수를 적용한 결과가 같아야 합니다.
[Intertwines](../../topology/covermaps.jhp)는 이 등식을 나타냅니다.

```jihoop check
import "@libmath/coverings.jhp" *

theorem maps(X: Type, a: X, c: BasedConnected(X, a), A: Type, s: IsSet(A), B: Type, t: IsSet(B),
    F: MarkedCover(X, a, A), G: MarkedCover(X, a, B))
    -> Equiv((x: X) -> fst(F)(x) -> fst(G)(x), ActionMaps(a, A, s, B, t,
        coverRepresentation(a, c, A, s, F), coverRepresentation(a, c, B, t, G))) {
    classifyCoverMaps(a, c, A, s, B, t, F, G)
}

theorem evaluate(X: Type, a: X, c: BasedConnected(X, a), A: Type, s: IsSet(A), B: Type, t: IsSet(B),
    F: MarkedCover(X, a, A), G: MarkedCover(X, a, B), f: (x: X) -> fst(F)(x) -> fst(G)(x), z: A)
    -> Path(B, fst(readCoverMap(a, c, A, s, B, t, F, G, f))(z), transport(snd(G), f(a, backwards(snd(F), z)))) {
    refl
}
```

증명에서는 사상을 함수 공간들의 타입족의 단면으로 봅니다.
[모노드로미가 함수의 평가를 보존](../../topology/coveroperation.jhp)하므로
고정되는 함수는 정확히 등변 함수입니다. 함수 대신 동치를 쓰면 같은 증명으로
`classifyCoverEquivs`를 얻습니다.
[항등과 합성의 보존](../../topology/covermorphisms.jhp)은 `coverMapId`와
`coverMapCompose`로 확인합니다. 두 덮개의 이름 집합이 같을 때
`coverIsomorphisms`는 표시를 잊은 두 덮개 사이의 경로를 등변 순열과
동일시합니다.

## 덱 변환

덱 변환은 표시 없는 덮개의 공간에서 루프입니다. 이름을 고르면 덱 군이
[모노드로미의 중심화군](../../topology/deckcentralizer.jhp)과 동형입니다.
이 군의 원소는 모든 루프의 작용과 가환하는 순열입니다.

```jihoop check
import "@libmath/coverings.jhp" *

theorem centralizer(X: Type, a: X, c: BasedConnected(X, a), A: Type, s: IsSet(A), F: MarkedCover(X, a, A))
    -> GroupIso(CoverDeck(a, A, forgetFamilyMark(a, A, F)),
        MonodromyCentralizer(a, A, s, coverRepresentation(a, c, A, s, F)),
        coverDeckGroup(a, c, A, s, forgetFamilyMark(a, A, F)),
        centralizerGroup(a, A, s, coverRepresentation(a, c, A, s, F))) {
    coverDeckIso(a, c, A, s, F)
}
```

예를 들어 [네 시트에 정사각형 꼭짓점의 이름을 붙이고](../../tests/deckcentralizer.jhp)
원을 한 바퀴 돌 때마다 90도 회전시킵니다. 대각선에 대한 반사는
회전 방향을 뒤집으므로 이 순열은 덱 변환에서 올 수 없습니다.

전체 공간이 연결되어 있으면
[한 점의 값만으로 덮개 사이의 사상이 정해집니다](../../topology/deckfree.jhp).
따라서 한 점을 고정하는 덱 변환은 항등 변환입니다. `coverDeckFree`는
이 결과를 모든 섬유에 적용합니다.

## 원의 자기 사상이 덮개가 되는 조건

사상 `f : X → Y`의 `y` 위의 섬유에서 한 점은 `p : f(x) = y`를 갖춘
쌍 `(x,p)`입니다. `(x,p)`에서 `(z,q)`까지 가는
[섬유 안의 경로](../../foundations/fiberpaths.jhp)는 경로 `r : x = z`와
삼각형의 등식 `cong(f,x,z,r) · q = p`를 합친 자료와 동치입니다.
`fiberPaths`의 순방향 사상은 `X`로의 사영을 직접 계산합니다.

`X`가 `a`에서 연결되어 있고 `f(a)`의 루프들이 집합을 이룬다고 합시다.
[섬유 판정법](../../topology/fiberloops.jhp)에 따르면 `f(a)`의 섬유가
집합일 필요충분조건은 루프에 유도되는 사상이 단사인 것입니다.
연결성 덕분에 루프에 대해서만 삼각형의 등식을 확인하면 됩니다.

차수가 `d`인 [원의 자기 사상](../../topology/circlecriterion.jhp)을 따라
감김수가 `m`인 루프를 닫힌 루프로 들어 올리는 일은 `d · n = m`의 해를
구하는 일과 동치입니다. 공역의 감김수는 `f(base)`에서 재므로 사상이
기점을 옮겨도 됩니다. [정수의 소거법칙](algebra.md#정수-지수와-정수환의-보편-성질)에
따라 임의의 한 섬유가 집합일 필요충분조건은 `d ≠ 0`입니다.
`circleDeckCriterion`은 원을 기저로 하는 자기동치의 공간에도 같은 판정법이
적용됨을 보입니다. 차수가 0이면 이 공간에는
[위치를 나타내는 원](universe.md#원을-기저로-하는-동치)이 남습니다.

```jihoop check
import "@libmath/circlecovers.jhp" *

theorem lift(f: Circle -> Circle, q: Path(Circle, f(base), f(base)))
    -> Equiv(FiberOf(Loops, Path(Circle, f(base), f(base)), mapLoop(f, base), q),
        Sigma(n: Int, Path(Int, mulInt(circleMapDegree(f), n), fst(windingAt(f(base)))(q)))) {
    circleLoopLifts(f, q)
}

theorem detect(f: Circle -> Circle, t: Circle)
    -> Equiv(Path(Int, circleMapDegree(f), intZero) -> Empty, IsSet(FiberOf(Circle, Circle, f, t))) {
    circleFiberCriterion(f, t)
}

def covers(n: Int, t: Circle) -> Bool {
    verdict(decideCircleFiberAtDegree(circleDegreeMap(n), t, n, circleDegreeMapBeta(n)))
}

theorem minusThree(t: Circle) -> Path(Bool, covers(Below(suc(suc(zero))), t), true) { refl }
theorem zeroDegree(t: Circle) -> Path(Bool, covers(intZero, t), false) { refl }
```

## 감김수의 잉여류

연결 공간 `X`에 점 `a`를 고르고 사상 `f : X → Circle`을 생각합시다.
`f(a)` 위의 섬유에는 정수 `m`마다 `(a, turnsAt(f(a), m))`이라는
점이 있습니다. 모든 연결 성분은 이런 점을 포함합니다.
[번호가 `m`과 `n`인 점 사이의 경로](../../topology/fibercosets.jhp)는
상을 취했을 때 `n − m`번 감기는 `a`에서의 루프와 대응합니다. 주어진
경로를 뒤집어 `X`로 사영하면 이 루프를 얻습니다. 따라서
`fiberCosets`는 섬유의 연결 성분들을 `X`의 루프에 감김수를 대응시키는
사상의 상에 대한 잉여류로 나타냅니다.

차수가 `d`인 원의 자기 사상에서는
[연결 성분](../../topology/circleclasses.jhp)이
[`d`를 법으로 하는 정수의 잉여류](quotients.md#부호-있는-정수의-잉여류)와
동치입니다. `d = 0`이면 각 정수에 원 하나씩이 대응합니다.
`d ≠ 0`이면 잉여류가 섬유의 점 자체를 분류합니다. 같은 잉여류로
`circleDeckMod`를 통해 덱 변환의 공간도 나타낼 수 있습니다.

```jihoop check
import "@libmath/circlecovers.jhp" *

theorem components(f: Circle -> Circle)
    -> Equiv(IntMod(circleMapDegree(f)), SetTrunc(FiberOf(Circle, Circle, f, f(base)))) {
    circleFiberClasses(f)
}

theorem sheets(d: Int, h: Path(Int, d, intZero) -> Empty)
    -> Equiv(IntMod(d), FiberOf(Circle, Circle, circleDegreeMap(d), base)) {
    circleFiberAtDegree(circleDegreeMap(d), d, circleDegreeMapBeta(d), h)
}

theorem label(f: Circle -> Circle, h: Path(Int, circleMapDegree(f), intZero) -> Empty, m: Int)
    -> Path(FiberOf(Circle, Circle, f, f(base)), fst(circleFiberMod(f, h))(intMod(circleMapDegree(f), m)),
        (base, turnsAt(f(base), m))) {
    refl
}
```

## 순환 덮개

원의 자기 사상에서 섬유의 각 연결 성분에 붙인 번호에 루프의 감김수를
더하면 [모노드로미](../../topology/circlemonodromy.jhp)를 얻습니다.
차수가 0이 아니면 `circleMonodromy`는 섬유의 각 점에 대해 이 공식을
증명합니다. 섬유의 점에 들어 있는 경로 뒤에 루프를 이어 붙이는
운반의 방향이 덧셈의 부호를 결정합니다.

[CyclicCover](../../topology/cycliccover.jhp)는 `d`를 법으로 하는 잉여류의
집합을 1을 더하는 순열로 자기 자신과 붙입니다. `cyclicReduce`는 정수
덮개의 각 섬유에서 `d`를 법으로 하는 잉여류를 취합니다. 이 사상은
운반과 교환하므로 감김수가 `−3`인 루프를 따라가면 각 번호에서 3을
뺍니다. 양수든 음수든 `d ≠ 0`이면 모든 점에서 `cyclicFibers`로 이
덮개와 `circleDegreeMap(d)`의 섬유 사이의 동치를 얻습니다. 전체 공간은
원이고, 사영을 계산하면 같은 차수의 사상이 됩니다.

[법이 0, 1, 2인 경우](../../topology/cycliccases.jhp)를 확인해 봅시다.
0을 법으로 하면 전체 공간이 축약 가능한
[보편 덮개](../../topology/universal.jhp)를 얻습니다. 1을 법으로 하면
각 섬유가 축약됩니다. 2를 법으로 하면 번호는 짝홀성으로 결정됩니다.
`cyclicSheets`는 이 덮개와 `red`, `blue`, `rise`, `fall`로 생성된 두 겹
덮개 사이의 동치를 줍니다.

```jihoop check
import "@libmath/circlecovers.jhp" *

theorem followLoop(d: Int, p: Loops, m: Int)
    -> Path(IntMod(d), transport(path i => CyclicCover(d, p(i)), intMod(d, m)), intMod(d, addInt(m, winding(p)))) {
    cyclicFollow(d, p, m)
}

theorem total(d: Int, h: Path(Int, d, intZero) -> Empty, x: Circle)
    -> Path(Circle, fst(fst(cyclicTotal(d, h))(x)), circleDegreeMap(d, x)) {
    refl
}

theorem universal : IsContr(Sigma(t: Circle, CyclicCover(intZero, t))) { cyclicZeroTotal }
theorem parity(m: Int) -> Path(Bool, fst(cyclicTwo(base))(intMod(intTwo, m)), oddInt(m)) { refl }
```

## 원 사상의 덱 변환

덱 변환은 동치 `u`와 호모토피 `p(x) : f(x) = f(u(x))`로 이루어집니다.
덱 변환은 섬유의 점 `(x, q)`를 `(u(x), sym(p(x)) · q)`로 보냅니다.
[합성](../../topology/overgroup.jhp)은 경로를 따라가는 순서를 따릅니다.
따라서 `u`와 `v`를 이 순서로 곱하면 `x`가 `v(u(x))`로 갑니다.
곱의 삼각형도 계산되므로 선택한 점에서 곱을 평가한 결과는 그 점에서
`u`를 평가한 결과에 `v`를 작용시킨 것과 같습니다.

차수가 `d ≠ 0`이면 번호가 `r`인 대칭은 `m`번 점을 `m + r`번 점으로
보냅니다. 이 [평행이동 법칙](../../topology/circledeck.jhp)으로
`circleDeckMod`가 군 동형임을 증명합니다. 같은 섬유 안에서 한 점을
다른 점으로 옮기는 변환은 [정확히 하나](../../topology/deckorbit.jhp)입니다.
`circleDeckTorsor`는 이 작용을 잉여류의 덧셈군에 대한 토서로 나타냅니다.
토서의 바탕 집합을 계산하면 섬유가 그대로 나오며 원점을 고를 필요가 없습니다.

```jihoop check
import "@libmath/circlecovers.jhp" *

theorem deckLaw(f: Circle -> Circle, h: Path(Int, circleMapDegree(f), intZero) -> Empty)
    -> GroupIso(IntMod(circleMapDegree(f)), CircleDeck(f), intModGroup(circleMapDegree(f)), circleDeckGroup(f, h)) {
    circleDeckIso(f, h)
}

theorem move(f: Circle -> Circle, h: Path(Int, circleMapDegree(f), intZero) -> Empty, t: Circle,
    x: FiberOf(Circle, Circle, f, t), y: FiberOf(Circle, Circle, f, t))
    -> IsContr(Sigma(d: CircleDeck(f), Path(FiberOf(Circle, Circle, f, t), fst(circleDeckAction(f, d, t))(x), y))) {
    circleDeckMoves(f, h, t, x, y)
}

theorem sheets(f: Circle -> Circle, h: Path(Int, circleMapDegree(f), intZero) -> Empty, t: Circle)
    -> Path(Type, torsorSet(intModGroup(circleMapDegree(f)), circleDeckTorsor(f, h, t)), FiberOf(Circle, Circle, f, t)) {
    refl
}
```

## 한 원 사상을 다른 원 사상을 따라 들어 올리기

`f`에서 `g`로 가는 [기저 위 사상](../../topology/overmaps.jhp)은 사상
`k`와 `f`에서 `g ∘ k`로 가는 호모토피로 이루어집니다. 동치
`fiberMaps`는 이 자료를 각 섬유 사이의 사상으로 바꿉니다. 이 사상족을
`(x, refl)`에서 평가하면 `k(x)`를 복원할 수 있습니다.

차수가 각각 `m`, `n`인 원 사상에 대해
[circleLifts](../../topology/circlelift.jhp)는 들어 올림의 공간을
서로 독립인 두 가지 선택으로 나눕니다.

- `f(base)` 위에 놓인 `g`의 섬유에서 점을 하나 고릅니다. 이 점은
  `base`가 가는 곳과 그 상을 `f(base)`와 연결하는 경로를 기록합니다.
- `LiftDegree(m, n)`의 항은 정수 `j`와 `n · j = m`의 증명을 줍니다.
  이 정수는 바로 `k`의 차수입니다.

들어 올림이 존재할 필요충분조건은 `n`이 `m`을 나누는 것입니다.
`n ≠ 0`이면 이때 첫 번째 선택만으로 들어 올림이 유일하게 결정됩니다.
임의의 두 들어 올림에 대해 첫 번째 것의 뒤에
[합성](../../topology/liftdeck.jhp)해 두 번째 것을 얻는 덱 변환은
정확히 하나입니다. 여기에 `|m| = |n|`도 성립하면 모든 들어 올림이
동치입니다. 두 차수가 모두 0이면 두 번째 선택에 모든 정수가 가능합니다.

[표준 차수 사상](../../topology/powerlift.jhp)에서 차수 `−6`인 사상을
두 배 사상을 따라 기준점을 보존하며 들어 올리면 차수 `−3`인 사상으로
계산됩니다. 기준점 조건을 잊으면 2를 법으로 하는 두 잉여류가 모두
나타납니다. `basedFactorCompose` 정리는 기준점을 갖춘 들어 올림의
합성이 부호 있는 인수의 곱과 대응함을 보입니다.

```jihoop check
import "@libmath/circlecovers.jhp" *

def minusThree : Int { Below(suc(suc(zero))) }
def minusSix : Int { Below(suc(suc(suc(suc(suc(zero)))))) }
def signed : LiftDegree(minusSix, intTwo) { (minusThree, refl) }

theorem factor(x: Circle)
    -> Path(Circle, fst(fst(fst(basedPowerLifts(minusSix, intTwo))(signed)))(x), circleDegreeMap(minusThree, x)) {
    refl
}

theorem twoNonzero(p: Path(Int, intTwo, intZero)) -> Empty {
    intOneNotZero(path i => halfInt(p(i)))
}

theorem choices : Equiv(IntMod(intTwo), PowerLift(minusSix, intTwo)) {
    powerLifts(minusSix, intTwo, twoNonzero, signed)
}

theorem zeroDegrees : Equiv(Int, BasedPowerLift(intZero, intZero)) {
    composeEquiv[Int, LiftDegree(intZero, intZero), BasedPowerLift(intZero, intZero)](
        reverseEquiv(zeroLiftDegree), basedPowerLifts(intZero, intZero))
}
```
