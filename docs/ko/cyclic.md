# 원의 순환 덮개

[원 덮개 모듈](../../circlecovers.jhp)은 정수 차수로 섬유와 덱 변환,
들어 올림을 계산합니다. 기본 연산은 잉여류에 1을 더하는 평행이동입니다.
루프를 따라가면 감김수만큼 이 이동을 반복하게 됩니다.
임의의 타입족에서 [순환 덮개를 판별](circleclassification.md)하려면
시트 하나의 궤도를 따라가면 됩니다.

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

theorem choices : Equiv(IntMod(intTwo), PowerLift(minusSix, intTwo)) {
    powerLifts(minusSix, intTwo, nonzeroInt(intTwo, refl), signed)
}

theorem zeroDegrees : Equiv(Int, BasedPowerLift(intZero, intZero)) {
    composeEquiv[Int, LiftDegree(intZero, intZero), BasedPowerLift(intZero, intZero)](
        reverseEquiv(zeroLiftDegree), basedPowerLifts(intZero, intZero))
}
```

## 여러 바퀴의 고정점

원 위의 타입족 `P`가 있고 `base`에서의 섬유가 집합이라고 합시다.
`CyclicCover(m)`에서 `P`로 가는 사상은 0번 겹의 상 `r`로 결정됩니다.
`m`바퀴를 돌면 출발한 겹으로 돌아오므로 `r`도 운반을 거쳐 자기
자신으로 돌아와야 합니다.

반대로 이 고정점이 주어지면 `r`에서 출발해 `z`바퀴를 돕니다. 도착점은
`z`의 [주기함수](quotients.md#주기함수)이므로 잉여류 위의 함수가 됩니다.
한 바퀴를 더 도는 연산은 이 함수와 교환합니다. 이로써 원의 귀납법에
필요한 정사각형을 얻습니다. 따라서
[분류의 역함수](../../topology/cyclicfixed.jhp)는 대표가 양수, 0, 음수인
모든 경우에 운반으로 계산됩니다.

```jihoop check
import "@libmath/deck.jhp" *

theorem classify(m: Int, P: Circle -> Type1, s: IsSet(P(base)))
    -> Equiv((t: Circle) -> CyclicCover(m, t) -> P(t),
        Sigma(r: P(base), Path(P(base), transport(path i => P(turns(m, i)), r), r))) {
    cyclicMapsTo.{1}(m, P, s)
}

theorem extend(m: Int, P: Circle -> Type1, s: IsSet(P(base)), r: P(base), h: TurnFixed.{1}(m, P, r), x: Int)
    -> Path(P(base), cyclicExtend.{1}(m, P, s, r, h, base, intMod(m, x)), transport(path i => P(turns(x, i)), r)) {
    refl
}
```

도착하는 쪽이 주기 `n`의 순환 덮개이면 고정점 조건은 `n`이 `m`을
나눈다는 뜻입니다. [비교 정리](../../topology/cycliccomparison.jhp)는
`cyclicMaps`의 두 좌표를 모두 계산으로 복원하고 두 동치 사이에 경로를
줍니다. 특히 운반을 쓰는 일반적인 역함수와 아래의 직접적인 축소 공식이
일치합니다.

```jihoop check
import "@libmath/deck.jhp" *

theorem sameData(m: Int, n: Int, f: CyclicMap(m, n))
    -> Path(Prod(IntMod(n), IntDivides(n, m)), fst(cyclicMapsByTurns(m, n))(f), fst(cyclicMaps(m, n))(f)) { refl }

theorem sameMaps(m: Int, n: Int, h: IntDivides(n, m), r: IntMod(n))
    -> Path(CyclicMap(m, n), fst(snd(snd(cyclicMapsByTurns(m, n))))((r, h)), cyclicMap(m, n, h, r)) {
    path i => fst(snd(snd(cyclicMapsComparison(m, n, i))))((r, h))
}
```

## 고차 섬유

`m`이 0이 아니면 섬유에 비자명한 루프가 있어도 **모든** 타입족
`P`에 같은 고정점 분류를 쓸 수 있습니다. 차수가 `m`인 원 사상의
각 섬유가 `CyclicCover(m)`과 동치이기 때문입니다.
[그 섬유에서 나가는 사상](deck.md#함수의-섬유에서-나가는-사상)은
원 사상을 따라 당겨 온 `P`의 단면에 해당합니다. 원 귀납법을 쓰면
한 점과 `m`바퀴 뒤에 그 점으로 돌아오는 경로를 얻습니다.
어느 경로로 돌아오는지도 분류에 포함합니다.

주기가 0이면 순환 덮개는 보편 덮개입니다. 전체 공간이 축약
가능하므로 원점에서 값을 읽으면 `P(base)`의 한 점만 남습니다.
섬유가 집합인 경우 [두 동치](../../topology/cyclichigher.jhp)는
앞서 얻은 결과와 일치합니다. 주기가 0일 때는 고정점의 경로를
잊은 뒤 비교합니다.

```jihoop check
import "@libmath/deck.jhp" *

theorem arbitrary(m: Int, h: Path(Int, m, intZero) -> Empty, P: Circle -> Type1)
    -> Equiv(CyclicMapTo.{1}(m, P), TurnFixedPoints.{1}(m, P)) {
    cyclicMapsHigher.{1}(m, h, P)
}

theorem universal(P: Circle -> Type1) -> Equiv(CyclicMapTo.{1}(intZero, P), P(base)) {
    cyclicMapsZero.{1}(P)
}
```

주기가 0인 고정점에서 [경로를 잊는 사상](../../topology/zerofixed.jhp)의
`r` 위 섬유는 `P(base)`의 점 `r`에서의 루프 공간입니다. 따라서
이 사상이 동치일 필요충분조건은 `P(base)`가 집합이라는 것입니다.

목표 타입족이 [상수 원](../../topology/cyclicconstants.jhp)인 경우를
봅시다. 주기가 0이 아니면 `cyclicCircleClasses`가 사상 공간의 연결
성분을 정수로 분류합니다. 주기가 0이면 연결 성분이 하나뿐입니다.
[고정점 공간](../../topology/fixedcircle.jhp)에는 여전히 정수마다
연결 성분이 하나씩 있으므로 두 공간 사이에는 동치가 존재하지
않습니다.

```jihoop check
import "@libmath/deck.jhp" *

theorem oneComponent : IsContr(SetTrunc(CyclicMapTo(intZero, fn t => Circle))) { cyclicZeroClasses }

theorem manyComponents : Equiv(SetTrunc(TurnFixedPoints(intZero, fn t => Circle)), Int) {
    fixedCircleClasses(intZero)
}

theorem impossible : Equiv(CyclicMapTo(intZero, fn t => Circle), TurnFixedPoints(intZero, fn t => Circle))
    -> Empty { noZeroFixedClassification }
```

## 순환 덮개 사이의 사상

법이 `m`인 덮개에서 법이 `n`인 덮개로 가는
[사상](../../topology/cyclicmaps.jhp)이 존재할 필요충분조건은 `n`이
`m`을 나누는 것입니다. `m`바퀴를 돌면 출발한 겹으로 돌아오므로
도착하는 쪽에서도 `m`바퀴를 돌면 같은 겹으로 돌아와야 합니다.
반대로 이 조건이 성립하면 [법을 n으로 바꾸는 축소 사상](quotients.md#부호-있는-정수의-잉여류)을
사용할 수 있습니다.

모든 사상은 각 섬유에서 전사입니다. 0번 겹에서의 값 `r`을 알면
나머지 값도 `[z] ↦ r + [z]`로 정해집니다. 이동량이 각각 `r`, `s`인
사상을 합성할 때는 `r`을 마지막 법으로 줄인 뒤 `s`를 더합니다.
`m = 0`인 보편 덮개에서 출발하는 사상에도 이 공식이 적용됩니다.
[안정자 판정법](covermaps.md#순환-덮개-사이의-사상과-비교하기)도
같은 동치를 주며 역방향 사상까지 일치합니다.

두 차수가 모두 0이 아니면 [powerLiftMaps](../../topology/cycliclift.jhp)가
앞에서 구한 들어 올림을 순환 덮개 사이의 사상으로 바꾸며 합성을 보존합니다.
[차수 −6의 예](../../tests/cycliclift.jhp)에서 두 전체 공간을 잇는
차수 −3인 사상은 각 겹의 번호를 그 번호의 짝홀성으로 보냅니다.

```jihoop check
import "@libmath/circlecovers.jhp" *

theorem periods(n: Int, p: Loops, r: IntMod(n))
    -> Equiv(Path(IntMod(n), transport(path i => CyclicCover(n, p(i)), r), r), IntDivides(n, winding(p))) {
    cyclicPeriod(n, p, r)
}

theorem classify(m: Int, n: Int)
    -> Equiv(CyclicMap(m, n), Prod(IntMod(n), IntDivides(n, m))) {
    cyclicMaps(m, n)
}

theorem reduce(m: Int, n: Int, h: IntDivides(n, m), z: Int)
    -> Path(IntMod(n), cyclicProjectionMap(m, n, h, base, intMod(m, z)), intMod(n, z)) {
    refl
}
```

## 덮개의 장수와 올림 계산

차수 −3인 사상의 덮개는 세 장입니다. 일반적으로 `d ≠ 0`일 때
[나눗셈 알고리즘](quotients.md#부호-있는-정수의-나눗셈)으로 잉여류에
`Slot(absInt(d))`의 번호를 매깁니다.
[circleFiberSlots](../../topology/cyclicfinite.jhp)는 `f(base)` 위의 섬유에서
번호 k를 `(base, turnsAt(f(base), Above(k)))`로 보냅니다. 같은 번호로
`circleDeckSlots`가 덱 변환을 열거합니다. 루프를 따라 번호가 뒤바뀔 수
있으므로 임의의 점에서 `circleFiberSize`는 번호 매김의 존재만 증명합니다.

표준 거듭제곱 사상에 대해 `decidePowerLift(m, n)`은 `n · k = m`을 풀어
차수 k인 올림을 구성합니다. 6과 −3을 주면 차수 −2인 사상을 고릅니다.
올림 세 개는 모두 차수가 같고 기점에서의 값이 다릅니다.
`powerLiftSlots`로 세 가지를 열거할 수 있습니다. 임의의 사상 `f`와
`g`에 대해서는 `decideCircleLiftAtDegree`가 두 차수의 증명을 받아
올림의 존재 여부를 판정합니다. 목표 차수가 0이 아니고 원래 차수를
나누면 `circleLiftSize`가 올림의 개수를 알려 줍니다.

```jihoop check
import "@libmath/circlecovers.jhp" *

def minusThree : Int { Below(suc(suc(zero))) }
def six : Int { Above(suc(suc(suc(suc(suc(suc(zero))))))) }

theorem threeLifts : Equiv(Slot(suc(suc(suc(zero)))), PowerLift(six, minusThree)) {
    powerLiftSlots(six, minusThree, nonzeroInt(minusThree, refl),
        verdictTrue(decideIntDivides(minusThree, six), refl))
}

theorem factor(x: Circle) -> Path(Circle,
    fst(verdictTrue(decidePowerLift(six, minusThree), refl))(x),
    circleDegreeMap(Below(suc(zero)), x)) { refl }

theorem intoUniversal : Path(Bool, verdict(decideCyclicMap(intTwo, intZero)), false) { refl }
theorem ontoDoubling : Path(Bool, verdict(decideCyclicMap(intZero, intTwo)), true) { refl }
```

순환 덮개에서는 `decideCyclicMap`이 잉여류의 사영을 돌려주고
`decideCyclicMapEq`가 두 사상의 이동량을 비교합니다. `n ≠ 0`이
`m`을 나누면 `cyclicMapSlots`로 사상 |n|개를 열거합니다. `n = 0`이면
`m = 0`일 때만 사상이 존재합니다. `cyclicZeroSize`는 보편 덮개의 장수가
가산 무한임을, `cyclicZeroMaps`는 그 자기 사상이 정수 평행이동임을
보입니다. 차수가 모두 0인 거듭제곱 사상 사이에서 `decidePowerLift`는
가능한 모든 정수 차수 중 0을 고릅니다.

## 순환 덮개 사이의 동형

양방향으로 사상이 있으면 `m | n`과 `n | m`을 모두 얻습니다.
이는 0인 경우까지 포함해 [절댓값의 일치와 동치](../../algebra/intperiod.jhp)입니다.
두 주기의 절댓값이 같을 때 같은 정수를 양쪽 잉여류로 보내면 서로
역인 두 함수가 됩니다. 이 함수들은 원을 한 바퀴 도는 작용과 가환합니다.

[cyclicIsomorphisms](../../topology/cycliciso.jhp)는 절댓값의 일치와
0번 장의 상으로 각 섬유에서 동치인 사상들을 분류합니다. 주기의
절댓값이 같으면 모든 사상이 가역입니다. 예를 들어 주기가 −2와 2인
덮개 사이의 동형은 두 개입니다. `decideCyclicIso`가 고르는 동형은
정수 번호를 보존합니다. 주기 4에서 2로 가는 사상은 0번 장과 2번 장을
같은 장으로 보내므로 가역일 수 없습니다.

```jihoop check
import "@libmath/circlecovers.jhp" *

theorem classify(m: Int, n: Int)
    -> Equiv(CyclicIso(m, n), Prod(IntMod(n), Path(Nat, absInt(m), absInt(n)))) {
    cyclicIsomorphisms(m, n)
}

def minusTwo : Int { Below(suc(zero)) }

theorem changePeriodSign(z: Int) -> Path(IntMod(intTwo),
    fst(verdictTrue(decideCyclicIso(minusTwo, intTwo), refl, base))(intMod(minusTwo, z)),
    intMod(intTwo, z)) { refl }

theorem everyMap(u: CyclicMap(minusTwo, intTwo))
    -> Path(Bool, verdict(decideCyclicInvertible(minusTwo, intTwo, u)), true) { refl }
```

## 순환 덮개 사이의 경로

두 타입족 사이의 경로는 운반을 통해 각 섬유에 작용합니다.
[cyclicPaths](../../topology/cyclicpaths.jhp)는 유니밸런스와 앞의 동형 계산을
결합합니다. 주기가 `m`인 덮개에서 주기가 `n`인 덮개로 가는 경로는
0번 장이 도착한 위치와 두 주기의 절댓값이 같다는 증명으로 결정됩니다.

루프의 경우 주기의 절댓값이 같다는 증명은 유일합니다. 0번 장의
도착점만으로 루프가 결정되고 다른 모든 장도 같은 양만큼 이동합니다.
두 루프를 이어 붙이면 이동량이 더해집니다. 여기서 모든 주기에 대해
군 동형 `cyclicLoopIso`를 얻습니다. 주기가 0이면 정수군 ℤ 전체가 작용합니다.

[cyclicWalk](../../topology/cyclicorbit.jhp)는 0번 장에서 출발하여 원을
`z`바퀴 돌고 `z`의 잉여류에 도착합니다. 이 경로들로 전체 공간이
연결되어 있음을 증명합니다. 따라서 어느 장에서 평가해도 동치를 얻습니다.
같은 점 위의 두 장이 주어지면 `cyclicDeckMoves`는 한 장을 다른 장으로
보내는 루프와 그 유일성 증명을 함께 제공합니다.

```jihoop check
import "@libmath/deck.jhp" *

theorem read(m: Int, n: Int, p: Path(Circle -> Type, CyclicCover(m), CyclicCover(n)))
    -> Path(IntMod(n), fst(fst(cyclicPaths(m, n))(p)), transport(path i => p(i, base), intMod(m, intZero))) { refl }

theorem walk(n: Int, z: Int) -> Path(Loops, path i => fst(cyclicWalk(n, z, i)), turns(z)) { refl }

theorem move(n: Int, t: Circle, x: CyclicCover(n, t), y: CyclicCover(n, t))
    -> IsContr(Sigma(p: CyclicLoops(n), Path(CyclicCover(n, t), transport(path i => p(i, t), x), y))) {
    cyclicDeckMoves(n, t, x, y)
}
```

[cyclicTranslationIso](../../topology/cycliciso.jhp)는 `r`을 더하고 두 역함수는
모두 `−r`을 더합니다. 주기가 0일 때도 기준점 위의 섬유에서는 이 함수들이
직접 계산됩니다. [cyclicTranslationLoop](../../topology/residueloops.jhp)는
유니밸런스를 사용해 이 동치를 루프로 만듭니다. 루프를 따라 운반하면
모든 섬유에서 같은 양만큼 이동하고 거꾸로 따라가면 그만큼 뺍니다.
아래 첫 예제는 0번 장에서 한 칸 뒤로 이동합니다.

`cyclicLoops`는 0번 장의 궤도를 사용합니다. 정방향 사상은 여전히 운반으로
계산되고 역함수와 그 증명은 이제 덮개의 정규성에서 얻습니다.
`cyclicLoopsAgree`는 이 동치 전체가 기존의 `cyclicIsosWhen`으로 만든
동치와 같음을 보입니다. 역함수가 위의 루프로 직접 계산되게 하려면
`cyclicLoopsByTranslation`을 쓰면 됩니다. `cyclicTranslationOrbit`는
이 동치와 `cyclicLoops`를 잇는 경로입니다.

```jihoop check
import "@libmath/deck.jhp" *

theorem moveBack(n: Int)
    -> Path(IntMod(n), transport(path i => cyclicTranslationLoop(n, intMod(n, intOne), ~i, base), intMod(n, intZero)),
        intMod(n, Below(zero))) {
    cyclicTranslationBack(n, intMod(n, intOne), base, intMod(n, intZero))
}

theorem combine(n: Int, r: IntMod(n), s: IntMod(n))
    -> Path(CyclicLoops(n), concat(cyclicTranslationLoop(n, r), CyclicCover(n), cyclicTranslationLoop(n, s)),
        cyclicTranslationLoop(n, mul(intModGroup(n), r, s))) {
    cyclicTranslationSum(n, r, s)
}
```
