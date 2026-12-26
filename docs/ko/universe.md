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
