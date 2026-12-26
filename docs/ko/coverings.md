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
