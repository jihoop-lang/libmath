# 경로족과 보편 덮개

타입 `X`의 한 점 `a`에서 출발하는 경로족 `x ↦ Path(X, a, x)`의
전체 공간은 축약 가능합니다. 끝점을 움직이면서 각 경로를 출발점으로
줄일 수 있기 때문입니다. [deck 모듈](../../deck.jhp)에서는 이 성질로
타입족과 그 사이의 사상, 경로를 분류합니다. 섬유에 고차 경로가 있어도
성립하는 결과입니다.

## 경로에서의 평가

`a`에서 출발하는 각 경로를 도착점 위의 섬유 `P`의 점으로 보내는 규칙은
`refl`에서의 값으로 결정됩니다.
[pathYoneda](../../topology/contractiblecover.jhp)가 이 동치를 줍니다.
역함수는 `P(a)`의 점을 받아 각 경로를 따라 운반합니다.
두 계산은 우주 준위가 서로 달라도 성립합니다.

```jihoop check
import "@libmath/deck.jhp" *

theorem evaluate(X: Type1, a: X, P: X -> Type, f: (x: X) -> Path(X, a, x) -> P(x))
    -> Path(P(a), fst(pathYoneda.{1, 0}[X](a, P))(f), f(a, refl)) { refl }

theorem extend(X: Type, a: X, P: X -> Type1, z: P(a), b: X, p: Path(X, a, b))
    -> Path(P(b), fst(snd(snd(pathYoneda.{0, 1}[X](a, P))))(z, b, p),
        transport(path i => P(p(i)), z)) { refl }
```

더 일반적으로, `X` 위에서 `F`에서 `P`로 가는 사상은 `F`의 전체 공간
위에 정의한 `(x,z) ↦ P(x)`의 단면입니다. 전체 공간이 축약 가능하면
[centerSections](../../foundations/totalspace.jhp)로 중심에서의 값만으로
단면을 복원합니다. 이로부터 임의의 도착 타입족에 대해
`totalEvaluation`을 얻습니다.

## 경로로 표현되는 타입족

`F(a)`의 한 점 `z`를 고릅니다.
[경로족 판정법](../../topology/pathfamilies.jhp)에 따르면 `F`의 전체 공간이
축약 가능할 필요충분조건은 `z`의 운반이 모든 `x`에 대해 `a`에서 `x`로
가는 경로와 `F(x)` 사이의 동치가 되는 것입니다. 원에서 0을 운반하면
감김수를 얻고, 8자 공간에서 빈 단어를 운반하면 축약된 단어를 얻습니다.

```jihoop check
import "@libmath/deck.jhp" *

theorem integers(p: Loops) -> Path(Int, fst(representedFamily(base, Cover, intZero, circleCoverContr, base))(p), winding(p)) {
    refl
}

theorem words(p: EightLoops)
    -> Path(Word, fst(representedFamily(crossing, EightCover, emptyWord, universalCoverContr, crossing))(p), readLoop(p)) {
    refl
}
```

밑공간과 섬유가 같은 우주에 있으면 `classifyPathFamilies(X)`는 `X`와
전체 공간이 축약 가능한 타입족들의 타입 사이의 동치를 줍니다.
역함수는 중심이 놓인 밑공간의 점을 읽습니다. 각 점을 그 점에서
출발하는 경로족으로 보내면 두 점 사이의 경로와 두 경로족 사이의
경로가 동치입니다. 출발점을 경로 `p`를 따라 움직인 뒤 항등 경로에서
평가하면 `p`의 역경로가 나옵니다.

```jihoop check
import "@libmath/deck.jhp" *

theorem reverseDirection(X: Type1, a: X, b: X, p: Path(X, a, b))
    -> Path(Path(X, b, a), fst(pathFamilyPaths[X](a, b))(path i => fn x => Path(X, p(i), x)), sym(p)) {
    pathFamilyReverse(p)
}
```

## 지정점을 보존하는 경로

`F`와 `G`의 전체 공간이 모두 축약 가능하다고 합시다. 두 타입족
사이의 사상은 운반과 교환합니다. 위 판정법으로 각 섬유에서 사상의
정의역과 공역을 같은 경로 공간으로 표현할 수 있으므로 이 사상은
각 섬유에서 동치입니다. 따라서 `universalIsos`는 한 점의 상만으로
섬유별 동치를 복원합니다.

두 타입족이 같은 우주에 있으면 `universalFamilyPaths`가 이 평가와
유니밸런스를 결합합니다. `F`에서 `G`로 가는 경로는 `z`를 어디로
운반하는지로 결정됩니다. 도착점을 지정하면 경로와 지정한 등식을
짝지은 타입이 축약 가능합니다. 원의 보편 덮개에서는 모든 정수를
이런 방식으로 지정할 수 있습니다.

```jihoop check
import "@libmath/deck.jhp" *

theorem unique(n: Int)
    -> IsContr(Sigma(p: Path(Circle -> Type, Cover, Cover), Path(Int, transport(path i => p(i, base), intZero), n))) {
    universalPointedPaths(base, Cover, intZero, circleCoverContr, Cover, n, circleCoverContr)
}
```

주기가 임의의 정수일 때 잉여류만큼 이동하는 계산은
[순환 덮개 사이의 경로](cyclic.md#순환-덮개-사이의-경로)에서 볼 수 있습니다.
