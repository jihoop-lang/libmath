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
항등인 묶음의 루프에서 감김수 1을 복원합니다. 모든 `S(A)`가 명제라면
`propertyIdentity`를 써서 바탕 타입 사이의 동치만으로 경로를 나타낼 수
있습니다.
