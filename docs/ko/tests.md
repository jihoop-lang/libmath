# 증명과 테스트

이 문서의 예제는 기존 Jihoop 0.30 문법을 사용합니다. `.jhl` 모듈을 쓰려면
[Jihoop 0.32 안내](https://github.com/jihoop-lang/libmath/blob/main/LAMBDA.ko.md)를 참고하세요.

[Jihoop 0.30.0](https://github.com/jihoop-lang/jihoop/releases/tag/v0.30.0)을 설치한 뒤
libmath를 내려받은 디렉터리에서 예제를 실행하세요. `examples/`와 `tests/`에는 현재 저장소를 가리키는
프로젝트 파일이 있습니다. 새 파일에서 `@libmath/`를 쓰려면 `examples/`에 저장하거나
[별도 프로젝트에 패키지를 추가](math.md)하세요.

[기본 검사](../../tests/main.jhp)와 [선택 검사](../../tests/optional.jhp)는
Jihoop 코드입니다. `jihoop test --groups`는 묶음을, `jihoop test --list`는
각 검사의 이름과 위치를 보여 줍니다. 선택 검사는 이름으로 지정하세요.
필요한 외부 도구를 모두 갖췄다면 `jihoop test --all`로 함께 실행할 수 있습니다.

```sh
jihoop check foundations/univalence.jhp
jihoop run examples/winding.jhp
jihoop test --show programs/winding
jihoop test programs/winding
jihoop test programs
jihoop test
```

## 모듈과 전체 검사

`jihoop test`는 예제 프로그램을 실행하고 잘못된 증명이 거부되는지 확인합니다.
[원 위의 루프](../../tests/checks/hit.jhp)의 감김수 126개와 [인덱스 운반](../../tests/checks/families.jhp)
120개를 독립 계산과 대조합니다.

라이브러리 모듈을 기본 한도로 하나씩 검사합니다. 추가로 두 차례 모든
모듈을 서로 반대 순서로 불러와 이름 충돌과 순서 의존성을 찾습니다. 이 두
검사에서는 모듈 수에 500,000을 곱해 합산 한도 `--cubical-total`을 정하고
5분 시간 제한을 적용합니다. 선언별 한도는 그대로입니다.
[사영직선의 여섯 점을 세 점으로 보내는 사상](../../tests/projectivelocal.jhp)과
[전역 함수의 계산](../../tests/projectiverecovery.jhp)처럼 여러 모듈을 결합한 증명은
`--cubical-total 32000000`과 30초 시간 제한으로 검사합니다.
[사영직선 비교 증명](../../tests/laurentcomparison.jhp)은 미분형식 복합체,
두 좌표의 제한 사상과 로랑 다항식 계산을 한 번에 불러옵니다. 이 검사에는
`--cubical-total 48000000`과 30초 시간 제한을 적용합니다.
[선다발의 전역 단면 계산](../../tests/projectivelinebundle.jhp)은 붙여 만든 스킴,
국소 기저, 좌표 복원과 모든 꼬임의 공식을 함께 불러옵니다. 이 검사에는
`--cubical-total 64000000`과 같은 30초 시간 제한을 적용합니다.

[여접 복합체](cotangent.md)에서는 정규화 사슬, 0차 호몰로지와 다항식 대수를
각각 검사합니다. `jihoop test imports/simplicialmodule`은
[정규화된 변의 경계 사상](../../tests/simplicialmodule.jhp)이 마지막 면의
덧셈 보존 증명과 스칼라곱 보존 증명을 그대로 쓰는지 확인합니다.
[분할 전사의 비교 정리](../../tests/cotangentone.jhp)와
[이원수 계산](../../tests/cotangentdual.jhp)에는 각각
`--cubical-total 32000000`을 사용합니다. 두 검사는
`jihoop test imports/cotangentone imports/cotangentdual`로 실행하세요.

[유도 호지 스펙트럼 열](hodge.md)에서는 다항식 분해에 미분형식을 적용합니다.
[아핀 직선](../../tests/hodgeline.jhp)에서 완전형식과 완전하지 않은 형식을 구별하고,
[분할 전사](../../tests/hodgesecond.jhp)에서 $\mathbf F_2$ 위의 0이 아닌
여법선류를 확인합니다. 세 번째 페이지를 계산할 때에는 호몰로지의 몫을
세 번 취합니다. [테스트 계획](../../tests/checks/imports.jhp)에서 큰 통합 증명마다
검사 한도를 따로 정했습니다.

| 검사 | 선언당 작업량 | 전체 작업량 | 시간 제한 |
| --- | ---: | ---: | ---: |
| `imports/hodgeline` | 16,000,000 | 150,000,000 | 90초 |
| `imports/hodgesecond` | 40,000,000 | 280,000,000 | 120초 |
| `imports/hodgetransgression` | 235,000,000 | 510,000,000 | 240초 |
| `imports/hodgecollapse` | 180,000,000 | 380,000,000 | 180초 |

라이브러리의 개별 모듈은 기본 한도로 검사합니다. 두 번째 미분이 0이 아닌 예제와
분할 전사의 계산을 비교하려면 `jihoop test imports/second imports/hodgetransgression`을
실행하세요.

## 생성한 증명과 교차 컴파일

검사할 때는 `jihoop test`를 실행한 컴파일러를 그대로 사용합니다. `jihoop ci`는 루트
빌드, 기본 검사, 증명 생성기와 `targets/cross`를 차례로 실행합니다.

`jihoop test programs/switches library/switch_goal library/switch_once`는
[전등 스위치 예제](math.md#첫-증명)를 실행하고 `by ?`의 힌트를 확인합니다.
한 번만 눌러도 원래 상태로 돌아온다는 주장에 대한 반례도 확인합니다.

`jihoop test programs/winding programs/cubical rejected/algebra`는
네이티브 예제를 실행하고 잘못된 증명이 거부되는지 확인합니다. 리눅스 x86-64와
AArch64에서는 ELF, Apple Silicon에서는 Mach-O, Windows x64에서는 PE32+
실행 파일을 검사합니다.

`jihoop test targets/cross`는 감김수 예제를 위 네 대상과 WASI Preview 1용으로
컴파일합니다. 생성한 파일은 실행하지 않고 형식을 확인합니다.

`jihoop test generators`는 [Jihoop으로 작성한 생성기](../../tests/checks/generators.jhp)를 실행합니다.
리눅스에서 `jihoop test cross`는 Node.js와 QEMU를 사용해 x86-64, AArch64, WASI에서
예제를 실행하고 각 환경의 컴파일러로 주요 증명을 검사합니다.
WASI 예제만 실행하려면 `jihoop test cross/clients -- wasm32`를 쓰세요.
호스트 검사에는 [고정한 컴파일러 소스](../../site/builder/jihoop.lock)나
`JIHOOP_CORE`에 지정한 로컬 저장소를 사용합니다.

[전술 테스트](../../testing/tactics.jhp)는 불 값의 이항 연산 16개 모두에 대해 진리표로
결합 법칙과 교환 법칙을 검사합니다. 증명이 실패할 때 출력한 입력도 확인합니다.
[교차 타깃 프로그램](../../tests/tactics.jhp)은 `rw`와 `trans`로 만든 경로를
사용해 계산합니다.

[대수 테스트](../../testing/algebra.jhp)는 덧셈, 부호 반전, 운반과 루프의 홀짝성 계산
525개를 독립적으로 계산한 결과와 비교합니다. [토러스 테스트](../../testing/torusgroup.jhp)는 토러스의
직접 증명과 일반 곱 정리를 각각 이용해 169개 경로의 두 좌표를 독립적으로 센 횟수와
비교합니다.

[기수 테스트](../../testing/cardinal.jhp)는 순서쌍에 번호 매기기, 두 목록 번갈아
끼워 넣기, 자연수 비교와 유한 단계 사이의 부등식을 검사합니다. 한 변의 길이가
1에서 3까지인 이진 정사각형 표 530개에 대각선 예제를 실행합니다.
[사용 예제](../../tests/cardinal.jhp)는 반복 극한과 고전적인 정리에 필요한
가정도 검사합니다.

[기하학 테스트](../../testing/geometry.jhp)는 𝔽₂ × 𝔽₂의 부분집합 16개를 모두 열거해
소 아이디얼을 찾고 기저 열린집합, 분수, 차트를 따른 당김과 붙인 단면의 산술 계산
98개를 비교합니다. 소 아이디얼이 하나뿐인 이원수에서도 같은 열거를 반복하고 단면의
산술과 잉여 계산 36개를 검사합니다.
[미분 테스트](../../tests/checks/differential.jhp)는 두 유한 대수의 미분을 열거하고 잉여류를
직접 만들어 닫힌 형식과 경계를 비교하며 좌표 계산 484개와 거부해야 할 주장
4개를 생성합니다. 접벡터의 기댓값은 이원수의 곱셈으로, 사영직선의 유수는 두
차트의 지수로 독립적으로 계산합니다.
[유도 아핀 테스트](../../tests/checks/derived.jhp)는
바 치환 96개, 스칼라 작용 16개와 100차의 동치류 하나를 검사합니다. 제곱 영 확장의
계산 92개를 꼭짓점 좌표와 비교하고 π₁ 위의 유도 사상 16개를 두 좌표 사영과
비교합니다. [스킴 사용 예제](../../tests/scheme.jhp)는 세 호스트 모두에서 몫 사상,
영인자에 관한 국소화와 열린 부분스킴도 검사합니다.

[요네다 테스트](../../testing/yoneda.jhp)는 불 값 위의 함수 네 개로 이루어진 집합의
자기 사상 256개를 모두 열거합니다. 그중 자연성을 만족하는 네 개와 그 합성을 요네다
동치의 결과와 비교합니다. [모나드 테스트](../../testing/monad.jhp)는 버튼을 세 번
누르는 27개 순서를 두 방법으로 묶어 직접 실행과 비교합니다. 자연성이나 단위 법칙을
어기는 경우도 거부합니다. [별도 예제](../../tests/monad_bad.jhp)는 두 단위 법칙을
만족하지만 결합 법칙에 실패합니다.

[8자 공간 테스트](../../testing/eightgroup.jhp)는 기점이 있는 루프 156개를 기약
단어와 토러스의 두 감김수와 비교합니다. 최적화를 켠 경우와 끈 경우에 단어
1,371개로 네이티브 스택도 실행합니다. [몫 테스트](../../testing/quotient.jhp)는 부호
있는 나눗셈, 잉여, 합과 동치류의 등식에 대한 증거를 다루는 등식 588개를
검사합니다. [중첩 재귀 테스트](../../testing/rose.jhp)는 생성한 트리 120개를 두
방식으로 접고 아커만 함수의 값 36개를 검사합니다.
재귀 값을 첫 인자나 뒤쪽 인자로 받는 함수를 거부하는지도 확인합니다.
Jihoop의 [가지 함수 목록](https://jihoop-lang.github.io/jihoop/?lang=ko&example=branch_lists#playground)
예제는 재귀 타입이 결과에 나타나는 경우이며 이 형태를 지원하는 컴파일러가 필요합니다.
[군과 체의 증명](../../tests/algebra.jhp) 및
[중첩 재귀 증명](../../tests/rose.jhp)은 모든 컴파일러 호스트에서 실행됩니다.

[귀납적 귀납 테스트](../../testing/inductive.jhp)는 바인딩이 최대 다섯 개인 모든 비트
환경에서 변수 찾기를 검사하고 같은 블록의 앞선 구성원을 인덱스로 쓰는 타입족을
최대 13개까지 생성합니다. [예제 증명](../../tests/inductive.jhp)은 움직이는
인덱스, 매개변수 운반과 중첩 재귀도 시험합니다.

## 큐비컬 증명 파일 다시 검사하기

같은 Jihoop 소스에서 컴파일러와 `jproof`를 빌드합니다.
libmath 루트에서 먼저 스위치 증명 두 개를 다시 검사하세요.

```sh
(cd ../jihoop && ./bootstrap/stage1)
export PATH="$PWD/../jihoop/out:$PATH"
jihoop -C ../jihoop build jproof
jihoop test replay/switches
```

`jproof`가 두 정리의 증명을 내보낸 목표와 대조합니다. 첫 증명은 `decide`를,
둘째 증명은 결합 법칙을 비롯한 XOR의 세 가지 법칙을 사용합니다.
선택 검사 두 그룹을 모두 실행하려면 `jihoop test replay replay_errors`를 쓰세요.

[재검사 예제](../../tests/checks/replay.jhp)는 자연수 귀납법, 리스트, 벡터, 경로 법칙,
절단, 원, 토러스, 구면을 다룹니다.
[장미 트리 증명](../../data/rose.jhp)은 트리와 자식 목록 양쪽에서 귀납을
시작합니다. [중첩 귀납 예제](../../tests/rose.jhp)는 벡터, 두 겹의 리스트,
경로의 경계에서 구성한 자식도 다룹니다. 두 순회가 같은 분기를 쓰더라도
목록에서 트리의 결과 타입을 선택하면 거부합니다.
[타입 문법](../../data/context.jhp)에서는
검사기가 한 번의 귀납으로 문맥과 타입, 항의 해석을 복원합니다. 확장한 환경에서
인자를 빼면 베타 법칙의 공역을 검사할 수 없습니다. [World](../../topology/world.jhp)에서는
루프 위의 경로가 두 상태를 맞바꿉니다. 끝점이 처음 상태에 그대로 머물도록
바꾸면 해석의 경계가 어긋납니다.
[집합 법칙](../../foundations/sets.jhp)과
[시트와 색의 비교](../../topology/sheets.jhp)는 불투명한 보조정리를 씁니다.
내보낸 선언에는 사용한 보조정리의 본문도 들어갑니다. 검사기는 본문을 한 번
검사하고 그 뒤에는 펼치지 않습니다.
[Sheet의 두 경로](../../topology/sheetcircle.jhp)를 이으면 원을 얻습니다.
[차수 2인 피복](../../topology/doublingcover.jhp)에서는 이 동치로부터
각의 절반을 연속적으로 고를 수 없음을 보입니다. 독립 검사기가 두 명제와
각 증명에 쓰이는 보조정리의 본문을 확인합니다.
[사영](../../topology/sheetdegree.jhp)은 감김수를 두 배로 만듭니다.
[기본군에 유도한 사상](../../topology/sheetloops.jhp)도 마찬가지입니다.
[덱 변환](../../topology/coverdeck.jhp)을 두 번 적용하면 모든 섬유에서
항등함수가 됩니다. [자유 작용](../../topology/deckfree.jhp) 증명에는
전체 공간의 연결성을 씁니다. 이 증명들은 바인더가 서로 다른 곳에서
닫힌 식을 공유하는 기능을 검사합니다.
[이중 피복 분류](../../tests/coverclasses.jhp)에서는 단면과 음의 감김수의
작용을 확인합니다. [피복 사상 예제](../../tests/covermaps.jhp)는 연결된 밑공간
위의 피복 사상과 루프 작용을 보존하는 사상의 대응을 증명합니다.
합성과 표시된 원소의 상도 확인합니다. 증명에서 이 상만 바꾸면
경로의 끝점 검사에서 실패합니다.
[경로 올리기 예제](../../tests/coverlifting.jhp)는 피복의 기본군과 안정자가
동형임을 증명합니다. 밑공간의 기본군으로 가는 사상은 사영으로 계산합니다.
대표원을 다시 올릴 때는 주어진 오른쪽 역함수를 사용합니다. 왼쪽 역함수로
바꾸면 이 계산이 성립하지 않습니다. 군의 보조정리 `inversePreserves`를
펼치면 두 연산에 관한 불투명한 증명이 나옵니다. 이 증명을 검사할 때
쓰이지 않는 군 법칙까지 구체적인 군에 대입할 필요가 없습니다.
[순열군 예제](../../topology/permutationtorsor.jhp)에서는 동치가 기준 집합을
정규 토서로 보내는지 확인합니다. 기본 한도에서 같은 치환 결과와 우주 인자를
공유하는 동작도 이 예제로 검사합니다.
[사상 예제](../../tests/map_induction.jhp)에서는
`induction xs`와 `simp`로 두 가지 합성 법칙을 증명하고, 길이 사이의
경로를 따라 벡터에 사상을 적용합니다. 인덱스 경로의 방향을 바꾸면 입력
벡터가 시작 섬유에 속하지 않으므로 사용한 전술과 무관하게 거부됩니다.
[토러스](../../topology/torus.jhp)에서는
독립 검사기가 정사각형의 네 변과 단일가성에 쓰인 양쪽 왕복 법칙을
확인합니다. 두 축을 바꾸면 꼭짓점이 일치해도 검사에 실패합니다.

[기점의 변경](../../topology/basechange.jhp)과
[우주 정사각형](../../topology/universecenter.jhp)에서는 루프에 대한
사상의 작용과 각 행을 따른 운반을 검사합니다.
[정수 나눗셈](../../algebra/intdivision.jhp)에서는 몫이 만족하는 등식과
나머지의 상한을 검사합니다. [홀짝 비교](../../algebra/intremainders.jhp)에서는
나눗셈의 유일성으로 일반 알고리즘과 2로 나누는 알고리즘의 결과가
일치함을 보입니다.
[주기함수](quotients.md#주기함수) 검사에서는 대표에서의 계산을,
[고정점](cyclic.md#여러-바퀴의-고정점) 검사에서는 회전 수의 덧셈과
고정점으로부터 복원한 사상의 값을 확인합니다. [순환 덮개](../../topology/cyclicfinite.jhp)에서는 유한
인덱스에 해당하는 실제 섬유의 점을 확인합니다. [루프 계산](../../topology/cyclicpaths.jhp)에서는
타입족의 루프를 따라 0을 운반하면 그 루프의 이동량을 얻는지 검사합니다.
[평행이동 검사](../../tests/cyclicsymmetries.jhp)에서는 임의의 섬유에 대한 양방향 운반과
덧셈 법칙을 독립적으로 검증합니다. 증명서에서 정수의 평행이동 −1 + 2의
결과를 1에서 0으로 바꾸면 검사기가 거부해야 합니다.
[경로족](deck.md)에서는 지정점을 보존하는 경로의 유일성과 출발점을
움직일 때 역경로가 생기는 계산을 검사합니다.
[섬유 사상](deck.md#함수의-섬유에서-나가는-사상)의 값과 운반도
검사합니다. [주기 0](cyclic.md#고차-섬유)에서는 남는 루프를 구하고
그 루프를 잊어도 되는 필요충분조건을 증명한 뒤 상수 원의 경우에
연결 성분을 구별합니다.

[덱 변환](deck.md#덱-변환을-합성하는-순서)에서는 루프를 앞에 붙이는
법칙, 정수 이동의 합성과 8자 공간의 두 이동이 교환하지 않는다는
증명도 다시 검사합니다.

[순환 덮개 판별](circleclassification.md)에서는 지정점이 있는 타입족의
운반, 양방향의 감김수 계산, 부호를 제외한 주기의 유일성과 타입족의
경로에서 읽은 시트를 독립 검사기로 확인합니다.

[유한 덮개](circleclassification.md#유한-덮개의-공간)에서는 처음
돌아오는 양의 회전 수로 나누어떨어지는 조건과 시트 수가 0일 수
없다는 사실, 표시를 잊은 뒤의 운반, 경로 공간의 집합성을 검사합니다.

[ℤ의 부분군](circlesubgroups.md)에서는 정수배에 대한 닫힘, 표시가 있는
덮개의 복원, 잉여류의 대표원이 타입족에 작용하는 계산식을 검사합니다.
[표시 없는 덮개](circlemoduli.md)에서는 안정자가 연결 성분을 결정하는지,
몫군이 각 시트에 어떻게 작용하는지, 양의 시트 수 `n`에서
K(ℤ/nℤ, 1)을 얻는지 검사합니다.
[주기 테스트](circleperiod.md)에서는 짝수의 예로 주어진 6에서 생성원 2를
복원하고, 배중률과의 동치를 재검사하고, 조건부 덮개의 두 주기를 계산합니다.
[덮개 사이의 사상](covermaps.md)에서는 표시를 보존하는 사상의 합성,
원 상수 타입족에서 이중 덮개로 가는 사상의 부재, 순환 덮개 사이의
사상을 분류하는 두 동치의 일치를 검사합니다.

여기서는 내보내기 동작을 확인하려고 `.jgoals` 파일도 함께 생성합니다.
앞서 검토한 명제를 고정하려면 승인한 목표 파일을 보관하고
`jproof proof.jcube approved.jgoals`를 실행하세요.

## 독립적인 수학 검증

선택적인 번역 검사를 할 때는 Agda 2.8.0을 `PATH`에 두거나 `AGDA`로 실행 파일 경로를 지정하세요.

```sh
jihoop test agda
```

드라이버는 모듈을 새 임시 디렉터리에 복사해
[CheckAll.agda](../../tests/CheckAll.agda)를 검사한 뒤 생성한 인터페이스를
지웁니다. 파일들은 `--safe --cubical`과 Agda의 내장 모듈을 사용합니다. 검증 대상은
유니밸런스, 원, 토러스, 상호 귀납 및 인덱스가 있는 타입족, 군의 유니밸런스,
기본군과 곱, 2차원 구면, 두 생성자 위의 자유군, 푸시아웃으로 만든 8자 공간과 그
보편 덮개 및 아벨화, 원소가 두 개인 체,
[두 점의 스펙트럼과 줄기](geometry.md#독립-검증),
[점에 의존하지 않는 콤팩트성](../../tests/CheckZariski.agda),
[정규화한 사슬의 국소화와 1차 예제](../../tests/CheckLocalization.agda),
[켈러 미분의 보편 성질](../../tests/CheckDifferential.agda),
[정규화한 바 구성과 이동한 가군](derived.md#검사와-계산), 요네다 보조정리와
충실충만성, 클라이슬리 합성, Writer 모나드, [기수 동등성, 가산 집합의 전단사와
대각선 논법](../../tests/CheckCardinal.agda), [순서형 위의 귀납법과 대각선
논법](../../tests/CheckHartogs.agda), 집합 절단, 집합 몫, 전사 준동형의
제1동형정리, 부호 있는 정수의 홀짝성, 중첩 재귀와 귀납적 귀납 해석입니다.

이 파일들은 논증을 손으로 옮긴 것입니다. jihoop 검사기, 계산 규칙과 생성한
바이너리 자체는 검증되지 않았습니다. 두 시스템에서 운반을 다르게 계산하는 예는
[고차 셀 예제](inductive.md#고차-셀)를 참고하세요.
