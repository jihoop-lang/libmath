# 우주 안의 루프

루프 `p : Path(Type, Bool, Bool)`를 따라 불리언을 운반하면 다시 불리언을
얻습니다. `false`를 운반해 보세요. 그 결과로 루프가 두 원소를 각각 제자리에
두는지, 서로 교환하는지 알 수 있습니다. [공개 모듈](../../universe.jhp)은
이 한 번의 관찰로 루프 전체가 결정된다는 것을 증명합니다.

```jihoop check
import "@libmath/universe.jhp" *

theorem classify : Equiv(Path(Type, Bool, Bool), Bool) { boolUniverseLoops }

theorem swap : Path(Bool, boolLoopCode(ua(colorSwap)), true) { refl }

theorem twice : Path(Path(Type, Bool, Bool), concat(ua(colorSwap), Bool, ua(colorSwap)), refl(Bool)) {
    boolSwapTwice
}

theorem distinct(p: Path(Path(Type, Bool, Bool), ua(colorSwap), refl(Bool))) -> Empty {
    boolApart(true, path i => boolLoopCode(p(i)))
}
```

[유니밸런스](univalence.md)에 의해 이 루프들은 순열과 대응합니다.
단사성이 있으므로 `true`의 상은 나머지 원소입니다.
[`boolLoopNormalize`](../../topology/boolaut.jhp)는 비트에서 각 루프를 복원하고,
`boolLoopConcat`은 루프의 연결을 배타적 논리합으로 계산합니다.

## 집합의 순열

[군의 비교](../../topology/setuniverse.jhp)는 모든 우주 단계에서 성립합니다.
곱에서는 첫 번째 순열을 먼저 적용합니다. X가 집합이면 자기 동치들도
집합을 이루고, X를 기준점으로 한 우주의 반복 루프 공간은 2차원부터
모두 수축 가능합니다.

```jihoop check
import "@libmath/universe.jhp" *

theorem permutations(X: Type1, s: IsSet(X))
    -> GroupIso(Path(Type1, X, X), Equiv(X, X), universeLoopGroup(X, s), permutationGroup(X, s)) {
    universeLoopIso(X, s)
}

theorem higher(X: Type, s: IsSet(X), n: Nat)
    -> IsContr(fst(iteratedLoops.{1}(Type, X, suc(suc(n))))) {
    setUniverseHigher(X, s, n)
}
```

임의의 작은 X에 대해 [`UniversePi1(X)`](../../topology/universegroup.jhp)는
자기 동치들의 연결 성분을 모읍니다. X가 집합이면 `setUniverseIso`가
순열들을 복원합니다. [2차원 구면](delooping.md#우주-안의-루프)에서는
이 성분들이 두 방향에 대응합니다.

## 원 위의 위치와 차수

사상 S¹ → S¹은 기점을 어떤 점 x로 보내고 생성 루프를 x에서의 루프로
보냅니다. [원을 회전](../../topology/circlemaps.jhp)해 x에서의 루프와
기점에서의 루프를 동일시합니다. 이렇게 얻은 루프의 감김수를 읽으면
동치 (S¹ → S¹) ≃ S¹ × ℤ를 얻습니다. 연결 성분을 취하면 차수만 남습니다.
[사상을 합성하면](../../topology/circledegree.jhp) 두 차수가 곱해집니다.

```jihoop check
import "@libmath/universe.jhp" *

theorem maps : Equiv(Circle -> Circle, Prod(Circle, Int)) { circleMaps }

theorem composition(f: Circle -> Circle, g: Circle -> Circle)
    -> Path(Int, circleMapDegree(fn x => f(g(x))), mulInt(circleMapDegree(f), circleMapDegree(g))) {
    circleMapDegreeCompose(f, g)
}

theorem invertible(f: Circle -> Circle)
    -> Equiv(BiInv(Circle, Circle, f), Path(Nat, absInt(circleMapDegree(f)), suc(zero))) {
    circleEquivalenceCriterion(f)
}

theorem loops : Equiv(Path(Type, Circle, Circle), Prod(Circle, Bool)) { circleUniverseLoops }

theorem components : GroupIso(UniversePi1(Circle), Bool, universeGroup(Circle), fst(f2Add)) {
    circleAutIso
}
```

원과 2차원 구면은 [같은 차수 논증](../../topology/degree.jhp)을 공유합니다.
정수 불변량이 자기 사상을 호모토피의 단순 존재에 따라 분류하고 항등 사상과
합성에 대한 법칙을 만족한다고 합시다. 차수가 가역원이면 역함수를 포함하는
연결 성분을 얻습니다. 양쪽 역함수를 갖는다는 조건은 명제이므로 대표가
단순히 존재한다는 것만으로 충분합니다.

차수를 ±1로 제한하면 [자기 동치의 공간](../../topology/circleorientation.jhp)
S¹ × Bool을 얻습니다. 점 좌표는 운반이 기점을 어디로 보내는지 기록하고,
`true`는 방향의 반전을 뜻합니다. [`circleLoopExt`](../../topology/circleaut.jhp)는
두 좌표의 경로에서 우주 루프 사이의 경로를 복원합니다. `circleLoopUniversal`은
집합에 값을 갖는 관찰에는 부호만으로 충분하다는 것을 보입니다.
[테스트](../../tests/circleaut.jhp)에서는 양수, 0, 음수 차수를 비교하고
두 번의 반사를 합성합니다.

## 이중 루프와 호모토피 중심

네 변이 모두 X로 고정된 타입의 정사각형은 X의 각 점에 작용합니다.
점을 각 행을 따라 운반해 보세요.
[`squareTransport`](../../topology/universecenter.jhp)에서 `i | ~i`는
양 끝의 두 행을 고정하므로 그 점에서 시작하고 끝나는 루프를 얻습니다.
점을 바꾸어 가며 이 루프를 모으면 항등 사상의 자기 호모토피, 즉 호모토피
중심의 원소를 얻습니다. 유니밸런스와 [동치 사이의 경로 공간](../../foundations/homotopy.jhp)을
이용하면 이 구성이 모든 우주 단계에서 동치임을 보일 수 있습니다.

```jihoop check
import "@libmath/universe.jhp" *

theorem center(X: Type1) -> Equiv(DoubleLoop.{2}(Type1, X), (x: X) -> Path(X, x, x)) {
    universeCenter(X)
}

theorem second : GroupIso(UniverseSquares(Circle), Int, circleUniverseGroup, integerGroup) {
    circleUniversePi2Iso
}

theorem generator : Path(UniverseSquares(Circle), path i => path j => Hopf(surface(i, j)), universeRotation) {
    hopfGenerates
}

theorem higher(n: Nat) -> IsContr(fst(iteratedLoops.{1}(Type, Circle, suc(suc(suc(n)))))) {
    universeGroupoidHigher(Circle, circleGroupoid, n)
}
```

기점을 바꿀 때 [pointedLoopMap](../../topology/basechange.jhp)은 먼저
함수를 루프에 적용한 다음 주어진 경로를 따라 새 기점으로 옮깁니다.
`pointedLoopMapConcat`은 임의의 함수에 대해 이 연산이 루프의 연결을
보존함을 증명합니다. 함수가 동치이면 `pointedLoopBiInv`로 루프에
유도된 사상이 가역임을 보입니다.

```jihoop check
import "@libmath/universe.jhp" *

theorem change(A: Type1, B: Type, f: A -> B, x: A, y: B, p: Path(B, f(x), y), q: Path(A, x, x))
    -> Path(Path(B, y, y), pointedLoopMap(f, x, y, p, q),
        transport(path i => Path(B, p(i), p(i)), path j => f(q(j)))) { refl }
```

X가 그루포이드이면 호모토피 중심은 루프의 연결을 [점별 곱](../../algebra/family.jhp)으로
하는 군을 이룹니다. `universeCenterIso`는 이 군을 X에서의 우주의
두 번째 호모토피군과 동일시합니다. 에크만–힐튼 논증으로 가환성을 얻습니다.
3차원부터는 모든 고차 호모토피군이 자명합니다.

원의 경우 [기점에서 값을 읽으면](../../topology/circlecenter.jhp) 중심을
원의 루프 공간과 동일시할 수 있습니다. 감김수를 읽어 ℤ를 얻습니다.
모든 점을 한 바퀴 회전시키면 양의 생성자를 얻습니다. `hopfGenerates`는
이 생성자가 2차원 구면 위의 [호프 타입족](../../topology/hopf.jhp)이 정의하는
타입의 정사각형과 같다는 것을 증명합니다.

## 원 위의 타입족

표지가 있는 원 위의 타입족은 `base`에서의 섬유를 X와 동일시하는 경로를
갖습니다. [원 제거자](../../topology/circleuniversal.jhp)를 쓰면 이런 타입족과
X의 자기 동치 사이의 동치를 얻습니다. 단면을 주려면 X의 한 점과 그 점의
상에서 원래의 점으로 돌아오는 경로를 고릅니다. 증명에서는
[`pathOverEquiv`](../../foundations/pathover.jhp)를 이용해 원을 한 바퀴
도는 경로의 올림을 마지막 섬유 안의 경로로 바꿉니다.

```jihoop check
import "@libmath/universe.jhp" *

theorem marked(X: Type) -> Equiv(Equiv(X, X), CircleFamily(X)) { circleFamilies(X) }

theorem fixed(X: Type, e: Equiv(X, X))
    -> Equiv((t: Circle) -> circleCover(e, t), Sigma(x: X, Path(X, fst(e)(x), x))) {
    circleFixedPoints(e)
}
```

[두 이중 덮개](../../topology/doublecover.jhp) 중 상수 타입족의 코드는
`false`이고 두 원소를 교환하는 덮개의 코드는 `true`입니다. 인덱스가 있는
타입족 [`Sheet`](../../topology/sheets.jhp)는 두 번째 경우를 구현합니다.
이 덮개에 단면이 있다면 두 원소를 교환하는 순열의 고정점을 얻게 됩니다.
[임의의 루프를 따라갈 때](../../topology/sheetparity.jhp) 감김수가 홀수일
때에만 두 장이 바뀝니다. 음의 감김수도 포함합니다.

```jihoop check
import "@libmath/universe.jhp" *

theorem indexed : Path(Bool, doubleCoverCode((Sheet, sheetPath(base))), true) { sheetFamilyCode }

theorem impossible(s: (x: Circle) -> Sheet(x)) -> Empty { sheetNoSection(s) }

theorem transportSheet(p: Loops, z: Sheet(base))
    -> Path(Bool, dye(transport(path i => Sheet(p(i)), z)), xor2(dye(z), oddInt(winding(p)))) {
    sheetTransport(p, z)
}
```

[표지가 없는 이중 덮개](../../topology/ordinarycover.jhp)는 `base`에서의 섬유와
`Bool` 사이에 동치가 단순히 존재한다는 사실만 기록합니다. 단면의 존재 여부로
표지에 의존하지 않고 두 코드를 구별할 수 있습니다. `sameDoubleCover`는
코드가 같다는 것과 두 덮개 사이에 경로가 단순히 존재한다는 것이 동치임을
보입니다. 집합에 값을 갖는 모든 불변량은 이 비트를 통해 유일하게 분해됩니다.

```jihoop check
import "@libmath/universe.jhp" *

theorem hasSection(F: DoubleCover)
    -> Equiv(Trunc((t: Circle) -> fst(F)(t)), Path(Bool, coverCode(F), false)) {
    coverSection(F)
}

theorem invariants(B: Type1, h: IsSet(B)) -> Equiv(Bool -> B, DoubleCover -> B) {
    doubleCoverUniversal.{1}[B](h)
}
```

## 원을 두 바퀴 도는 사상

[Sheet의 전체 공간](../../topology/sheetcircle.jhp)도 원입니다.
빨간 점에서 출발해 `rise`를 따라 파란 점에 도달한 뒤 `fall`을 따라
돌아옵니다. 이 두 경로를 합치면 한 바퀴가 됩니다.
역방향에서는 `rise`를 기점으로 수축하고 `fall`을 생성 루프로 보냅니다.
증명에서 `fall` 위의 정사각형은
[concatCorner](../../foundations/cubical.jhp)로 채웁니다.

각 경로를 사영하면 한 바퀴가 되므로
[원 좌표에서 본 사영](../../topology/sheetdegree.jhp)의 차수는 2입니다.
`mapConcat`은 경로를 합성한 뒤 사상을 적용한 결과와 각 경로의 상을
합성한 결과를 잇습니다. 이때 두 경로의 양 끝점이 달라도 됩니다.

```jihoop check
import "@libmath/universe.jhp" *

theorem circuit : Equiv(Circle, Sigma(t: Circle, Sheet(t))) { sheetCircle }

theorem projectedDegree : Path(Int, circleMapDegree(fn x => fst(fst(sheetCircle)(x))), intTwo) {
    sheetDoubleDegree
}

theorem projection(p: SheetLoops) -> Path(Int, winding(path i => fst(p(i))), doubleInt(sheetWinding(p))) {
    sheetProjection(p)
}
```

[기본군에 유도되는 사상](../../topology/sheetloops.jhp)은 정수를 두 배로 만듭니다.
루프를 빨간 점에서 시작하고 끝나는 루프로 들어 올릴 수 있는 필요충분조건은
감김수가 짝수인 것입니다. 예를 들어 거꾸로 두 바퀴를 도는 경로에
`sheetLiftEven`의 역함수를 적용하면 전체 공간에서 거꾸로 한 바퀴 도는
경로로 직접 계산됩니다.

```jihoop check
import "@libmath/universe.jhp" *

def backwardTwice : Loops { turns(Below(suc(zero))) }

def lifted : FiberOf(SheetLoops, Loops, projectSheet, backwardTwice) {
    fst(snd(snd(sheetLiftEven(backwardTwice))))(refl)
}

theorem half : Path(SheetLoops, fst(lifted), path i => traverseSheet(turns(Below(zero), i))) { refl }
```

[차수 2 사상의 섬유들](../../topology/doublingcover.jhp)도 같은 타입족을
이룹니다. 따라서 각도의 절반을 연속적으로 선택할 수 없습니다.
그런 선택은 연결된 이중 덮개의 단면을 주기 때문입니다.

```jihoop check
import "@libmath/universe.jhp" *

theorem fibers(t: Circle) -> Equiv(FiberOf(Circle, Circle, circleDegreeMap(intTwo), t), Sheet(t)) {
    doublingSheet(t)
}

theorem noHalf(g: Circle -> Circle, h: (t: Circle) -> Path(Circle, circleDegreeMap(intTwo, g(t)), t)) -> Empty {
    noCircleHalf(g, h)
}
```

## 섬유족과 차수의 절댓값

사상 `f : X → Z`와 `g : Y → Z`가 기저 `Z` 위에서 동치라는 증거는
동치 `e : X ≃ Y`와 `f`에서 `g ∘ e`로 가는 호모토피입니다.
[섬유족의 분류](../../foundations/maps.jhp)는 이 증거들의 공간과
각 섬유를 잇는 동치 족의 공간이 동치임을 보입니다. 증명에서는
`fiberTotal`로 섬유들의 전체 공간에서 정의역을 복원하고 일가성을
적용합니다.

원이나 2차원 구면의 자기 사상에서 정의역을 동치로 바꾸면 차수에
부호가 곱해집니다. 거꾸로 차수의 절댓값이 같으면 필요한 부호를 차수로
갖는 사상을 택해 정의역 사이의 동치를 얻습니다.
[`sameCircleFibers`와 `sameSphereFibers`](../../topology/degreefibers.jhp)는
**족 전체**에 명제 절단을 적용합니다. 따라서 섬유의 비교가 모든 루프를
따른 운반과 양립해야 합니다. `decideMapFibers`에 측정한 두 차수를
주면 자연수를 비교해 판정 결과를 직접 계산합니다.

```jihoop check
import "@libmath/universe.jhp" *

theorem compare(f: Circle -> Circle, g: Circle -> Circle)
    -> Equiv(Path(Nat, absInt(circleMapDegree(f)), absInt(circleMapDegree(g))),
        Trunc((t: Circle) -> Equiv(FiberOf(Circle, Circle, f, t), FiberOf(Circle, Circle, g, t)))) {
    sameCircleFibers(f, g)
}

def sameSpheres(m: Int, n: Int) -> Bool {
    verdict(decideMapFibers[Sphere](sphereMapClasses, sphereDegreeLaws, sphereDegreeMap(m), sphereDegreeMap(n),
        m, n, sphereDegreeMapBeta(m), sphereDegreeMapBeta(n)))
}

theorem reflected : Path(Bool, sameSpheres(Below(suc(zero)), intTwo), true) { refl }
theorem different : Path(Bool, sameSpheres(intZero, intOne), false) { refl }
```

[연결 공간에서 원으로 가는 사상](../../topology/circlefibers.jhp)의 경우
`base` 위의 섬유를 `Bool`로 표시하면 두 배 사상과 기저 위에서 맺는
동치가 실제로 주어집니다. 모노드로미가 자명하다면 정의역이 원 두 개로
나뉘어 연결성에 모순됩니다. 따라서 원의 자기 사상에서 한 점 위의
섬유가 두 원소를 갖는다는 조건과 차수가 `2` 또는 `−2`라는 조건은
동치입니다. 차수만으로도 표지를 지운 덮개 `degreeTwoCover`를
얻습니다. `degreeTwoCode`는
그 비트가 `true`임을, `degreeTwoNoSection`은 오른쪽 역함수가 존재하지
않음을 보입니다.

```jihoop check
import "@libmath/universe.jhp" *

theorem doubling(X: Type, a: X, c: BasedConnected(X, a), f: X -> Circle,
    e: Equiv(FiberOf(X, Circle, f, base), Bool))
    -> EquivOver[X, Circle, Circle](f, circleDegreeMap(intTwo)) {
    connectedDoubling(a, c, f, e)
}

theorem twoPoints(f: Circle -> Circle, t: Circle)
    -> Equiv(Path(Nat, absInt(circleMapDegree(f)), suc(suc(zero))),
        Trunc(Equiv(FiberOf(Circle, Circle, f, t), Bool))) {
    degreeTwoCriterion(f, t)
}
```

## 원을 기저로 하는 동치

원 위의 두 사상 `f`와 `g`에 대해
[`circleMapsOver`](../../topology/circleover.jhp)는 각 동치 `e`와
호모토피 `p : f ~ g ∘ e`를 다음 두 좌표로 분류합니다.

- `f(base)` 위에 놓인 `g`의 섬유에서 한 점을 얻습니다.
  이 점은 `e(base)`와 `p(base)`의 역경로로 이루어집니다.
- `g`의 차수에 곱해서 `f`의 차수를 얻는 부호는 `e`가 방향을
  뒤집는지 알려 줍니다.

두 좌표는 모두 직접 계산됩니다. `circleFiberEquivalences`는 섬유별
동치 족의 공간을 같은 방식으로 기술합니다. 차수의 절댓값이 같으면
`alignCircleMaps`로 해당 섬유에서 택한 한 점으로부터 동치를
구성할 수 있습니다. 감김수로 정한 대표 사상끼리는 `alignTurns`에서
항상 `base`를 택할 수 있습니다.

차수가 0이 아니면 부호가 하나로 결정됩니다. 이때 `nonzeroCircleDeck`은
원을 기저로 하는 자기동치의 공간이 한 섬유와 동치임을 보입니다.
차수가 0이면 두 부호가 모두 남습니다. 이 경우 주어진 사상과
`f(base)`로 가는 상수 사상 사이의 호모토피를 실제로 만들 수 있으며,
`zeroCircleSymmetries`가 자기동치 공간 전체를 `(Circle × Int) × Bool`로
나타냅니다. 정수 좌표는 섬유의 점에 들어 있는 경로의 감김수입니다.

```jihoop check
import "@libmath/universe.jhp" *

theorem compare(f: Circle -> Circle, g: Circle -> Circle)
    -> Equiv(EquivOver[Circle, Circle, Circle](f, g),
        Prod(FiberOf(Circle, Circle, g, f(base)), IntSigns(circleMapDegree(g), circleMapDegree(f)))) {
    circleMapsOver(f, g)
}

theorem reversed : EquivOver[Circle, Circle, Circle](circleDegreeMap(Below(suc(zero))), circleDegreeMap(intTwo)) {
    alignTurns(Below(suc(zero)), intTwo, refl)
}

def k : Circle -> Circle { fn x => base }
def e : EquivOver[Circle, Circle, Circle](k, k) { (circleReflection, fn x => sym(loop)) }

theorem wind : Path(Int, snd(fst(fst(constantCircleDeck)(e))), intOne) { refl }
```

## 이중 덮개의 대칭

비트는 연결 성분을 기록합니다. 덮개에는 기준점 위의 실제 섬유도 있습니다.
이는 두 장의 순서를 지정하지 않은 [두 원소 타입](../../topology/twotypes.jhp)입니다.
[이중 덮개의 전체 공간](../../topology/coverpaths.jhp)은 이런 섬유들의 공간과
비트의 곱입니다. 두 비트가 같으면 기준점에서 두 섬유를 동일시하는 경로를
두 덮개를 동일시하는 경로로 유일하게 확장할 수 있습니다.

```jihoop check
import "@libmath/universe.jhp" *

theorem split : Equiv(DoubleCover, Prod(TwoElement, Bool)) { doubleCoverSpace }

theorem extend(F: DoubleCover, G: DoubleCover, h: Path(Bool, coverCode(F), coverCode(G)))
    -> Equiv(Path(DoubleCover, F, G), Path(Type, fst(F)(base), fst(G)(base))) {
    coverEvaluation(F, G, h)
}
```

여기서 `TwoElement`는 우주 안의 [Bool의 연결 성분](../../foundations/typecomponent.jhp)을
작은 동치를 써서 `Type1`에 나타낸 것입니다. [일반 분해 정리](../../topology/familysplit.jhp)는
표지된 타입족을 완전히 분류하는 값이 표지에 무관할 때마다 적용됩니다.

[섬유별 유니밸런스](../../foundations/homotopy.jhp)에 따라 덮개에서 시작하고
끝나는 루프는 [덮개 변환](../../topology/coverdeck.jhp)과 동치입니다.
자명한 덮개와 연결된 덮개 모두 변환을 두 개씩 갖습니다. 항등이 아닌 변환은
모든 점 위에서 두 장을 교환하며 두 번 적용하면 원래 원소로 돌아갑니다.

```jihoop check
import "@libmath/universe.jhp" *

theorem automorphisms(F: DoubleCover) -> GroupIso(Deck(F), Bool, deckGroup(F), fst(f2Add)) {
    deckIso(F)
}

theorem exchange(F: DoubleCover, x: Circle, z: fst(F)(x))
    -> Path(fst(F)(x), deckAction(F, deckSwap(F), x, z), z) -> Empty {
    deckSwapFree(F, x, z)
}
```

## 구면 위의 원다발

[구면 위의 표지된 타입족](../../topology/spherefamily.jhp)은 타입족 F와
F(`pole`)을 X와 동일시하는 경로로 이루어집니다. 구면을 생성하는 면에
F를 적용하면 타입들의 정사각형을 얻습니다. 여기에 호모토피 중심과의
동치를 적용하면 X의 각 점에 루프가 하나씩 대응합니다. 이 계산은 모든
우주에서 성립하며 X에 고차 경로가 있어도 됩니다.

[단면](../../topology/spheresections.jhp)은 X의 점 x와 그 점에 대응하는
루프의 축약을 고르는 것과 동치입니다. 면을 들어 올린 정사각형에서
한 변을 각 행을 따라 끝까지 밀면 정사각형 전체가 X에 놓입니다.
마지막 정사각형의 두 축을 바꾸면 축약이 됩니다. 이 동치는 어떤 축약을
골랐는지까지 보존합니다.

```jihoop check
import "@libmath/universe.jhp" *

theorem read(X: Type1) -> Equiv(SphereFamily(X), HomotopyCenter(X)) { sphereFamilies(X) }

theorem sections(X: Type, F: SphereFamily(X))
    -> Equiv((z: Sphere) -> fst(F)(z), Sigma(x: X, Path(Path(X, x, x), fst(sphereFamilies(X))(F, x), refl(x)))) {
    sphereFixedPoints(X, F)
}
```

[표지된 원다발](../../topology/circlebundle.jhp)은 `base`에서 읽은 감김수로
분류됩니다. 감김수가 같은 두 다발은 표지를 보존하는 경로로 이어집니다.
호프 다발의 분류값은 1입니다. 이를 차수 n인 구면 사상을 따라 당기면
분류값이 n인 대표를 얻습니다. 일반적으로 [점을 보존하는 사상을 따라
당기면](../../topology/pointedaction.jhp) 분류값에 그 사상의 차수가 곱해집니다.
사상이 `pole`을 보존한다는 증명이 상수 경로가 아니어도 성립합니다.

```jihoop check
import "@libmath/universe.jhp" *

theorem classes : Equiv(CircleBundle, Int) { circleBundles }

theorem pull(F: CircleBundle, g: PointedMap(Sphere, pole, Sphere, pole))
    -> Path(Int, circleBundleClass(pullSphereFamily(Circle, F, g)),
        mulInt(circleBundleClass(F), sphereMapDegree(fst(g)))) {
    circleBundlePull(F, g)
}

theorem opposite : Path(Int, circleBundleClass(circleBundle(Below(zero))), Below(zero)) {
    circleBundleBeta(Below(zero))
}
```

단면 공간은 원과 ‘분류값이 0이다’라는 명제의 곱에 동치입니다.
따라서 단면 하나만으로 다발이 자명함을 보일 수 있고, 양의 생성원인
호프 다발에는 단면이 존재하지 않습니다.

```jihoop check
import "@libmath/universe.jhp" *

theorem trivial(F: CircleBundle, f: (z: Sphere) -> fst(F)(z)) -> Path(CircleBundle, F, productBundle) {
    trivializeCircleBundle(F, f)
}

theorem obstruct(s: (z: Sphere) -> Hopf(z)) -> Empty {
    intOneNotZero(concat(sym(hopfBundleClass), intZero, circleSectionZero(hopfBundle, s)))
}
```

표지된 원다발을 붙이는 연산은 아벨 군을 이룹니다.
[정수 코호몰로지와의 비교](delooping.md#원다발과-정수-코호몰로지류)는
호프 다발을 H²(S², ℤ)의 양의 생성원으로 보냅니다.

## 표지 바꾸기

[극점의 섬유에 준 표지를 바꾸면](../../topology/familychange.jhp) 각 궤도는
섬유 사이의 경로를 따라 운반됩니다. 원다발에서는 회전이 정수 분류값을
보존하고 [반사](../../topology/bundlemark.jhp)는 부호를 뒤집습니다.
두 경우 모두 바탕이 되는 타입족은 그대로입니다.

```jihoop check
import "@libmath/universe.jhp" *

theorem reflection : Path(Int, circleBundleClass(changeSphereMark(ua(circleReflection), hopfBundle)), Below(zero)) {
    concat(reverseCircleBundle(hopfBundle), Below(zero), path i => negInt(hopfBundleClass(i)))
}
```

[표지가 없는 원다발](../../topology/ordinarybundle.jhp)은
[표지의 존재만](../../topology/unmarked.jhp) 기억합니다.
이 다발의 분류값은 표지를 주고 계산한 정수의 절댓값입니다.
자연수 분류값이 같으면 두 다발 사이에 경로가 단순히 존재합니다.
집합에 값을 갖는 모든 불변량은 이 자연수를 통해 유일하게 분해됩니다.
대상 집합이 더 높은 우주에 있어도 성립합니다. 다발에 단면이 존재할
필요충분조건은 이 값이 0인 것입니다.

```jihoop check
import "@libmath/universe.jhp" *

theorem compare(F: UnmarkedCircleBundle, G: UnmarkedCircleBundle)
    -> Equiv(Path(Nat, bundleMagnitude(F), bundleMagnitude(G)), Mere(Path(UnmarkedCircleBundle, F, G))) {
    sameUnmarkedBundle(F, G)
}

theorem classify(B: Type1, s: IsSet(B)) -> Equiv(Nat -> B, UnmarkedCircleBundle -> B) {
    unmarkedBundleUniversal.{1}[B](s)
}
```

이제 임의의 구면 사상을 따라 다발을 당길 수 있습니다. 다발과 사상의
부호는 각각 사라집니다. 예를 들어 분류값이 −2인 다발을 차수 −2인
사상을 따라 당기면 표지를 잊은 뒤의 분류값은 4입니다.

```jihoop check
import "@libmath/universe.jhp" *

theorem multiply(F: UnmarkedCircleBundle, g: Sphere -> Sphere)
    -> Path(Nat, bundleMagnitude(pullUnmarkedBundle(F, g)), timesNat(bundleMagnitude(F), absInt(sphereMapDegree(g)))) {
    bundleMagnitudePull(F, g)
}
```

## 다발의 경로와 자기동치

두 다발에 모두 표지가 주어졌을 때,
[표지를 잊은 뒤의 전체 경로 공간](../../topology/bundlepaths.jhp)은
두 좌표로 표현됩니다. 첫째는 원 위의 점이고 둘째는
[한 정수 분류값을 다른 값으로 보내는 부호](../../algebra/intsigns.jhp)입니다.
특히 두 표지가 모두 주어지면 `alignCircleBundles`는 절댓값이 같다는
증명에서 실제 경로를 만듭니다.

```jihoop check
import "@libmath/universe.jhp" *

theorem coordinates(F: CircleBundle, G: CircleBundle)
    -> Equiv(Path(UnmarkedCircleBundle, forgetBundleMark(F), forgetBundleMark(G)),
        Prod(Circle, IntSigns(circleBundleClass(F), circleBundleClass(G)))) {
    circleBundlePaths(F, G)
}
```

[경로를 들어 올리는 동치](../../foundations/totalspace.jhp)로 마지막 표지를
고정한 채 처음 표지를 바꿀 수 있습니다. 이때 필요한
[표지 변경](../../topology/familypaths.jhp)은 타입의 루프입니다.
두 좌표는 각각 `bundlePathPosition`과 `bundlePathSign`으로 계산합니다.

분류값이 0이 아닌 다발의 자기동치는 방향을 보존해야 합니다.
분류값이 0이면 두 부호가 모두 가능합니다. 따라서 구면 위에서
호프 다발의 자기동치 공간은 원 하나이고 곱 다발의 자기동치 공간은
원 두 개입니다.

```jihoop check
import "@libmath/universe.jhp" *

def H : UnmarkedCircleBundle { forgetBundleMark(hopfBundle) }
def P : UnmarkedCircleBundle { forgetBundleMark(productBundle) }

theorem hopfAut : Equiv(Path(UnmarkedCircleBundle, H, H), Circle) {
    nonzeroBundleLoops(hopfBundle, fn p => intOneNotZero(concat(sym(hopfBundleClass), intZero, p)))
}

theorem productAut : Equiv(Path(UnmarkedCircleBundle, P, P), Prod(Circle, Bool)) {
    zeroBundleLoops(productBundle, productBundleClass)
}
```

## 타입족의 고차 경로

(X, a)에서 (Y, g(a))로 가는 점을 보존하는 사상들이 집합을 이룬다고
합시다. 그러면 f에서 g로 가는 임의의 두 호모토피 사이의 경로 공간에서
[a에 대입하는 연산](../../topology/evaluation.jhp)은 동치입니다.
역방향에서는 먼저 두 호모토피를 점을 보존하는 사상의 공간으로 들어 올립니다.
표지를 고정하면 집합 조건에 의해 추가로 필요한 일관성의 증명은 유일합니다.

```jihoop check
import "@libmath/universe.jhp" *

theorem squares(X: Type, Y: Type1, a: X, f: X -> Y, s: IsSet(PointedMap.{0, 1}(X, a, Y, f(a))))
    -> Equiv(DoubleLoop(X -> Y, f), DoubleLoop(Y, f(a))) {
    evaluationSquares.{0, 1}[X, Y](a, f, s)
}
```

구면 위에서 섬유가 1-타입인 표지 없는 타입족을 생각해 봅시다.
이때는 중심의 계산으로부터 집합 조건이 따라옵니다.
[타입족들의 정사각형](../../topology/familyhigher.jhp)에 극점을 대입하면
타입들의 정사각형이 됩니다. 이 연산은 2차 호모토피 군을 실제 극점 섬유의
호모토피 중심과 동일시합니다. 3차 이상의 루프 공간은 모두 축약 가능합니다.

따라서 [원다발](../../topology/bundlehigher.jhp)의 모든 연결 성분에서
2차 호모토피 군은 ℤ입니다. 표지를 정하면 부호가 결정됩니다.
정사각형에 대응하는 정수는 그 정사각형에 극점을 대입하여 만든 타입족의
분류값입니다. 표지를 반사하면 이 정수의 부호가 바뀝니다.

```jihoop check
import "@libmath/universe.jhp" *

theorem second(F: CircleBundle)
    -> GroupIso(DoubleLoop(UnmarkedCircleBundle, forgetBundleMark(F)), Int, bundlePi2(forgetBundleMark(F)), integerGroup) {
    bundlePi2Iso(F)
}

theorem read(F: UnmarkedCircleBundle, p: Path(Type, fst(F)(pole), Circle), q: DoubleLoop(UnmarkedCircleBundle, F))
    -> Path(Int, fst(fst(bundlePi2At(F, p)))(q), circleBundleClass(bundleAtPole(F, p, q))) {
    refl
}
```
