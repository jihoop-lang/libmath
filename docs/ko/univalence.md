# 유니밸런스 증명

[커널 문법](https://jihoop-lang.github.io/jihoop/docs/ko/cubical/)에서 배운 붙이기와 운반을 실제 증명에 적용합니다.

```jihoop check
import "@libmath/foundations/cubical.jhp" { concatTypes, equiv, ua }
import "@libmath/foundations/univalence.jhp" { typePathExt }

def neg(x: Bool) -> Bool { !x }

theorem twice(x: Bool) -> Path(Bool, neg(neg(x)), x) {
    if x { refl } else { refl }
}

def flip : Equiv(Bool, Bool) { equiv(neg, neg, twice, twice) }

def toggle(x: Bool) -> Bool { transport(ua(flip), x) }

theorem computes : Path(Bool, toggle(true), false) { refl }

def flippedTwice : Path(Type, Bool, Bool) { concatTypes(ua(flip), Bool, ua(flip)) }

theorem orderTwo : Path(Path(Type, Bool, Bool), flippedTwice, refl(Bool)) {
    typePathExt(flippedTwice, refl(Bool), twice)
}
```

`computes`에서 `false`를 `true`로 바꿔 보세요. `refl`을 검사하기 전에 두 끝점을
계산하므로 컴파일러가 `false != true`를 보고합니다. `neg`를 상수 함수로 바꿔도
실패하는데 이번에는 `twice`의 증명에서 실패합니다. 컴파일러는 쓰이지 않는 선언도
포함해 모든 논리 선언을 검사합니다.

뒤집기 경로는 상수 경로와 다릅니다. 두 경로를 따라 `true`를 운반하면 다른 답을
얻습니다. `orderTwo`는 뒤집기를 두 번 하면 상수 경로가 된다는 것을 경로 사이의
경로로 증명합니다. `typePathExt`를 사용해 이 문제를 모든 입력에서 두 운반이
일치한다는 증명 `twice`로 환원합니다.

## 증명이 보장하는 것

`jihoop check foundations/univalence.jhp`를 실행하세요. 정리
`univalence`는 같은 우주의 임의의 두 타입에 적용됩니다.

```text
theorem univalence.{u}(A: Type.{u}, B: Type.{u}) -> Equiv(Path(Type.{u}, A, B), Equiv(A, B))
```

[증명](../../foundations/univalence.jhp)은 `pathToEquiv`를 순방향
사상으로, `ua`를 양쪽 역함수로 사용합니다. `uaRight`는 역함수의 증거가 명제를
이룸을 보여 점별 계산을 동치 전체 사이의 경로로 확장합니다. `uaEta`는 정사각형을
채워 반대 방향을 증명합니다. 이 논증은 컴파일러의 기본 합성 및 붙이기 규칙을
사용합니다. 미완성 증명을 허용하는 자리표시자, 공리 선언이나 임의의 경로를
자동으로 동일시하는 규칙은 없습니다.

### 논증의 독립 검증

[CheckUa.agda](../../tests/CheckUa.agda)는 두 역법칙과 불 값 예제를 손으로 옮긴
파일입니다. 두 역함수의 증거가 Agda의 `Glue`에 필요한 수축 가능한 올을 준다는 것을
증명합니다. 모듈은 `--safe`와 `--cubical`을 켜고 Agda 내장 모듈만 씁니다. 이
방법으로 수학적 내용을 jihoop과 별도로 검사합니다. 번역과 검사기 구현 자체는
검증되지 않았습니다.

이 선택적 검사는 Agda 2.8.0으로 시험했습니다. 생성한 Agda 파일을 `out/`에 두려면
프로젝트 최상위에서 실행하세요.

```sh
mkdir -p out/agda
cp tests/CheckUa.agda out/agda/
(cd out/agda && agda --no-libraries --ignore-interfaces CheckUa.agda)
```

## 우주 단계가 다른 타입 사이의 역함수

서로 다른 우주 단계의 타입 사이에도 동치가 있을 수 있습니다.
[섬유를 이용한 논증](../../foundations/reindex.jhp)은 정의역과 공역 사이의
경로를 만들지 않고도 역함수 자료가 명제임을 증명합니다.

```jihoop check
import "@libmath/foundations/equivalence.jhp" { BiInv, reflectBiInv }
import "@libmath/foundations/proposition.jhp" { IsProp }
import "@libmath/foundations/reindex.jhp" { isBiInvProp }

theorem unique(A: Type, B: Type1, f: A -> B) -> IsProp(BiInv(A, B, f)) {
    isBiInvProp.{0, 1}[A, B](f)
}

theorem cancel(A: Type1, B: Type, C: Type2, f: A -> B, e: Equiv(B, C),
    h: BiInv(A, C, fn x => fst(e)(f(x)))) -> BiInv(A, B, f) {
    reflectBiInv[A, B, C](f, e, h)
}
```

`equivFiberContr`는 한 점에서 끝나는 경로들의 싱글턴을 다시 색인하여
동치의 각 섬유를 수축합니다. 동치 f의 왼쪽 역함수와 오른쪽 역함수에
대한 증거는 각각 `precomposeEquiv`와 `postcomposeEquiv`의 항등함수 위
섬유입니다. 두 증거가 서로 다른 역함수를 사용해도 됩니다.
[reflectBiInv](../../foundations/equivalence.jhp)는 f 뒤에 합성한 동치를
소거할 때 각 증거를 따로 사용합니다.

`composeEquiv(e, d)`의 두 역함수는 각각 d의 해당 역함수와 e의 해당
역함수를 차례로 적용해 계산합니다. 역함수 법칙의 증명은 불투명하게
두어 함수 계산 중에 합성 정사각형까지 정규화하는 일을 피합니다.
[큐비컬 예제](../../tests/cubical.jhp)는 서로 다른 세 우주 단계에서
두 공식을 모두 검사합니다.

동치의 정방향 함수를 각 점에서 같은 값을 갖는 함수로 바꿀 때
[`homotopicEquiv`](../../foundations/homotopy.jhp)는 두 역함수를 그대로
유지합니다. 각 점에서의 경로를 기존 역함수 법칙과 이어서 새 법칙을 증명합니다.
덕분에 그 경로가 불투명해도 역함수를 계산할 수 있습니다.

```jihoop check
import "@libmath/foundations/homotopy.jhp" { homotopicEquiv }

theorem sameInverse.{u, v}[A: Type.{u}, B: Type.{v}](e: Equiv(A, B), f: A -> B,
    p: (x: A) -> Path(B, fst(e)(x), f(x)), y: B) -> {
    let d = homotopicEquiv[A, B](e, f, p)
    Path(A, fst(snd(snd(d)))(y), fst(snd(snd(e)))(y))
} { refl }
```

## 집합값 타입족 사이의 경로

`F, G : X -> Type`에서 모든 `G(x)`가 집합이라면
[familyPathSet](../../foundations/effective.jhp)은 `F`에서 `G`로 가는 경로들이
집합을 이룬다고 증명합니다. `X`나 `F`의 섬유에는 조건이 없습니다.
함수 외연성으로 각 섬유 사이의 경로 타입들의 의존곱을 얻습니다.
유니밸런스에 의해 각 경로는 원소에 대한 작용으로 결정되며, 집합으로
가는 함수들도 집합을 이룹니다.
타입족에 대한 명제가 모든 섬유의 집합성을 보장한다면
`familySubtypeGroupoid`에 의해 그 명제를 만족하는 타입족들이 그루포이드를
이룹니다. [표시 없는 원 덮개](circlemoduli.md)가 한 예입니다.

```jihoop check
import "@libmath/foundations.jhp" *

theorem intoBits(X: Type2, F: X -> Type)
    -> IsSet(Path(X -> Type, F, fn x => Bool)) {
    familyPathSet.{2, 0}[X](F, fn x => Bool, fn x => boolSet)
}
```

[원 위 유한 덮개](circleclassification.md#유한-덮개의-공간)에서는
시트에 번호를 매길 수 있다는 사실이 명제 절단으로만 주어져도 두 덮개
사이의 경로가 집합을 이룬다는 결론을 얻습니다.

## 구조 동일성

`Structured(S)`의 원소는 바탕 타입 `A`와 `S(A)`의 구조를 짝지은 것입니다.
동치 `structureIdentity(S, X, Y)`에 따르면 `X`에서 `Y`로 가는 경로는 두 가지
자료로 주어집니다. 바탕 타입 사이의 동치 `e`와 `i ↦ S(ua(e, i))` 위에서
첫 구조를 둘째 구조로 잇는 의존 경로를 고릅니다. 이 쌍의 타입은
`StructuredEquiv(S, X, Y)`입니다. 역함수 `structurePath`는 두 경로를
각 구간점에서 짝짓습니다.

`S(A) = A`로 두면 한 점을 지정할 수 있습니다. 부정 함수는 지정한 점
`false`를 `true`로 보냅니다. 이렇게 얻은 점이 지정된 타입 사이의 경로를
따라 다른 점을 운반해도 같은 부정 함수가 계산됩니다.

```jihoop check
import "@libmath/foundations/cubical.jhp" { uaLine }
import "@libmath/foundations/structure.jhp" *
import "@libmath/topology/sheets.jhp" { colorSwap }

def Point(A: Type) -> Type { A }
def off : Structured(Point) { (Bool, false) }
def on : Structured(Point) { (Bool, true) }
def swap : StructuredEquiv(Point, off, on) { (colorSwap, uaLine(colorSwap, false)) }

theorem swapsOther : Path(Bool, transport(path i => fst(structurePath(Point, off, on, swap, i)), true), false) {
    structurePathBeta(Point, off, on, swap, true)
}
```

[증명](../../foundations/structure.jhp)은 `sigmaPathData`로 쌍의 경로를 분해한 뒤
`reindexSigma`로 바탕 타입 사이의 경로를 동치로 바꿉니다. 바탕 타입과
구조가 서로 다른 우주에 있어도 되고, 구조에 고차 경로가 있어도 됩니다.
예를 들어 [원 테스트](../../tests/structure_identity.jhp)는 바탕 타입의 동치가
항등인 묶음의 루프에서 감김수 1을 복원합니다. `pathStructure`는 임의의
경로에서 두 성분을 모두 추출합니다. 모든 `S(A)`가 명제라면
`propertyIdentity`를 써서 바탕 타입 사이의 동치만으로 경로를 나타낼 수
있습니다.

## 유니밸런트 범주

임의의 범주 `C`에서 `idToIso(C, x, y, p)`는 `x`에서 `y`로 가는 대상의 경로
`p`를 따라 `x`의 항등사상을 운반합니다. `U : IsUnivalent(C)`는 모든 대상
쌍에서 이 사상이 동치임을 뜻합니다. `categoryUnivalence`는 그 동치를
돌려줍니다. 역함수 `isoToPath`에는 두 법칙 `isoToPathBeta`와
`isoToPathEta`가 따릅니다.

정방향 사상은 사상 타입에서의 운반으로 계산합니다. `idToIsoTransport`는
동형 전체가 항등동형을 운반한 결과와 같음을 보입니다. 역의 증명은
불투명하게 두어 큰 전층 범주를 검사할 때 두 삼각형 증명의 정규화를
생략할 수 있습니다.

예를 들어 정수 덧셈군의 각 원소를 역원으로 보내는 동형은 군의 루프를
줍니다. 이 루프를 따라 1을 운반하면 −1이 됩니다.

```jihoop check
import "@libmath/algebra/grouppath.jhp" { Groups }
import "@libmath/algebra/hom.jhp" { inversionIso }
import "@libmath/algebra/intgroup.jhp" { integerAbelian, integerGroup }
import "@libmath/category.jhp" { Iso, allGroups, allGroupsUnivalent, groupIsoAction, groupIsoToCat, isoToPath }
import "@libmath/data/integer.jhp" { Int, down, intZero, up }

def integers : Groups { (Int, integerGroup) }
def negate : Iso(allGroups, integers, integers) {
    groupIsoToCat(integers, integers, inversionIso(integerAbelian))
}
def sign : Path(Groups, integers, integers) {
    isoToPath(allGroups, allGroupsUnivalent, integers, integers, negate)
}
theorem signChange : Path(Int, transport(path i => fst(sign(i)), up(intZero)), down(intZero)) {
    groupIsoAction(integers, integers, negate, up(intZero))
}
```

`allSetsUnivalent.{u}`와 `allGroupsUnivalent.{u}`는 바탕 타입이 우주 `u`에
속하는 모든 집합의 범주와 모든 군의 범주에 각각 적용됩니다. 전자는 집합임을
나타내는 명제에 `propertyIdentity`를 적용하고, 후자는
[군의 유니밸런스](algebra.md#군-사이의-경로)를 씁니다. 두 경우 모두
`univalentBy`는 구체적인 동치가 반사 경로를 항등사상으로 보냄을 확인하여
표준 사상에 대한 결과를 증명합니다. 역함수의 계산 규칙은 각각
`setIsoAction`과 `groupIsoAction`입니다.

`objectPathSet`에 따르면 유니밸런트 범주의 두 대상 사이의 경로는 집합을
이룹니다. 두 경로가 유도하는 정방향 사상이 같으면 두 경로도 같습니다
(`objectPathExt`). 자기동형은 서로 다른 루프를 줄 수 있습니다.
[불리언 테스트](../../tests/univalent_categories.jhp)는 두 값을 맞바꾸는
루프가 반사 경로와 다름을 증명합니다. 또 같은 집합에 서로 다른 두 이름표를
붙이면 유니밸런스가 성립하지 않는 범주를 얻을 수 있음도 증명합니다.

`coreUnivalent`와 `oppositeUnivalent`는 유니밸런스를 보존합니다.
이를 [요네다 보조정리](yoneda.md#표현-가능-전층-사이의-동형)와 결합한
`yonedaObjectIso`는 대상 사이의 경로와 표현 가능 전층 사이의 자연동형이
동치임을 보입니다.

### 밑대상을 고정한 대상 사이의 경로

$b$ 위의 [슬라이스 범주](../../category/univalentslice.jhp)에서 대상은
사상 $f : X \to b$입니다. $f$를 $g : Y \to b$와 동형으로 연결하려면
동형 $d : X \cong Y$와 가환 삼각형 $g \circ d = f$를 주면 됩니다.
역동형의 삼각형은 소거 법칙으로 얻습니다. `sliceIsoEquiv`는 이 정보가
슬라이스 범주의 동형과 동치임을 증명합니다.

원래 범주가 유니밸런트 범주이면 `sliceUnivalent`로 이 동형을 $b$ 위의
대상 사이의 경로로 바꿀 수 있습니다. [술어 예제](../../tests/slice_univalence.jhp)는
같은 밑대상 `Bool` 위에서 항등 함수와 부정을 비교합니다. 정의역의 두 값을
바꾸면 `false`를 `true`로 운반하는 경로를 얻습니다. 정의역에서 항등
함수를 쓰면 삼각형이 가환하지 않습니다.
