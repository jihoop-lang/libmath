# 라이브러리 레퍼런스

`/`를 눌러 `yonedaBeta`와 같은 선언을 검색하세요. 모듈을 열면 가져오는 파일과
공개 이름, 각 선언의 소스 위치를 볼 수 있습니다. `pub`이 붙은 가져오기는 그 이름을
다른 파일에도 공개합니다.

## 모듈 선택하기

[mod.jhp](../../mod.jhp)는 라이브러리의 진입점입니다. [주제별 안내](math.md#모듈-찾기)에서
하나를 고르거나 필요한 파일만 직접 가져오세요. 예를 들어 [자연수](../../data/nat.jhp)에서
`zero`와 `suc`를 가져와 한 번씩 적용합니다.

```jihoop check
import "@libmath/data/nat.jhp" { Nat, zero, suc }

def one : Nat { suc(zero) }
theorem successor : Path(Nat, one, suc(zero)) { refl }
```

[jihoop 커널 문법](https://jihoop-lang.github.io/jihoop/docs/ko/kernel/)에서
`def`, `theorem`과 `Path`를 함께 읽는 방법을 익힐 수 있습니다.

## 증명 찾기

주제별로 필요한 모듈은 [수학 라이브러리](math.md)에서 찾을 수 있습니다.
특정 보조정리를 찾으려면 `yonedaBeta`처럼 정확한 이름으로 검색하세요.
대괄호 안의 매개변수는 컴파일러가 추론할 수 있습니다.
`.{o, h}` 같은 접미사는 [우주 수준](https://jihoop-lang.github.io/jihoop/docs/ko/cubical/#우주-매개변수)을 도입합니다.
`opaque`로 선언한 본문은 검사를 거치며 변환 검사 중에는 펼쳐지지 않습니다.
