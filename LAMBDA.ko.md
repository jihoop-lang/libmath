# Jihoop Lambda 0.32로 libmath 사용하기

[English](LAMBDA.md) · [기본 모듈](mod.jhl) · [증명 파일](tests/) · [실행 예제](examples/)

## 설치하기

이 보존된 연구판은 별도 [Jihoop Lambda](https://github.com/jihoop-lang/jihoop-lambda) 컴파일러를 사용합니다. 기본 `.jhp` 패키지는 Jihoop 0.33을 사용하며, [해당 안내](ORIGINAL.md)를 참고하세요. 두 도구 모음을 혼용하지 마세요.

Linux x86-64와 ARM64, Windows x64, Apple Silicon용 macOS 중 사용 환경에
맞는 [기존 Jihoop Lambda 0.32.0 릴리스](https://github.com/jihoop-lang/jihoop/releases/tag/v0.32.0)을
받으세요. 압축을 풀고 `lib`과 `bin`을 같은 상위 폴더에 둔 채 `bin`을
`PATH`에 추가하세요. 기본 브랜치에 `.jhl` 라이브러리가 들어 있습니다.
새 폴더에서 아래 명령을 실행하세요. 저장소를 받을 때만 네트워크가 필요합니다.

```sh
jihoop --version
git clone https://github.com/jihoop-lang/libmath.git
cd libmath
jihoop run
jihoop prove mod.jhl
jihoop test
```

`jihoop run`은 [프로젝트 설정](jihoop.project)에 따라
[스위치 예제](examples/switches.jhl)를 실행해 `false true false`를
출력합니다. 기본 모듈에서는 파일 174개의 정리 403개를 검사합니다.
빠른 테스트는 올바른 예제 두 개와 거부해야 하는 주장 두 개를 다룹니다.
전체 라이브러리에는 모듈 1,646개와 별도의 증명 파일 321개가 있습니다.
파일을 복사할 때는 상대 경로를 그대로 유지하세요.

## 예제 일곱 개 실행하기

| 명령 | 출력 | 확인할 내용 |
| --- | --- | --- |
| `jihoop run examples/switches.jhl` | `false true false` | 두 번 누르면 처음 상태로 돌아옵니다. |
| `jihoop run examples/vote.jhl -- 1011 1110 0010` | `1010` | 비트열 세 개에서 자리마다 다수결로 고릅니다. |
| `printf 1011 \| jihoop run examples/parity.jhl` | `odd` | 1의 개수가 홀수인지 검사합니다. |
| `jihoop run examples/libmath-circle.jhl` | `false true false` | 원을 한 바퀴 돌며 값을 옮깁니다. |
| `jihoop run examples/libmath-fold.jhl` | `six` | 자연수 목록을 접습니다. |
| `printf blue \| jihoop run examples/libmath-sheets.jhl` | `blue red blue` | 원의 이중 덮개에서 색이 바뀝니다. |
| `printf 1 \| jihoop run examples/libmath-grove.jhl` | `gold` | 나무와 숲에 상호 귀납법을 적용합니다. |

PowerShell에서는 `printf 1011`을 `'1011'`로 바꿉니다. 다른 두 입력도
같은 방법으로 넣으세요. [다수결 예제](examples/vote.jhl)는 세 값 중
어떤 두 개가 일치해도 그 값이 선택됨을 F₂ 위의 환 전술로 증명합니다.
`jihoop check checks/vote-two.reject`로 [한 개만 맞아도 된다는 주장](checks/vote-two.reject)을
검사하면 반례를 볼 수 있습니다.

## 다른 프로젝트에서 가져오기

`libmath`와 같은 상위 폴더에 새 디렉터리를 만들고 그 안의 `toggle.jhl`에
다음 코드를 저장하세요.

```jhl
import "@libmath/algebra/f2.jhl" { xor2, xorSelf }
theorem cancel(b: Bool): Path(Bool, xor2(b, b), false) = xorSelf(b)
def main(): Bytes = if xor2(true, false) then "on\n" else "off\n"
```

그 디렉터리에서 `jihoop run --package libmath ../libmath toggle.jhl`을
실행하면 `on`이 나옵니다. 경로를 저장하려면 `jihoop.project`를 만드세요.

```text
entry "toggle.jhl"
package libmath "../libmath"
```

```sh
jihoop path libmath
jihoop lock
jihoop prove --locked
jihoop run --locked
```

잠금 파일은 불러온 소스의 경로와 해시를 기록합니다. 같은 소스를 다시
받을 수 있도록 의존하는 저장소의 Git 커밋도 함께 기록하세요.

## 증명 검사하기

```sh
jihoop check algebra/f2.jhl
jihoop check tests/intremainders.jhl
jihoop check tests/ring_tactic.jhl
jihoop test switch
```

[CI](.github/workflows/test.yml)는 라이브러리와 증명 파일 1,967개를
한꺼번에 검사합니다. Linux에서 Bash 4.4 이상과 수 GiB의 여유 메모리가
있다면 저장소 루트에서 다음 명령으로 재현할 수 있습니다.

```bash
mapfile -d '' -t files < <(git ls-files -z -- '*.jhl' ':!examples/' ':!checks/')
jihoop prove -- "${files[@]}"
```

현재 검사되는 정리는 2,962개입니다. `jihoop test`는 [checks](checks/)를
사용합니다. `tests/`에 섞여 있는 이전 버전의 실행 도구와 의도적으로
잘못 작성한 `.jhp`는 이 명령의 대상에서 제외됩니다.

## 분야별 진입 파일

파일 수에는 진입 파일과 직간접으로 불러오는 모든 파일이 한 번씩 포함됩니다.
여러 모듈이 같은 파일을 불러올 수 있습니다.

| 모듈 | 파일 수 | 검사 명령 |
| --- | ---: | --- |
| [affine](affine.jhl) | 127 | `jihoop check affine.jhl` |
| [algebra](algebra.jhl) | 62 | `jihoop check algebra.jhl` |
| [cardinal](cardinal.jhl) | 77 | `jihoop check cardinal.jhl` |
| [category](category.jhl) | 104 | `jihoop check category.jhl` |
| [cech](cech.jhl) | 80 | `jihoop check cech.jhl` |
| [charts](charts.jhl) | 104 | `jihoop check charts.jhl` |
| [circlecovers](circlecovers.jhl) | 188 | `jihoop check circlecovers.jhl` |
| [classifying](classifying.jhl) | 85 | `jihoop check classifying.jhl` |
| [closed](closed.jhl) | 79 | `jihoop check closed.jhl` |
| [cohomology](cohomology.jhl) | 59 | `jihoop check cohomology.jhl` |
| [commutative](commutative.jhl) | 59 | `jihoop check commutative.jhl` |
| [constructive](constructive.jhl) | 69 | `jihoop check constructive.jhl` |
| [coverings](coverings.jhl) | 173 | `jihoop check coverings.jhl` |
| [data](data.jhl) | 22 | `jihoop check data.jhl` |
| [deck](deck.jhl) | 214 | `jihoop check deck.jhl` |
| [delooping](delooping.jhl) | 97 | `jihoop check delooping.jhl` |
| [derham](derham.jhl) | 69 | `jihoop check derham.jhl` |
| [derived](derived.jhl) | 124 | `jihoop check derived.jhl` |
| [descent](descent.jhl) | 105 | `jihoop check descent.jhl` |
| [differential](differential.jhl) | 52 | `jihoop check differential.jhl` |
| [families](families.jhl) | 20 | `jihoop check families.jhl` |
| [firstcohomology](firstcohomology.jhl) | 94 | `jihoop check firstcohomology.jhl` |
| [foundations](foundations.jhl) | 27 | `jihoop check foundations.jhl` |
| [geometry](geometry.jhl) | 112 | `jihoop check geometry.jhl` |
| [gluing](gluing.jhl) | 107 | `jihoop check gluing.jhl` |
| [hit](hit.jhl) | 25 | `jihoop check hit.jhl` |
| [inductive](inductive.jhl) | 9 | `jihoop check inductive.jhl` |
| [line](line.jhl) | 59 | `jihoop check line.jhl` |
| [mod](mod.jhl) | 174 | `jihoop check mod.jhl` |
| [polynomial](polynomial.jhl) | 67 | `jihoop check polynomial.jhl` |
| [projective](projective.jhl) | 93 | `jihoop check projective.jhl` |
| [reduced](reduced.jhl) | 63 | `jihoop check reduced.jhl` |
| [rezk](rezk.jhl) | 65 | `jihoop check rezk.jhl` |
| [secondcohomology](secondcohomology.jhl) | 147 | `jihoop check secondcohomology.jhl` |
| [sheaves](sheaves.jhl) | 61 | `jihoop check sheaves.jhl` |
| [suspension](suspension.jhl) | 113 | `jihoop check suspension.jhl` |
| [topology](topology.jhl) | 58 | `jihoop check topology.jhl` |
| [twist](twist.jhl) | 99 | `jihoop check twist.jhl` |
| [universe](universe.jhl) | 138 | `jihoop check universe.jhl` |

## 출처와 범위

라이브러리, 증명 파일, 스위치 예제는
[libmath 0.2.2](https://github.com/jihoop-lang/libmath/tree/830b61fcb6c80f5858cd5980074711e5a130b9af)를
[`jihoop port`](https://github.com/jihoop-lang/jihoop/blob/v0.32.0/docs/port.ko.md)로
옮겼습니다. 나머지 여섯 예제는 [컴파일러의 예제](https://github.com/jihoop-lang/jihoop/tree/3d16853d03179176a1cede2fe7a58d7fb6aa27d1/lambda/examples)를
가져와 경로를 조정했으며, 이 중 네 개는 순수 Jihoop 소스를 변환했습니다.
변환 과정에서 문법과 가져오기 경로를 바꾸고 Lambda 예약어와 겹치는 이름을
조정했습니다. 원래 언어에서 펼칠 수 있는 증명은 Lambda의 `lemma`로 옮깁니다.

원본 `.jhp` 파일은 Jihoop 0.33의 기본 패키지로 남아 있습니다. 기존 실행 도구와
`tests/`에서 `fn main`을 사용하는 프로그램 19개, 의도적으로 잘못 작성한
증명 파일 13개는 Lambda의 성공 사례 집계에서 제외했습니다. 별도의
[램프 증명](algebra/lamps.jihoop)과 [실행 예제](examples/lamps.jihoop)는
기존 `.jihoop` 문법을 사용합니다.

[Apache 2.0](LICENSE)으로 배포합니다.
