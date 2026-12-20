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
