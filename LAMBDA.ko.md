# libmath의 Lambda 소스 기록

[English](LAMBDA.md) · [기본 모듈](mod.jhl) · [증명 파일](tests/) · [실행 예제](examples/)

이 저장소는 참고용으로 Lambda 모듈 1,646개와 증명 파일 321개를 보존합니다.
기본 빌드와 CI는 [Jihoop main용 패키지](README.md)를 검사합니다.
아래 목록은 보존한 소스의 구조와 예제의 실행 결과를 기록합니다.

## 예제

| 소스 | 입력 | 출력 | 확인할 내용 |
| --- | --- | --- | --- |
| [switches.jhl](examples/switches.jhl) | — | `false true false` | 두 번 누르면 처음 상태로 돌아옵니다. |
| [vote.jhl](examples/vote.jhl) | `1011 1110 0010` | `1010` | 비트열 세 개에서 자리마다 다수결로 고릅니다. |
| [parity.jhl](examples/parity.jhl) | `1011` | `odd` | 1의 개수가 홀수인지 검사합니다. |
| [libmath-circle.jhl](examples/libmath-circle.jhl) | — | `false true false` | 원을 한 바퀴 돌며 값을 옮깁니다. |
| [libmath-fold.jhl](examples/libmath-fold.jhl) | — | `six` | 자연수 목록을 접습니다. |
| [libmath-sheets.jhl](examples/libmath-sheets.jhl) | `blue` | `blue red blue` | 원의 이중 덮개에서 색이 바뀝니다. |
| [libmath-grove.jhl](examples/libmath-grove.jhl) | `1` | `gold` | 나무와 숲에 상호 귀납법을 적용합니다. |

## 분야별 진입 파일

파일 수에는 진입 파일과 직간접으로 불러오는 모든 파일이 한 번씩 포함됩니다.
여러 모듈이 같은 파일을 불러올 수 있습니다.

| 모듈 | 파일 수 |
| --- | ---: |
| [affine](affine.jhl) | 127 |
| [algebra](algebra.jhl) | 62 |
| [cardinal](cardinal.jhl) | 77 |
| [category](category.jhl) | 104 |
| [cech](cech.jhl) | 80 |
| [charts](charts.jhl) | 104 |
| [circlecovers](circlecovers.jhl) | 188 |
| [classifying](classifying.jhl) | 85 |
| [closed](closed.jhl) | 79 |
| [cohomology](cohomology.jhl) | 59 |
| [commutative](commutative.jhl) | 59 |
| [constructive](constructive.jhl) | 69 |
| [coverings](coverings.jhl) | 173 |
| [data](data.jhl) | 22 |
| [deck](deck.jhl) | 214 |
| [delooping](delooping.jhl) | 97 |
| [derham](derham.jhl) | 69 |
| [derived](derived.jhl) | 124 |
| [descent](descent.jhl) | 105 |
| [differential](differential.jhl) | 52 |
| [families](families.jhl) | 20 |
| [firstcohomology](firstcohomology.jhl) | 94 |
| [foundations](foundations.jhl) | 27 |
| [geometry](geometry.jhl) | 112 |
| [gluing](gluing.jhl) | 107 |
| [hit](hit.jhl) | 25 |
| [inductive](inductive.jhl) | 9 |
| [line](line.jhl) | 59 |
| [mod](mod.jhl) | 174 |
| [polynomial](polynomial.jhl) | 67 |
| [projective](projective.jhl) | 93 |
| [reduced](reduced.jhl) | 63 |
| [rezk](rezk.jhl) | 65 |
| [secondcohomology](secondcohomology.jhl) | 147 |
| [sheaves](sheaves.jhl) | 61 |
| [suspension](suspension.jhl) | 113 |
| [topology](topology.jhl) | 58 |
| [twist](twist.jhl) | 99 |
| [universe](universe.jhl) | 138 |

## 출처와 범위

라이브러리, 증명 파일, 스위치 예제는
[libmath 0.2.2](https://github.com/jihoop-lang/libmath/tree/830b61fcb6c80f5858cd5980074711e5a130b9af)를
`jihoop port`로 옮겼습니다. 나머지 여섯 예제는 [컴파일러의 예제](https://github.com/jihoop-lang/jihoop/tree/3d16853d03179176a1cede2fe7a58d7fb6aa27d1/lambda/examples)를
가져와 경로를 조정했으며, 이 중 네 개는 순수 Jihoop 소스를 변환했습니다.
변환 과정에서 문법과 가져오기 경로를 바꾸고 Lambda 예약어와 겹치는 이름을
조정했습니다. 원래 언어에서 펼칠 수 있는 증명은 Lambda의 `lemma`로 옮깁니다.

원본 `.jhp` 파일은 Jihoop의 기본 패키지로 남아 있습니다. 기존 실행 도구와
`tests/`에서 `fn main`을 사용하는 프로그램 19개, 의도적으로 잘못 작성한
증명 파일 13개는 이식 대상에서 제외했습니다. 별도의
[램프 증명](algebra/lamps.jihoop)과 [실행 예제](examples/lamps.jihoop)는
기존 `.jihoop` 문법을 사용합니다.

[Apache 2.0](LICENSE)으로 배포합니다.
