# 군, 환, 체

부호 있는 감김수는 원의 기본군 π₁(S¹)을 정수와 동일시합니다.

$$
\operatorname{wind} : \pi_1(S^1)\overset{\cong}{\longrightarrow}\mathbb Z
$$

감김수를 2로 나눈 나머지를 구하면 루프가 원을 홀수 번 도는지 알 수 있습니다. 두
연산은 모두 군 연산을 보존합니다. 저장소 최상위 디렉터리에서 증명을 검사하고
원소가 두 개인 체의 덧셈표와 곱셈표를 출력해 보세요.

```sh
jihoop check algebra.jhp
jihoop check topology/loopparity.jhp
jihoop run examples/orientation.jhp
jihoop run examples/f2.jhp
```

군, 환, 체와 몫 라이브러리는 [algebra.jhp](../../algebra.jhp)로
불러옵니다. [topology.jhp](../../topology.jhp)에는 일반적인 기본군과 원,
토러스, 구면 및 8자 공간에 대한 계산이 들어 있습니다. 일부만 필요하다면 각 모듈을
개별적으로 불러오세요.

정의에는 [큐비컬 영역](https://jihoop-lang.github.io/jihoop/docs/ko/cubical/)의 의존 쌍, 함수와 경로를 씁니다. 아래 각 예제는
별개의 파일입니다. 하나씩 `demo.jhp`로 저장하고 `jihoop check demo.jhp`를
실행하세요.

정규부분군에 의한 몫, G / ker f ≅ im f와 ℤ/2ℤ ≅ (𝔽₂, +) 예제는
[집합 절단과 몫](quotients.md)을 참고하세요. 부분군의 동등성과 덮개의 시트에
대한 ℤ/H의 작용은 [원 덮개와 ℤ의 부분군](circlesubgroups.md)을 참고하세요.
환 준동형, 아이디얼, 국소화와 환의
스펙트럼은 [대수기하학과 스킴](geometry.md)에서 다룹니다.

## 고정된 바탕 타입 위의 군

`Group(A)`는 임의의 [우주 수준](https://jihoop-lang.github.io/jihoop/docs/ko/cubical/#우주-매개변수)에 있는 타입 `A` 위의
연산과 증명을 묶습니다. 군 인자가 연산을 선택하므로 여러 구조가 같은 바탕 타입을
공유할 수 있습니다. 정수의 경우 `mul`은 덧셈이고 `inverse`는 부호 반전입니다.

```jihoop check
import "@libmath/algebra/group.jhp" { inverse, undoLeft }
import "@libmath/algebra/intgroup.jhp" { integerGroup, negInt }
import "@libmath/data/integer.jhp" { Above, Below, Int, addInt }
import "@libmath/data/nat.jhp" { suc, zero }

theorem undoShift(x: Int, y: Int) -> Path(Int, addInt(negInt(x), addInt(x, y)), y) {
    undoLeft(integerGroup, x, y)
}

theorem minusOne : Path(Int, inverse(integerGroup, Above(suc(zero))), Below(zero)) {
    refl
}
```

첫 번째 사영은 구조를 한 겹 벗깁니다. 예를 들어 `fst(integerAbelian)`은
`integerGroup`이고 `fst(integerGroup)`은 그 덧셈 모노이드입니다.
[group.jhp](../../algebra/group.jhp)는 생성자 `makeMonoid`와 `makeGroup`,
양쪽 소거 법칙을 제공합니다.

| 구조 | 이 단계에서 추가하는 데이터와 법칙 |
| --- | --- |
| `Semigroup(A)` | 이항 연산, `A`가 집합이라는 증명과 결합 법칙 |
| `Monoid(A)` | 항등원과 양쪽 항등 법칙 |
| `Group(A)` | 역원 함수와 양쪽 역원 법칙 |
| `AbelianGroup(A)` | 교환 법칙 |

[monoid.jhp](../../algebra/monoid.jhp)는 처음 두 단계와 사영 `monoidSet`,
`productAssoc`, `identityLeft`, `identityRight`를 제공합니다.
[sets.jhp](../../foundations/sets.jhp)는 `IsSet(A)`를 같은 끝점을 갖는
임의의 두 경로가 같다는 뜻으로 정의합니다.
[intset.jhp](../../data/intset.jhp)는 경로를 정규화해 부호 있는 정수가
집합임을 증명합니다. [intInd](../../data/integer.jhp)는 0에서 시작해
양방향으로 한 걸음씩 나아갑니다.
[intgroup.jhp](../../algebra/intgroup.jhp)는 덧셈이 두 방향의 걸음과
가환한다는 성질로 각 덧셈 사상이 평행이동임을 보여 결합 법칙을 증명합니다.

## 준동형과 동형

[GroupHom](../../algebra/grouphom.jhp)은 함수와 모든 입력 쌍에서 곱셈을
보존함을 증명하는 경로를 묶습니다. 이는
[PreservesOp](../../algebra/operation.jhp)의 한 예입니다. 합성과 역함수에
대한 증명은 환의 두 연산에도 적용됩니다. `homUnit`과 `homInverse`는 소거 법칙으로
나머지 두 법칙을 이끌어 냅니다. `GroupIso(A, B, G, H)`에는 양방향 준동형과 두 왕복
법칙이 들어 있습니다. [makeGroupIso](../../algebra/hom.jhp)는 순방향의
법칙과 두 왕복 법칙으로 역함수가 준동형이라는 법칙을 유도합니다.
`groupIsoOfEquiv`는 곱을 보존하는 동치를 군 동형으로 만듭니다.
[8자 공간의 덱 변환](deck.md#정수와-단어로-나타낸-이동)처럼 동치가 곱의
순서를 뒤집으면 `groupIsoOfAntiEquiv`가 도착군에서 역원을 취해
곱을 보존하는 동형을 만듭니다.

`zeroHom[A, B](G, H)`는 모든 원소를 `H`의 항등원으로 보냅니다.
[군의 지표](../../algebra/characters.jhp)와 [코체인](../../cohomology/cochain.jhp)
모듈은 같은 정의를 공개합니다. `A`와 `B`가 서로 다른 우주에 있어도 됩니다.

[groupCategory](../../category/groupcategory.jhp)와
[ringCategory](../../category/ringcategory.jhp)는 모두
[structuredCategory](../../category/structured.jhp)를 사용합니다.
입력으로 함수가 보존해야 하는 것, 보존한다는 사실이 명제인 이유, 항등사상과
합성에서 어떻게 동작하는지를 지정합니다.
[요네다 예제](yoneda.md#요네다-매장)에서는 이를 ℤ에서 𝔽₂의 덧셈군으로 가는 홀짝성
준동형에 적용합니다.

```jihoop check
import "@libmath/algebra/grouphom.jhp" { homInverse }
import "@libmath/algebra/hom.jhp" { GroupIso }
import "@libmath/algebra/intgroup.jhp" { integerGroup, negInt }
import "@libmath/data/integer.jhp" { Int, addInt }
import "@libmath/foundations/cubical.jhp" { concat, sym }
import "@libmath/topology/circle.jhp" { base }
import "@libmath/topology/pi1.jhp" { circlePi1, circlePi1Iso, turnsAdd }
import "@libmath/topology/winding.jhp" { Loops, turns, winding }

def windingIso : GroupIso(Loops, Int, circlePi1, integerGroup) { circlePi1Iso }

theorem reverseWinding(p: Loops) -> Path(Int, winding(sym(p)), negInt(winding(p))) {
    homInverse[Loops, Int](circlePi1, integerGroup, fst(windingIso), p)
}

theorem twoTurns(x: Int, y: Int)
    -> Path(Loops, turns(addInt(x, y)), concat(turns(x), base, turns(y))) {
    turnsAdd(x, y)
}
```

[loopgroup.jhp](../../topology/loopgroup.jhp)는 경로 잇기의 항등원,
역원과 결합 법칙을 증명합니다. 한 점의 루프 위에 직접 군을 만들려면 `loopGroup`에
루프 공간이 집합이라는 증명을 줘야 합니다.
[pi1.jhp](../../topology/pi1.jhp)는
[loopSpace](../../topology/winding.jhp)를 따라 `intSet`을 역방향으로
운반해 원에서의 증명을 얻습니다. 이 방법은 일반적인 집합 절단 없이도 동작합니다.
군 연산은 그대로 경로 잇기이며
[windingConcat](../../topology/winding.jhp)이 순방향의 준동형 법칙을
증명합니다.

## 정수 지수와 정수환의 보편 성질

군 G에 대해 `intPower(G, x, n)`은 항등원에서 시작해 양의 방향으로는 x를,
음의 방향으로는 x의 역원을 오른쪽에 곱합니다. 임의 우주에 속하는 군에서
계산할 수 있고 가환성은 필요하지 않습니다.
[ℤ의 보편 성질](../../algebra/intpower.jhp)은 ℤ에서 나가는 군 준동형을
1에서의 값과 동일시합니다.

```jihoop check
import "@libmath/algebra.jhp" *

theorem powers(A: Type1, G: Group(A)) -> Equiv(GroupHom(Int, A, integerGroup, G), A) {
    integerUniversal(G)
}

theorem signs : Path(Int, mulInt(Below(suc(zero)), Below(zero)), Above(suc(suc(zero)))) {
    refl
}
```

정수 덧셈군에서는 이 연산으로 부호가 있는 곱셈을 계산합니다.
[정수환](../../algebra/integerring.jhp)은 `mulInt`를 곱셈으로 사용합니다.
가환환 C로 가는 단위원 보존 준동형은 n을 `intCast(C, n)`으로 보냅니다.
이는 단위원을 n의 절댓값만큼 더하고 부호를 붙인 원소입니다.
`integerInitial`은 이 준동형의 존재성과 유일성을 함께 증명합니다.

```jihoop check
import "@libmath/algebra.jhp" *

theorem unique(A: Type1, C: CommRing(A)) -> IsContr(RingHom(Int, A, integerRing, C)) {
    integerInitial(C)
}

theorem modTwoProduct(m: Int, n: Int)
    -> Path(Bool, oddInt(mulInt(m, n)), and2(oddInt(m), oddInt(n))) {
    mapMul[Int, Bool](integerRing, f2CommRing, parityRingHom, m, n)
}
```

`intCastParity`는 [홀짝을 판정하는 사상](../../algebra/parity.jhp)이
`intCast(f2CommRing)`과 같음을 보입니다. 이로써
[2로 나눈 동치류](../../examples/modtwo.jhp)를 계산하는 알고리즘의
곱셈 보존 법칙을 얻습니다.

[정수 곱셈의 소거법칙](../../algebra/intdomain.jhp)은 0이 아닌 모든 인수에
적용됩니다. 절댓값은 곱을 자연수의 곱으로 보냅니다. 양수 두 개를
곱하면 양수이므로, `mulIntZero`는 0이 아닌 정수를 곱하는 사상의 핵이
자명함을 보입니다. 여기에 일반적인 [군의 보조정리](../../algebra/groupkernel.jhp)
`injectiveByKernel`을 적용하면 단사성을 얻습니다. `mulIntCriterion`은
양방향을 모두 증명하고 `decideMulIntInjective`는 주어진 인수에 대해
단사성을 직접 판정합니다.

```jihoop check
import "@libmath/algebra.jhp" *

theorem cancel(n: Int, h: Path(Int, n, intZero) -> Empty, x: Int, y: Int,
    p: Path(Int, mulInt(n, x), mulInt(n, y))) -> Path(Int, x, y) {
    mulIntInjective(n, h, x, y, p)
}

theorem negative : Path(Bool, verdict(decideMulIntInjective(Below(suc(zero)))), true) { refl }
theorem zeroFactor : Path(Bool, verdict(decideMulIntInjective(intZero)), false) { refl }
```

[부호 있는 정수의 나눗셈](quotients.md#부호-있는-정수의-나눗셈)에서도
곱의 절댓값을 이용해 두 몫이 일치함을 보입니다.

## 군 사이의 경로

`Groups.{u}`는 우주 `u`의 타입과 그 위의 군 구조를 쌍으로 묶습니다.
`Groups`는 수준 0을 씁니다. 라이브러리는 같은 수준의 임의의 두 쌍에 대해
[군의 유니밸런스](../../algebra/grouppath.jhp)를 증명합니다.
[군의 범주](univalence.md#유니밸런트-범주)에서는 이 구성으로 범주론적 동형을
경로로 바꿉니다.
순방향 사상 `pathIso`는 바탕 타입의 경로를 따라 원소를 운반합니다. 역함수
`groupPath`는 바탕 동치에 `ua`를 적용하고 준동형 법칙으로 운반된 곱셈을 주어진
곱셈과 동일시합니다. 항등원과 역원은 곱셈으로 정해지며 군의 법칙은 명제입니다.
이로써 `ua` 위에 구조들의 경로를 얻습니다.

```jihoop check
import "@libmath/algebra/group.jhp" { Group }
import "@libmath/algebra/grouppath.jhp" { Groups, groupUnivalence }
import "@libmath/algebra/hom.jhp" { GroupIso }
import "@libmath/data/integer.jhp" { Above, Below, Int }
import "@libmath/data/nat.jhp" { suc, zero }
import "@libmath/topology/pi1.jhp" { changeSign, circleGroupPath }
import "@libmath/topology/winding.jhp" { Loops, winding }

theorem groupPaths(A: Type, B: Type, G: Group(A), H: Group(B))
    -> Equiv(Path(Groups, (A, G), (B, H)), GroupIso(A, B, G, H)) {
    groupUnivalence[A, B](G, H)
}

theorem carryLoop(p: Loops)
    -> Path(Int, transport(path i => fst(circleGroupPath(i)), p), winding(p)) {
    refl
}

theorem flipOne : Path(Int, transport(path i => fst(changeSign(i)), Above(suc(zero))), Below(zero)) {
    refl
}
```

두 왕복 법칙은 서로 다른 사실을 사용합니다. `groupIsoEta`에서는 `ua`의 순방향과
역방향 계산 법칙에 의해 두 사상이 일치합니다. `groupEta`에서는 `uaEta`가 주어진
바탕 타입의 경로를 복원합니다. 고정된 바탕 타입 위의 군 구조는 이항 연산에 단사로
들어가므로 집합을 이룹니다. 따라서 주어진 바탕 타입의 경로 위에 구조들의 경로가
존재하면 유일합니다.

**모든** 군의 타입에는 자명하지 않은 루프가 있습니다.
[방향 예제](../../examples/orientation.jhp)에서 정수 덧셈군의 자기동형 `z` ↦
`-z`는 루프 `changeSign`을 줍니다. 이를 따라 1을 운반하면 −1입니다.
`signNontrivial`은 이 루프를 수축할 수 있다면 −1 = 1이 된다고 증명합니다. 원을
반대 방향으로 도는 것부터 시작하려면
`jihoop run examples/orientation.jhp -- reverse`를 실행하세요.

## 직접곱과 토러스의 기본군

[직접곱](../../algebra/product.jhp)은 비의존 쌍 타입 `Prod(A, B)`를
사용합니다. 연산, 역원과 그 법칙은 각 좌표에 작용합니다. `firstHom`과
`secondHom`은 각 인자로 사영합니다. 동치 `productUniversal`은 곱으로 가는 준동형을
두 사영과 합성한 쌍으로 보내며 역함수는 `pairHom`입니다.

[torusgroup.jhp](../../topology/torusgroup.jhp)는 다음을 증명합니다.

$$
\pi_1(T^2)\cong \pi_1(S^1)\times\pi_1(S^1)\cong\mathbb Z\times\mathbb Z.
$$

[토러스의 분해](../../topology/torus.jhp)를 따라 루프를 사영하고 각
원에서 부호 있는 회전 수를 셉니다. 반대 방향으로는 두 회전 수가 정하는 루프를
동시에 실행합니다. 두 왕복 법칙에 의해 두 정수는 경로를 무시하면 루프를 유일하게
정합니다. 루프 공간이 집합이라는 사실도 따라오므로 `loopGroup`을 직접 적용할 수
있습니다.

```jihoop check
import "@libmath/data/integer.jhp" { Above, Below }
import "@libmath/data/nat.jhp" { suc, zero }
import "@libmath/foundations/cubical.jhp" { concat, sym }
import "@libmath/topology/torus.jhp" { lat, lon, origin }
import "@libmath/topology/torusgroup.jhp" { Lattice, TorusLoops, sameWinding, torusGroupPath }

def route : TorusLoops { concat(concat(lon, origin, lon), origin, sym(lat)) }

theorem location : Path(Lattice, transport(path i => fst(torusGroupPath(i)), route),
    (Above(suc(suc(zero))), Below(zero))) { refl }

theorem commute : Path(TorusLoops, concat(lon, origin, lat), concat(lat, origin, lon)) {
    sameWinding(concat(lon, origin, lat), concat(lat, origin, lon), refl)
}
```

`jihoop run examples/torus.jhp`를 실행하면 이 경로에서는 `(2, -1)`을,
정사각형의 경계를 한 바퀴 돌면 `(0, 0)`을 얻습니다.
[CheckTorusGroup.agda](../../tests/CheckTorusGroup.agda)는 동형과 운반 계산을
독립적으로 검사합니다.

## 기점이 있는 임의의 타입의 기본군

작은 타입 A와 점 x에 대해
[fundamentalGroup](../../topology/fundamental.jhp)은
`Pi1(A, x) = SetTrunc(Path(A, x, x))`를 사용합니다. 원소는 루프의
호모토피류입니다. 곱셈은 대표원을 이어 붙이고 역원은 대표원을 뒤집습니다.
[집합 절단](quotients.md)으로 각 군 법칙이 명제가 되므로 루프에 고차 경로가 있어도
대표원에 대한 귀납법으로 충분합니다.

```jihoop check
import "@libmath/algebra/group.jhp" { mul }
import "@libmath/foundations/cubical.jhp" { concat }
import "@libmath/topology/fundamental.jhp" { Pi1, fundamentalGroup, loopClass }

theorem multiply(A: Type, x: A, p: Path(A, x, x), q: Path(A, x, x))
    -> Path(Pi1(A, x),
        mul(fundamentalGroup(A, x), loopClass(A, x, p), loopClass(A, x, q)),
        loopClass(A, x, concat(p, x, q))) { refl }
```

A에서 B로 가는 사상 f는 x와 f(x)에서 `pi1Hom(f, x)`를 유도합니다. `pi1Id`와
`pi1Compose`는 이 구성이 항등사상과 합성을 보존함을 보입니다. 루프 공간이 집합일
때 `forgetTruncation`은 앞서 본 `loopGroup`으로 가는 동형입니다.

[pi1Product](../../topology/pi1product.jhp)는 π₁(A × B) ≅ π₁(A) × π₁(B)를
증명합니다. 한쪽 방향은 두 유도 사영을 쓰고 다른 방향은 점별로 루프를 쌍으로
묶습니다. [torusproduct.jhp](../../topology/torusproduct.jhp)의
`torusProductAgreement`는 토러스를 분해한 뒤 이 정리를 적용하면 모든 동치류에서
앞과 같은 두 감김수를 얻는다고 증명합니다. 예를 들어 대각선으로 한 바퀴 돌면 두
방향으로 각각 한 번씩 감깁니다.

```jihoop check
import "@libmath/data/integer.jhp" { Above }
import "@libmath/data/nat.jhp" { suc, zero }
import "@libmath/topology/circle.jhp" { Circle, base, loop }
import "@libmath/topology/fundamental.jhp" { loopClass, pi1Map }
import "@libmath/topology/torus.jhp" { Torus, pairTorus }
import "@libmath/topology/torusgroup.jhp" { Lattice }
import "@libmath/topology/torusproduct.jhp" { pairedWinding }

def diagonal(x: Circle) -> Torus { pairTorus(x, x) }

theorem degrees : Path(Lattice,
    pairedWinding(pi1Map(diagonal, base, loopClass(Circle, base, loop))),
    (Above(suc(zero)), Above(suc(zero)))) { refl }
```

[2차원 구면](../../topology/sphere.jhp)에는 점 하나와 경계가 상수인
정사각형 하나가 있습니다. 극점에서 출발하는 경로를 집합 절단한 타입족에는 극점의
상수 경로로 주어지는 단면이 있습니다. 집합에 값을 갖는 귀납법으로 정사각형을
채웁니다. 경로 귀납법에 이어 동치류에 대한 귀납법을 적용하면 모든 동치류가 이
단면과 일치함을 보일 수 있습니다. 극점에서
[π₁(S²) ≅ 1](../../topology/spheregroup.jhp)을 얻습니다.

```jihoop check
import "@libmath/topology/fundamental.jhp" { Pi1, loopClass }
import "@libmath/topology/sphere.jhp" { Sphere, pole }
import "@libmath/topology/spheregroup.jhp" { sphereConnected }

theorem allClasses(t: Pi1(Sphere, pole))
    -> Path(Pi1(Sphere, pole), loopClass(Sphere, pole, refl), t) {
    snd(sphereConnected(pole))(t)
}
```

이 명제는 루프의 **동치류**에 관한 것입니다. S² 자체의 수축을 주지는 않습니다.
[CheckFundamental.agda](../../tests/CheckFundamental.agda)는 군의 구성, 유도 사상,
곱과 구면에 관한 논증을 독립적으로 검사합니다.

## 고차 호모토피군

[higher.jhp](../../topology/higher.jhp)의 `PiN(A, a, n)`은 루프 공간을 n번
취한 뒤 집합으로 절단합니다. 0차에서는 A의 연결 성분을, 1차에서는
`Pi1(A, a)`를, 2차에서는 `Pi2(A, a)`를 얻습니다. `homotopyGroup(A, a, n)`은
πₙ₊₁의 군 구조를 줍니다. πₙ₊₂에서는 `higherAbelian(A, a, n)`이 같은 곱에
대해 교환 법칙도 증명합니다.

```jihoop check
import "@libmath/algebra/group.jhp" { mul }
import "@libmath/data/nat.jhp" { Nat, suc }
import "@libmath/foundations/contractible.jhp" { IsContr }
import "@libmath/topology/circle.jhp" { Circle, base }
import "@libmath/topology/higher.jhp" *
import "@libmath/topology/pi1.jhp" { loopsSet }

theorem commute(A: Type, a: A, n: Nat, x: PiN(A, a, suc(suc(n))), y: PiN(A, a, suc(suc(n))))
    -> Path(PiN(A, a, suc(suc(n))), mul(homotopyGroup(A, a, suc(n)), x, y),
        mul(homotopyGroup(A, a, suc(n)), y, x)) {
    snd(higherAbelian(A, a, n))(x, y)
}

theorem higherCircle(n: Nat) -> IsContr(PiN(Circle, base, suc(suc(n)))) {
    higherContractible(Circle, base, loopsSet, n)
}
```

**에크만–힐튼** 증명은 임의의 우주 단계에서 절단하기 전의 이중 루프에
적용됩니다. 두 정사각형에서 각각 한 행을 골라 이어 붙이고, 두 행의
위치를 독립적으로 바꾸면 루프 공간 안에 정사각형이 생깁니다. 항등원
법칙으로 네 변을 정리하면 두 순서로 합성한 경로를 같은 대각선으로
변형할 수 있습니다. 루프 공간을 n번 취한 뒤 이 구성을 적용하면 2차
이상의 모든 차원에서 교환 법칙을 얻습니다.

함수 `f`는 πₙ 사이에 `piNMap(f, a, n)`을 유도합니다. 공역의 기점은
`f(a)`입니다. 양의 차원에서는 πₙ₊₁ 사이의 군 준동형 `piNHom(f, a, n)`을
쓸 수 있습니다. `piNId`와 `piNCompose`는 준동형 전체를 비교합니다.
예를 들어 `pi2Beta`는 정사각형 각 점에 `f`를 적용해 유도 사상을 계산합니다.
루프 공간이 집합이면 `higherContractible`로 π₂ 이상의 모든 군을 수축할 수
있습니다. [사용 예제](../../tests/higher.jhp)는 이를 원, 토러스, 8자 공간에
적용합니다.

## 구면의 이차 호모토피군

다음 차원의 군에서는 생성 정사각형을 검출할 수 있습니다.
[pi2.jhp](../../topology/pi2.jhp)의 `Pi2(A, a)`는 상수 루프를 기점으로 삼은
루프 공간의 기본군입니다. 원소는 경계를 고정한 정사각형의 동치류입니다.
구면에서는 [호프 타입족](hit.md#호프-타입족을-따라-정사각형-들어-올리기)이
각 정사각형에 정수 차수를 부여합니다. 이 사상으로 **π₂(S²) ≅ ℤ**를 얻습니다.

```jihoop check
import "@libmath/topology.jhp" *

theorem classify : GroupIso(Pi2(Sphere, pole), Int, spherePi2, integerGroup) {
    spherePi2Iso
}

theorem twiceAround : Path(Int, sphereDegree(concat(surface, refl(pole), surface)),
    Above(suc(suc(zero)))) {
    concat(degreeConcat(surface, surface), Above(suc(suc(zero))),
        path i => addInt(degreeSurface(i), degreeSurface(i)))
}

theorem sameClass(p: SphereSquares, q: SphereSquares, h: Path(Int, sphereDegree(p), sphereDegree(q)))
    -> Trunc(Path(SphereSquares, p, q)) { fst(sameDegree(p, q))(h) }
```

`boundarySuspended`는 원 위 루프를 현수한 뒤 경계 사상으로 원래 루프를
복원합니다. 반대 방향의 법칙을 증명하기 위해
[hopfcode.jhp](../../topology/hopfcode.jhp)는 구면 위 루프와 자오선을 잇는
경로들의 호모토피 동치류 집합을 구성합니다. 양쪽을 생성 정사각형을 따라 함께
옮겨도 이 집합은 보존됩니다. 두 기점에서는 양쪽이 같은 한 바퀴만큼 움직이고,
평행 이동으로 대각선상의 집합들을 서로 식별할 수 있습니다. 이 호환 조건은
명제이므로 연결성을 이용해 모든 쌍으로 확장합니다. 이제 상수 동치류를 각 행을
따라 운반하면 `suspendedBoundary`가 나옵니다.

`degreeReverse`는 첫째 축을 뒤집으면 차수의 부호가 바뀐다고 말합니다.
`sphereNormalForm`은 차수로부터 같은 동치류의 대표원을 복원합니다. 마지막 예제에
명제 절단이 등장하는 이유는 차수로 호모토피의 존재 여부를 알 수 있어도 특정
호모토피를 택할 수는 없기 때문입니다. [사용 예제](../../tests/pi2.jhp)는 군의
경로를 따라 운반한 결과가 차수로 계산된다는 사실도 검사합니다.

## 아벨군이 아닌 기본군

[8자 공간](eight.md)에는 한 점에서 만나는 루프 두 개가 있습니다. 기본군은 두
생성자 위의 [자유군](../../algebra/freegroup.jhp)입니다.
`eightUniversal`은 이 군에서 나가는 준동형을 목표 군의 임의의 원소 쌍과
동일시합니다. [토러스로 가는 사상](../../topology/abelianization.jhp)은
두 감김수를 기록하며 아벨군으로 가는 준동형에 대해 보편적입니다.

## 군을 기본군으로 실현하기

[표시 복합체](../../topology/presentation.jhp)는 임의의 작은 군 G의 곱셈표로
연결된 타입을 만듭니다. 점은 하나이고 원소마다 루프가 하나씩 있습니다.
두 원소 x, y에 대응하는 정사각형의 아랫변은 x, 오른쪽 변은 y, 윗변은
xy입니다. 왼쪽 변은 기점에 머뭅니다. 윗변을 아래로 밀면 `groupLoopMul`을
증명할 수 있습니다. 군 준동형에서 복합체 사이의 사상을 얻고,
`complexNatural`로 생성 루프의 동치류에 미치는 작용을 확인합니다.

```jihoop check
import "@libmath/classifying.jhp" *

theorem realize(A: Type, G: Group(A)) -> GroupIso(Pi1(GroupComplex(A, G), groupPoint(A, G)), A,
    fundamentalGroup(GroupComplex(A, G), groupPoint(A, G)), G) {
    complexPi1Iso(G)
}

theorem rightAction : Path(Word, transport(path i =>
    complexCover(freeGroup, groupLoop(Word, freeGroup, generatorB, i)), generatorA),
    mulWord(generatorA, generatorB)) { refl }
```

[덮개](../../topology/presentationcover.jhp)의 기점 위 섬유는 A입니다.
루프 y는 `rightTranslation(G, y)`로 작용하므로 x, y를 차례로 지나면
오른쪽에 xy를 곱하게 됩니다. 자유군 예제에서 두 곱셈 순서의 차이를
확인할 수 있습니다. 결합 법칙에 유니밸런스를 적용해 정사각형을 채웁니다.
`transportConcatTypes`는 바탕 타입 A가 아직 변수일 때도 우주 상자의
상수인 변을 따라 일어나는 운반을 처리합니다.

임의의 끝점 t에서 `complexFiber(G, t)`는 그 위의 섬유를 기점부터 t까지
경로의 **집합 절단**과 동일시합니다. Glue의 사영과 평행 이동의 두 역원
법칙을 사용해 각 생성 루프를 따라 복호화 함수를 확장합니다. 기점에서는
π₁ ≅ G를 얻습니다. `complexGroupPath`는 이에 대응하는 군 사이의 경로이고,
`complexGroupBeta`는 생성자에서의 운반을 계산합니다. 정사각형을 그대로
남겨 두었으므로 이 기본군 계산으로 고차 호모토피군까지 결정되지는 않습니다.

## 군의 분류 공간

[토서 구성](../../topology/torsor.jhp)으로 에일렌베르크–매클레인 공간
**K(G, 1)**을 얻습니다. G-토서는 군이 왼쪽에서 작용하는 집합 X입니다.
X에 원소가 존재하고 모든 x에서 궤도 사상 g ↦ g · x가 동치여야 합니다.
따라서 임의의 점을 선택하면 X를 G와 동일시할 수 있습니다. G가 자신에게
왼쪽 곱셈으로 작용하는 정규 작용이 기점을 줍니다.
[토서를 이용한 구성](https://link.springer.com/article/10.1007/s40062-023-00330-5)도
참고하세요.

```jihoop check
import "@libmath/classifying.jhp" *

theorem loops(A: Type, G: Group(A)) -> GroupIso(KLoops(G), A, kGroup(G), G) {
    kPi1Iso(G)
}

theorem higher(A: Type, G: Group(A), n: Nat)
    -> IsContr(fst(iteratedLoops(K1(A, G), kBase(G), suc(suc(n))))) {
    kHigher(G, n)
}

theorem opposite : Path(Int, kRead(integerGroup, kBase(integerGroup),
    sym(kLoop(integerGroup, Above(suc(zero))))), Below(zero)) { refl }
```

`kFrame(G, T, x)`는 x가 결정하는 정규 토서에서 T로의 경로입니다.
이 경로를 따라 항등원을 운반하면 x를 얻습니다. 역방향은 오른쪽에
항등원을 곱하는 경우에서 시작해 [경로 귀납법](hit.md#덮개에-공통으로-쓰는-논증)으로
증명합니다. 따라서 `kFiber`는 T로 가는 경로들을 T의 원소들과 동일시하고
`pointedTorsorsContr`는 점을 하나 고른 토서들의 전체 공간을 수축합니다.
`kConnected`로 정규 토서에서 증명한 명제를 모든 토서로 확장할 때에는
원소의 존재만 알면 됩니다.

`K1(A, G)`는 작은 집합 전체를 다루므로 `Type1`에 속합니다. `kPaths`에
의해 각 경로 공간은 집합입니다. 따라서 [루프 군](../../topology/delooping.jhp)이
곧 π₁이고 `kHigher`는 절단하기 전에도 2차 이상의 모든 반복 루프 공간을
수축합니다. G가 아벨군이 아니어도 성립합니다. 마지막으로 `classifyComplex`는
표시 복합체를 K(G, 1)로 보냅니다. 이 사상을 따라 바탕 집합을 당기면
각 점에서 정규 덮개를 얻는다는 사실을 `classifiedCover`로 증명합니다.

## 환과 체

[환](../../algebra/ring.jhp)은 같은 타입 위에 덧셈 아벨군과 곱셈
모노이드를 갖습니다. 양쪽 분배 법칙도 포함합니다. `makeCommRing`은 곱셈의 교환
법칙으로 왼쪽 분배 법칙에서 오른쪽 분배 법칙을 유도합니다. 어느 쪽에서 곱하든 덧셈
준동형이 되므로 앞선 결과로 곱셈이 0과 덧셈 역원을 보존함도 증명합니다.

[ringFromLaws](../../algebra/commlaws.jhp)는 연산, 집합이라는 증명, 결합
법칙, 교환 법칙, 왼쪽 항등원, 왼쪽 덧셈 역원과 왼쪽 분배 법칙으로 가환환을
만듭니다. [단면](../../geometry/sectionring.jhp)에서는 나머지 법칙을
유도해 `ringFromEvidence`에 전달합니다.
[국소화](../../algebra/localization.jhp)에는 이미 법칙이 모두 있으므로
`ringFromEvidence`를 직접 씁니다. [RingHom](../../algebra/ringhom.jhp)의
두 바탕 타입은 서로 다른 우주에 있어도 됩니다. 덧셈 부분이 `GroupHom`이므로
`homUnit`과 `homInverse`에서 `mapZero`와 `mapNeg`가 따라옵니다.

[체](../../algebra/field.jhp)는 1과 0이 다르다는 증명과 0이 아닌 각
원소의 역수에 대한 증거를 추가합니다. `Nonzero(R, x)`는 `x`에서 0으로 가는 경로를
받아 빈 타입의 원소를 만듭니다. `fieldUnits(F)`는 0이 아닌 원소의 부분 타입이
곱셈에 대해 아벨군임을 증명합니다.

```jihoop check
import "@libmath/algebra/f2.jhp" { F2, characteristicTwo, trueNonzero }
import "@libmath/algebra/field.jhp" { fieldRing, reciprocal }
import "@libmath/algebra/ring.jhp" { plus }

theorem oneOverOne : Path(Bool, reciprocal(F2, true, trueNonzero), true) { refl }

theorem double(x: Bool) -> Path(Bool, plus(fieldRing(F2), x, x), false) {
    characteristicTwo(x)
}
```

[𝔽₂](../../algebra/f2.jhp)에서 0은 `false`, 1은 `true`이며 덧셈은 XOR,
곱셈은 AND입니다. `oneOverOne`에서 `true` 대신 `false`를 전달하면 `trueNonzero`가
다른 명제를 증명하므로 실패합니다.

## 식을 정규화해 항등식 증명하기

[`ringProof`](../../algebra/reflection.jhp)는 임의의 가환환에서
$(a+b)(a-b)=a^2-b^2$ 같은 항등식을 증명합니다. 양변의 식과 변수의
번호를 값에 대응시키는 함수를 넘기면 됩니다. `valueCons(a, fn _ => b)`는
0번 변수에 $a$를, 이후의 모든 변수에 $b$를 배정합니다. 마지막 `refl`은
두 식에서 계산한 리스트 사이의 경로를 검사합니다. 결론은 원래 환의
원소 사이의 경로입니다.

```jihoop check
import "@libmath/algebra/reflection.jhp" *
import "@libmath/algebra/ring.jhp" { CommRing, plus, ringNeg, ringOne, times }
import "@libmath/data/nat.jhp" { suc, zero }

def x : RingExpr { rVar(zero) }
def y : RingExpr { rVar(suc(zero)) }
def z : RingExpr { rVar(suc(suc(zero))) }

theorem difference[A: Type](C: CommRing(A), a: A, b: A) ->
    Path(A, times(fst(C), plus(fst(C), a, b), plus(fst(C), a, ringNeg(fst(C), b))),
        plus(fst(C), times(fst(C), a, a), ringNeg(fst(C), times(fst(C), b, b)))) {
    ringProof(C, valueCons(a, fn _ => b), rMul(rAdd(x, y), rSub(x, y)),
        rSub(rMul(x, x), rMul(y, y)), refl)
}

theorem sameInverse[A: Type](C: CommRing(A), a: A, b: A, c: A,
    p: Path(A, times(fst(C), a, b), ringOne(fst(C))),
    q: Path(A, times(fst(C), b, c), ringOne(fst(C)))) -> Path(A, a, c) {
    let v = valueCons(a, valueCons(b, fn _ => c))
    let equations = rJoin(rScale(z, rMul(x, y), rOne), rScale(rNeg(x), rMul(y, z), rOne))
    ringProofUsing(C, v, x, z, equations, (p, q), refl)
}
```

두 번째 증명은 가정 $ab=1$과 $bc=1$을 씁니다. `rScale`에 각 식에
곱할 인수와 식의 양변을 지정합니다. `rJoin`은 증명 쌍 `(p, q)`와 같은
순서로 식을 묶습니다. 이 예에서 `ringProofUsing`은
$a-c=c(ab-1)-a(bc-1)$을 검사한 뒤 두 증명으로 오른쪽 항들을 소거합니다.

[식의 전개](../../algebra/ringnormal.jhp)는 각 식을 양의 부분과 음의 부분이라는
두 합의 차로 나타냅니다. 단항식에서는 변수 번호를 내림차순으로
정렬합니다. 단항 자연수 표현이 긴 번호가 리스트 앞쪽에 오므로
[변수가 많은 곱](../../tests/ring_wide.jhp)에서도 항이 덜 중첩됩니다.
같은 번호가 반복된 횟수가 지수이고 같은 단항식이 반복된 횟수가 계수입니다.
$P-N=Q-M$을 보이기 위해 `RingCertificate`는 $P+M$과 $Q+N$에 해당하는
리스트를 비교합니다. `ringEvalBalance`는 전개의 각 단계가 환 법칙을
따름을 증명합니다. 원소의 동등성을 판정할 필요가 없고 계수를 저장하는
비트 수에도 제한이 없습니다.

상수와 자연수 거듭제곱에는 `rZero`, `rOne`, `rPow(e, n)`을 씁니다.
합 여러 개를 곱한 식을 전개하면 항의 수가 지수적으로 늘 수 있습니다.
표수가 2인 환에서의 $x+x=0$처럼 특정 환에서만 성립하는 식은 가정으로
주어야 합니다. [검사 예제](../../tests/ring_reflection.jhp)에는 더 높은
우주, 식의 대입과 환 준동형도 나옵니다.
[이차곡면 예제](affine.md#이차곡면을-보존하는-전단-변환)에서는
이 증서로 스킴의 자기동형을 구성합니다.

### 컴파일러로 증서 구성하기

`ring C`를 지원하는 Jihoop에서 위 예제에
`import "@libmath/algebra/ringsolver.jhp" { ringSolver }`를 추가하세요.
`difference`의 본문은 `by { ring C }`로 바꿀 수 있습니다.
[어댑터](../../algebra/ringsolver.jhp)를 통해 컴파일러는 `C`의 연산을
인식하고 나머지 식에 인덱스를 부여한 뒤 `ringProof`를 적용합니다.
커널은 이렇게 얻은 경로의 두 끝점이 원래 목표와 일치하는지 검사합니다.

`sameInverse`의 본문에는
`by { ring C using [(c, p), (ringNeg(fst(C), a), q)] }`를 씁니다.
계수 $c$와 $-a$는 항등식 $a-c=c(ab-1)-a(bc-1)$에 해당합니다.
가정만 쓰면 계수는 1입니다. 어댑터는 실제 증명 항에
`ringProofUsing`을 적용합니다. 모듈을 `S`라는 이름으로 가져왔다면
`ring C via S`로 선택합니다.

[전술 예제](../../tests/ring_tactic.jhp)에는 `ring shearRing(K)`로
이차곡면의 불변성을 증명하는 경우도 있습니다. 저장소에서
`JIHOOP=/path/to/jihoop jbuild test ring-tactic`으로 검사하세요.
저장소에 고정된 컴파일러는 이 구문이 도입되기 전 버전이며 어댑터와
위의 명시적 증명을 검사합니다.

## 가환환 사이의 경로

`RingObject.{u}`는 우주 `u`의 바탕 타입과 곱셈 항등원이 있는 가환환 구조를
묶습니다. [환의 유니밸런스](../../algebra/ringpath.jhp)는 이 대상 사이의 경로와
역이 있는 환 준동형 사이의 동치를 줍니다. `pathRingEquiv`는 원소를 운반하고
덧셈, 곱셈, 1의 보존을 증명합니다. 반대 방향의 `ringPath`는 바탕 타입에
`ua`를 적용합니다. `ringExt`는 두 이항 연산이 0과 1, 덧셈 역원을 비롯한
전체 구조를 결정함을 증명합니다.

$R=\mathbf{F}_2 \times \mathbf{F}_2$의 루프는 정확히 두 개입니다.
자기동형은 0과 1을 고정하므로 $(1,0)$의 상은 나머지 두 원소 중 하나입니다.
이 선택으로 $(0,1)$의 상도 정해집니다. $(0,1)=(1,0)+(1,1)$이기 때문입니다.
[분류 정리](../../algebra/f2automorphisms.jhp)는 항등에 `false`를, 두 인수를
바꾸는 동형에 `true`를 대응시킵니다.

```jihoop check
import "@libmath/algebra/f2automorphisms.jhp" { twoRingLoops }
import "@libmath/algebra/f2pair.jhp" { F2Pair, idempotent, twoRingObject }
import "@libmath/algebra/ring.jhp" { RingObject }

def Loop : Type1 { Path(RingObject, twoRingObject, twoRingObject) }
def image(p: Loop) -> F2Pair { transport(path i => fst(p(i)), idempotent(false)) }

theorem fixed : Path(F2Pair, image(fst(twoRingLoops)(false)), (true, false)) { refl }
theorem swapped : Path(F2Pair, image(fst(twoRingLoops)(true)), (false, true)) { refl }

theorem classify(p: Loop) -> Path(Loop, fst(twoRingLoops)(snd(image(p))), p) {
    snd(snd(snd(twoRingLoops)))(p)
}
```

`ringCategoryUnivalent`에 따르면 [환의 범주](../../category/univalentrings.jhp)는
유니밸런트 범주입니다. `ringIsoComparison`은 각 원소에서 주어진 두 역법칙을
환 준동형 전체의 경로로 바꿉니다. `ringIsoAction`은 이렇게 얻은 범주론적
경로를 따라 원소가 어떻게 운반되는지 계산합니다.

## 가환대수의 텐서곱

환 준동형 $R\to A$와 $R\to B$에 대해 [AlgebraTensor](../../algebra/tensorring.jhp)는
$A$의 바탕 $R$-모듈을 $B$로 스칼라 확장한 것입니다.
[선형 사상들의 모듈](../../algebra/hommodule.jhp)을 사용해
[곱셈을 양쪽 변수에서 확장](../../algebra/extendbilinear.jhp)합니다.
생성원에서는 $(1\otimes a)(1\otimes a')=1\otimes(aa')$가 직접 계산됩니다.
쌍선형성에 따라 모듈 전체의 곱셈이 결정됩니다.

환과 두 구조 사상은 `tensorRing`, `tensorLeft`, `tensorRight`로 얻습니다.
스칼라 사상에서 $b$의 상은 $b\otimes 1$로 계산됩니다. 한 증명에서
세 성분이 모두 필요하면 [테스트](../../tests/tensorring.jhp)의 `pureProduct`처럼
`algebraTensor[R, A, B](K, C, D, h, k)`를 한 번만 바인딩하세요.
`tensorPushout`의 [보편 성질](../../algebra/generatedpushout.jhp)은 임의의
다른 가환 사각형으로 가는 사상과 두 삼각형의 가환성, 사상의 유일성을 줍니다.
보편 성질만 사용하는 증명에는 `ringTensors`가 고정된 밑환 위의
[모든 텐서곱](../../algebra/pushout.jhp)을 제공합니다. 선택 공리는 필요하지 않습니다.

[예제](../../tests/tensorring.jhp)에서는
$\operatorname{Spec}(\mathbf F_2\times\mathbf F_2)$의 서로 다른 두 점의
섬유곱이 영환을 좌표환으로 가짐을 확인합니다.
`jbuild test imports/tensorring`으로 검사하세요.

## 루프에서 비트로

[parity.jhp](../../algebra/parity.jhp)는 정수에서 𝔽₂의 덧셈군으로 가는
준동형 `parityHom`을 정의합니다.
[loopparity.jhp](../../topology/loopparity.jhp)는 이를 감김수와
합성합니다. 두 번째 사영에 든 증명은 반사성으로 계산되는 닫힌 루프 항은 물론
변수가 남은 열린 항에도 적용됩니다.

```jihoop check
import "@libmath/algebra/f2.jhp" { xor2 }
import "@libmath/foundations/cubical.jhp" { concat, sym }
import "@libmath/topology/circle.jhp" { base, loop }
import "@libmath/topology/loopparity.jhp" { loopParity }
import "@libmath/topology/winding.jhp" { Loops }

def oddTurns(p: Loops) -> Bool { fst(loopParity)(p) }

theorem oddAppend(p: Loops, q: Loops)
    -> Path(Bool, oddTurns(concat(p, base, q)), xor2(oddTurns(p), oddTurns(q))) {
    snd(loopParity)(p, q)
}

theorem onceBack : Path(Bool, oddTurns(sym(loop)), true) { refl }
theorem twiceAround : Path(Bool, oddTurns(concat(loop, base, loop)), false) { refl }
```

[tests/algebra.jhp](../../tests/algebra.jhp)는 이 계산을 런타임에서 호출할 수 있는
불 함수로 감쌉니다. 결과는 `jihoop emit-core tests/algebra.jhp`로 확인하세요.

## 독립 검증

[CheckAlgebra.agda](../../tests/CheckAlgebra.agda)는 원의 군 동형과 두 원소로 된
체를 옮긴 파일입니다. [CheckGroupPath.agda](../../tests/CheckGroupPath.agda)는 이
파일을 불러와 군의 유니밸런스의 두 왕복 법칙과 상수가 아닌 부호 반전 루프를
검사합니다. Cubical Agda 2.8.0으로
[`jbuild test agda`](tests.md#독립적인-수학-검증)를 실행하세요.

손으로 옮긴 번역으로 수학적 논증을 검사합니다. jihoop 검사기와 정규화 규칙은
여전히 신뢰해야 하는 구현에 속합니다.
