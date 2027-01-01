# Jihoop Lambda로 libmath 사용하기

[English](LAMBDA.md) · [기본 모듈](mod.jhl) · [증명 파일](tests/) · [실행 예제](examples/)

`lambda` 브랜치에는 순수 함수형 Jihoop Lambda로 작성한 라이브러리 모듈
1,646개, 증명 파일 321개, 실행 예제 7개가 있습니다. 모든 `.jhl` 파일은
자신의 위치를 기준으로 다른 `.jhl` 파일을 불러옵니다. 원본 소스나
네트워크 없이도 사용할 수 있습니다.

## 실행 도구 빌드하기

Linux x86-64 또는 AArch64에서 이 저장소의 `lambda` 브랜치를 열고
최상위 디렉터리에서 시작하세요. 이미 [검증한 버전](https://github.com/jihoop-lang/jihoop/tree/3d16853d03179176a1cede2fe7a58d7fb6aa27d1)의
컴파일러를 빌드했다면 해당 `out` 디렉터리를 PATH에 추가하면 됩니다.
아래 명령은 새 디렉터리 `../jihoop`에 컴파일러를 내려받습니다.
최초 다운로드 후에는 오프라인으로 작업할 수 있습니다.

```sh
git clone --branch Lambda --single-branch https://github.com/jihoop-lang/jihoop.git ../jihoop
git -C ../jihoop checkout --detach 3d16853d03179176a1cede2fe7a58d7fb6aa27d1
(cd ../jihoop && ./bootstrap/jihoop-"$(uname -m)"-linux build jhl --offline -O3)
export PATH="$(cd ../jihoop && pwd)/out:$PATH"
```

`jhl`은 실행 파일과 같은 디렉터리에 있는 `jihoop-lambda`를 사용합니다.
두 파일을 함께 두세요.

## 실행해 보기

```sh
jhl check mod.jhl
jhl run examples/switches.jhl
printf '1011' | jhl run examples/parity.jhl
jhl run examples/vote.jhl -- 1011 1110 0010
```

검사에 성공하면 출력이 없습니다. 나머지 명령은 순서대로
`false true false`, `odd`, `1010`을 출력합니다.

* [스위치](examples/switches.jhl)는 두 번 토글하면 처음 상태로 돌아옴을 증명합니다.
* [홀짝 판별](examples/parity.jhl)은 입력에 있는 1의 개수가 홀수인지 판별합니다.
* [다수결](examples/vote.jhl)은 같은 길이의 비트열 세 개에서 각 자리의 다수 값을 고릅니다.
  세 증명은 [F₂의 법칙](algebra/f2.jhl)과 [환 전술의 풀이 모듈](algebra/ringsolver.jhl)을
  사용합니다. 각 자리에서 어느 한 값이 달라도 나머지 두 값이 일치하면 그 값을 선택합니다.
  두 입력이 같은 자리에서 모두 틀리면 원래 비트를 복원할 수 없습니다.

| 명령 | 결과 | 주제 |
| --- | --- | --- |
| `jhl run examples/libmath-circle.jhl` | `false true false` | 원을 따라 값 전송하기 |
| `jhl run examples/libmath-fold.jhl` | `six` | 자연수 리스트 접기 |
| `printf blue \| jhl run examples/libmath-sheets.jhl` | `blue red blue` | 이중 피복 |
| `printf 1 \| jhl run examples/libmath-grove.jhl` | `gold` | 나무와 숲의 상호 귀납법 |

## 다른 프로젝트에서 가져오기

저장소 밖에 다음 소스를 `toggle.jhl`로 저장하세요.

```jhl
import "@math/algebra/f2.jhl" { xor2, xorSelf }

theorem cancel(b: Bool): Path(Bool, xor2(b, b), false) = xorSelf(b)

def main(): Bytes = if xor2(true, false) then "on\n" else "off\n"
```

파일을 저장한 디렉터리에서 `math`가 이 저장소를 가리키도록 설정합니다.
저장소가 `../libmath`에 있다면 `jhl run --package math ../libmath toggle.jhl`로
실행하세요. 결과는 `on`입니다. 소스를 옮길 때도 디렉터리 구조를 보존하세요.

## 증명 검사하기

```sh
jhl check algebra/f2.jhl
jhl check tests/intremainders.jhl
jhl check tests/ring_tactic.jhl
```

잘못된 주장을 확인하려면 [스위치](examples/switches.jhl)를 `examples/`에
다른 이름으로 복사한 뒤 `toggle(toggle(light))`를 `toggle(light)`로 바꿔
보세요. `jhl check`로 복사본을 검사하면 바꾼 정리를 거부합니다.

`mod.jhl`에서 시작하면 자기 자신을 포함해 174개 파일을 검사합니다.
라이브러리와 증명 파일 1,967개 전체를 검사할 때는 이 저장소의 최상위에서
아래 명령을 실행하세요. 위에서 빌드한 컴파일러와 수 GiB의 메모리가 필요합니다.

```sh
math_root="$PWD"
(cd ../jihoop && ./bootstrap/jihoop-"$(uname -m)"-linux run --offline scripts/lambda-libmath.jhp -- "$math_root" --check-all-native --with-tests)
```

## 분야별 진입 파일

파일 수에는 진입 파일과 직간접으로 불러오는 모든 파일이 한 번씩 포함됩니다.
여러 모듈이 같은 파일을 불러올 수 있습니다.

| 모듈 | 파일 수 | 검사 명령 |
| --- | ---: | --- |
| [affine](affine.jhl) | 127 | `jhl check affine.jhl` |
| [algebra](algebra.jhl) | 62 | `jhl check algebra.jhl` |
| [cardinal](cardinal.jhl) | 77 | `jhl check cardinal.jhl` |
| [category](category.jhl) | 104 | `jhl check category.jhl` |
| [cech](cech.jhl) | 80 | `jhl check cech.jhl` |
| [charts](charts.jhl) | 104 | `jhl check charts.jhl` |
| [circlecovers](circlecovers.jhl) | 188 | `jhl check circlecovers.jhl` |
| [classifying](classifying.jhl) | 85 | `jhl check classifying.jhl` |
| [closed](closed.jhl) | 79 | `jhl check closed.jhl` |
| [cohomology](cohomology.jhl) | 59 | `jhl check cohomology.jhl` |
| [commutative](commutative.jhl) | 59 | `jhl check commutative.jhl` |
| [constructive](constructive.jhl) | 69 | `jhl check constructive.jhl` |
| [coverings](coverings.jhl) | 173 | `jhl check coverings.jhl` |
| [data](data.jhl) | 22 | `jhl check data.jhl` |
| [deck](deck.jhl) | 214 | `jhl check deck.jhl` |
| [delooping](delooping.jhl) | 97 | `jhl check delooping.jhl` |
| [derham](derham.jhl) | 69 | `jhl check derham.jhl` |
| [derived](derived.jhl) | 124 | `jhl check derived.jhl` |
| [descent](descent.jhl) | 105 | `jhl check descent.jhl` |
| [differential](differential.jhl) | 52 | `jhl check differential.jhl` |
| [families](families.jhl) | 20 | `jhl check families.jhl` |
| [firstcohomology](firstcohomology.jhl) | 94 | `jhl check firstcohomology.jhl` |
| [foundations](foundations.jhl) | 27 | `jhl check foundations.jhl` |
| [geometry](geometry.jhl) | 112 | `jhl check geometry.jhl` |
| [gluing](gluing.jhl) | 107 | `jhl check gluing.jhl` |
| [hit](hit.jhl) | 25 | `jhl check hit.jhl` |
| [inductive](inductive.jhl) | 9 | `jhl check inductive.jhl` |
| [line](line.jhl) | 59 | `jhl check line.jhl` |
| [mod](mod.jhl) | 174 | `jhl check mod.jhl` |
| [polynomial](polynomial.jhl) | 67 | `jhl check polynomial.jhl` |
| [projective](projective.jhl) | 93 | `jhl check projective.jhl` |
| [reduced](reduced.jhl) | 63 | `jhl check reduced.jhl` |
| [rezk](rezk.jhl) | 65 | `jhl check rezk.jhl` |
| [secondcohomology](secondcohomology.jhl) | 147 | `jhl check secondcohomology.jhl` |
| [sheaves](sheaves.jhl) | 61 | `jhl check sheaves.jhl` |
| [suspension](suspension.jhl) | 113 | `jhl check suspension.jhl` |
| [topology](topology.jhl) | 58 | `jhl check topology.jhl` |
| [twist](twist.jhl) | 99 | `jhl check twist.jhl` |
| [universe](universe.jhl) | 138 | `jhl check universe.jhl` |

## 출처와 범위

라이브러리, 증명 파일, 스위치 예제는
[libmath 0.2.2](https://github.com/jihoop-lang/libmath/tree/830b61fcb6c80f5858cd5980074711e5a130b9af)를
[`jhl port`](https://github.com/jihoop-lang/jihoop/blob/3d16853d03179176a1cede2fe7a58d7fb6aa27d1/lambda/port.ko.md)로
옮겼습니다. 나머지 여섯 예제는 [컴파일러의 예제](https://github.com/jihoop-lang/jihoop/tree/3d16853d03179176a1cede2fe7a58d7fb6aa27d1/lambda/examples)를
가져와 경로를 조정했으며, 이 중 네 개는 순수 Jihoop 소스를 변환했습니다.
변환 과정에서 문법과 가져오기 경로를 바꾸고 Lambda 예약어와 겹치는 이름을
조정했습니다. 원래 언어에서 펼칠 수 있는 증명은 Lambda의 `lemma`로 옮깁니다.

원본 `.jhp` 파일도 그대로 사용할 수 있습니다. 기존 실행 도구와
`tests/`에서 `fn main`을 사용하는 프로그램 19개, 의도적으로 잘못 작성한
증명 파일 13개는 Lambda의 성공 사례 집계에서 제외했습니다. 별도의
[램프 증명](algebra/lamps.jihoop)과 [실행 예제](examples/lamps.jihoop)는
기존 `.jihoop` 문법을 사용합니다.

[Apache 2.0](LICENSE)으로 배포합니다.
