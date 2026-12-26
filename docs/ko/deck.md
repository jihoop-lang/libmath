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

## 함수의 섬유에서 나가는 사상

`f : X -> Y`와 `Y` 위의 타입족 `P`가 있다고 합시다. 각 섬유에서
나가는 사상에 `(x, refl)`을 넣으면 `f`를 따라 당겨 온 `P`의 단면을
얻습니다. 거꾸로 `y` 위의 섬유에 속한 `(x, p)`에서 값을 구하려면
`x`에서의 값을 `p`를 따라 운반합니다.
[mapsFromFibers](../../topology/fibersections.jhp)는 각 `x`에서
`pathYoneda`를 적용해 이 동치를 증명합니다.

```jihoop check
import "@libmath/deck.jhp" *

theorem atPoint(X: Type, Y: Type1, f: X -> Y, P: Y -> Type1, g: (y: Y) -> FiberOf(X, Y, f, y) -> P(y), x: X)
    -> Path(P(f(x)), fst(mapsFromFibers.{0, 1, 1}[X, Y](f, P))(g, x), g(f(x), (x, refl))) { refl }

theorem atFiber(X: Type, Y: Type1, f: X -> Y, P: Y -> Type1, h: (x: X) -> P(f(x)), y: Y, t: FiberOf(X, Y, f, y))
    -> Path(P(y), fst(snd(snd(mapsFromFibers.{0, 1, 1}[X, Y](f, P))))(h, y, t),
        transport(path i => P(snd(t)(i)), h(fst(t)))) {
    mapsFromFibersBeta.{0, 1, 1}[X, Y](f, P, h, y, t)
}
```

정의역의 각 섬유가 `f`의 섬유와 동치인 경우도 있습니다.
`mapsFromFiberModelAt`은 그 동치로 `(x, refl)`에 대응하는 점에서
원래 사상의 값을 돌려받는다는 정리입니다.
[순환 덮개의 계산](cyclic.md#고차-섬유)에서 이 정리를 번호가 0인
시트에 적용합니다.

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

이 운반 사상의 역함수 법칙만 필요하다면 `representedBiInv`를
사용하세요. [유한 덮개](circleclassification.md#유한-덮개의-공간)에서는
이 정리로 덮개마다 역함수의 구성을 전개하지 않고 운반을 계산할 수
있습니다. [centerFiber](../../foundations/totalspace.jhp)의 두 역함수는
모두 중심으로 되돌아가는 운반으로 계산됩니다.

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

## 덱 변환을 합성하는 순서

타입족의 루프 `p`는 `deckAt(F, p, a, x)`로 각 섬유에 작용합니다.
`deckAtRefl`과 `deckAtInverse`는 각각 항등 변환과 역변환의 작용을
나타냅니다. `deckAtConcat`은 두 변환을 진행 순서대로 적용하고
`deckAtAlong`은 각 변환이 밑공간의 경로를 따른 운반과 교환함을
보입니다. 네 법칙은 모든 타입족에 적용됩니다.

전체 공간이 축약 가능하면 [universalDeckLoops](../../topology/universaldeck.jhp)는
`p`를 밑공간의 루프로 해독합니다. 지정한 장에서 이 루프를 들어 올리면
`p`로 이동한 장에 도착합니다. 이렇게 두 루프 공간 전체의 동치를 얻습니다.

이 밑공간의 루프를 `s`라고 합시다. 다른 루프 `r`을 따라 도달한 장에
덱 변환을 적용한 결과는 출발점에 먼저 덱 변환을 적용하고 나서 `r`을
들어 올려도 같습니다. 도착하는 장은 `s` 다음에 `r`을 따라간 결과입니다.
각 덱 변환은 자신의 루프를 앞에 붙입니다. 두 변환을 연이어 적용하면
나중에 적용한 변환의 루프가 맨 앞에 놓입니다.

밑공간의 루프가 집합을 이루면 [universalDeckIso](../../topology/deckgroup.jhp)는
해독한 루프의 방향을 뒤집어 진행 순서대로 곱하는 군 사이의 동형을
얻습니다. 밑공간이 작은 타입이면 `universalDeckPi1`이 이 군과 기본군
사이의 동형을 줍니다.

```jihoop check
import "@libmath/deck.jhp" *

theorem general(X: Type1, a: X, F: X -> Type, z: F(a), c: IsContr(Sigma(x: X, F(x))))
    -> Equiv(Path(X -> Type, F, F), Path(X, a, a)) { universalDeckLoops.{1, 0}[X](a, F, z, c) }

theorem fundamental(X: Type, a: X, F: X -> Type, z: F(a), c: IsContr(Sigma(x: X, F(x))), s: IsSet(Path(X, a, a)))
    -> GroupIso(DeckLoops(F), Pi1(X, a), universalDeckGroup(a, F, z, c, s), fundamentalGroup(X, a)) {
    universalDeckPi1(a, F, z, c, s)
}
```

## 정수와 단어로 나타낸 이동

원에서는 [0의 상](../../topology/decklabels.jhp)만 읽어도 군 동형을 얻습니다.
정수의 덧셈은 교환 법칙을 만족하므로 두 번의 이동 순서가 결과에
영향을 주지 않습니다.

```jihoop check
import "@libmath/deck.jhp" *

theorem move(n: Int, x: Int)
    -> Path(Int, transport(path i => integerShift(n, i, base), x), addInt(n, x)) {
    integerShiftAction(n, x)
}

theorem moveTwice(n: Int, m: Int)
    -> Path(IntegerDeck, integerShift(addInt(n, m)), concat(integerShift(n), Cover, integerShift(m))) {
    integerShiftAdd(n, m)
}
```

주기 0의 순환 덮개에서는 [cyclicZeroDeckIso](../../topology/cyclictranslations.jhp)가
잉여류로 기술한 덱 군을 정수 이동군과 연결합니다. 좌표를 바꾸기
전과 후에 같은 이동을 적용할 수 있습니다. 이 등식은 원 위의 모든
점에서 성립합니다.

```jihoop check
import "@libmath/deck.jhp" *

theorem integers(p: CyclicLoops(intZero), t: Circle, x: CyclicCover(intZero, t))
    -> Path(Cover(t), fst(cyclicZero(t))(transport(path i => p(i, t), x)),
        deckAt(Cover, fst(fst(cyclicZeroDeckIso))(p), t, fst(cyclicZero(t))(x))) {
    cyclicZeroDeckAction(p, t, x)
}
```

[8자 공간](eight.md)에서 루프를 들어 올리면 오른쪽에 단어가 붙습니다.
덱 변환은 왼쪽에 단어를 붙입니다. `A`와 `B`로 차례로 이동하면 원래
단어 앞에 `BA`가 붙습니다. `BA`와 `AB`는 축약해도 다르므로 이 두
덱 변환은 서로 교환하지 않습니다.

```jihoop check
import "@libmath/deck.jhp" *

theorem prefixAction(w: Word, x: Word)
    -> Path(Word, transport(path i => wordShift(w, i, crossing), x), mulWord(w, x)) {
    wordShiftAction(w, x)
}

theorem composition(x: Word, y: Word)
    -> Path(WordDeck, concat(wordShift(x), EightCover, wordShift(y)), wordShift(mulWord(y, x))) {
    wordShiftConcat(x, y)
}

theorem noncommuting : Path(WordDeck,
    concat(wordShift(generatorA), EightCover, wordShift(generatorB)),
    concat(wordShift(generatorB), EightCover, wordShift(generatorA))) -> Empty { wordDeckOrder }
```

동치 `wordDeckLabels`는 앞에 붙인 단어를 그대로 읽습니다.
군 동형 `wordDeckIso`는 그 단어의 역원을 읽습니다. 역원을 취하면
곱의 순서가 한 번 더 뒤집혀 진행 순서와 일치합니다.

```jihoop check
import "@libmath/deck.jhp" *

theorem corrected(p: WordDeck)
    -> Path(Word, fst(fst(wordDeckIso))(p), inverseWord(transport(path i => p(i, crossing), emptyWord))) { refl }

theorem preserveOrder(p: WordDeck, q: WordDeck)
    -> Path(Word, fst(fst(wordDeckIso))(concat(p, EightCover, q)),
        mulWord(fst(fst(wordDeckIso))(p), fst(fst(wordDeckIso))(q))) {
    snd(fst(wordDeckIso))(p, q)
}
```
