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
