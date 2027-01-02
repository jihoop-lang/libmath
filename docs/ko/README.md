# libmath 문서

이 문서의 `.jhp` 예제는 Jihoop main에서 실행합니다. `.jhl` 모듈을 쓰려면
[Jihoop Lambda 안내](https://github.com/jihoop-lang/libmath/blob/main/LAMBDA.ko.md)를 참고하세요.

[수학 라이브러리](math.md)에서 첫 증명을 검사하고 `@libmath/` 아래의 모듈을 찾아보세요.
웹에서 예제를 편집하거나 [Jihoop main](https://github.com/jihoop-lang/jihoop/tree/main)을 설치해서
직접 검사할 수 있습니다. 저장소 최상위에서 `export JIHOOP_DOCS="$PWD/docs/ko"`를 실행하면
`jihoop doc math`와 `jihoop search 요네다`로 이 문서를 읽고 검색할 수 있습니다.

## 시작하기

- [수학 라이브러리](math.md)에서 `@libmath/`의 모듈을 주제별로 찾고 증명을 검사합니다.
- [라이브러리 레퍼런스](api.md)에서 모듈이 공개하는 선언과 소스 위치를 찾습니다.

## 기초와 타입

- [유니밸런스 증명](univalence.md)에서 타입 사이의 동치와 경로를 연결합니다.
- [우주 안의 루프](universe.md)에서는 순열을 계산하고 이중 덮개를 분류합니다.
- [덮개와 틀 토서](coverings.md)에서는 모노드로미로 덮개를 분류하고
  단면과 연결 성분, 기본군을 계산합니다.
- [원의 순환 덮개](cyclic.md)에서는 부호 있는 차수와 덱 군, 나눗셈,
  들어 올림, 타입족 사이의 경로가 어떻게 연결되는지 다룹니다.
- [순환 덮개를 판별하는 법](circleclassification.md)에서는 주기를 복원하고
  임의의 타입족으로 가는 경로를 분류합니다.
- [원 덮개와 ℤ의 부분군](circlesubgroups.md)에서는 제자리로 돌아오는 회전 수로
  표시가 있는 연결 덮개를 복원하고 덱 군을 계산합니다.
- [시트를 지정하지 않은 원의 연결 덮개](circlemoduli.md)에서는 몫군의
  토서로 각 연결 성분을 분류합니다.
- [원의 연결 덮개 사이의 사상](covermaps.md)에서는 시트 하나의 상과
  안정자의 포함관계로 사상을 복원합니다.
- [주기와 배중률](circleperiod.md)에서는 최소 생성원을 찾고 모든 덮개에
  주기를 부여할 수 있는 조건을 살펴봅니다.
- [경로족과 보편 덮개](deck.md)에서는 한 점의 상으로 타입족의 사상과 경로를 분류합니다.
- [고차 귀납 타입](hit.md)에서는 셀, 귀납법, 감김수와 토러스가 두 원의 곱과
  동치라는 증명을 다룹니다.
- [상호 귀납과 인덱스가 있는 타입족](families.md)에서는 동시 귀납법, 길이를
  추적하는 벡터, 이중 덮개와 인덱스가 있는 동일성 타입을 살펴봅니다.
- [중첩 재귀](nested.md)에서는 사용자가 정의한 컨테이너에 자식을 담는 트리를 접고
  귀납법을 적용합니다.
- [귀납적 귀납 타입](inductive.md)에서는 문맥, 타입이 붙은 항과 서로에게 의존하는
  타입족의 해석을 다룹니다.
- [집합 절단과 몫](quotients.md)에서는 평행한 경로를 동일시하고, 연산을 동치류
  위에 정의하고, ℤ/2ℤ와 𝔽₂의 덧셈군이 동형임을 보입니다.

## 수학

- [초한기수](cardinal.md)에서는 자연수 순서쌍에 번호를 매기고 목록에서 빠지는
  수열을 만든 뒤 알레프와 베트 계열을 반복 극한까지 비교합니다.
- [군, 환, 체](algebra.md)에서는 군의 유니밸런스, 원과 토러스와 구의 기본군,
  원소가 두 개인 체를 다룹니다.
- [8자 공간](eight.md)에서는 기본군이 자유군임을 보이고 루프의 동등성을 판정하며
  토러스로 가는 사상을 계산합니다.
- [모노드로미](classifying.md)에서는 K(G, 1)로 가는 기점 보존 사상을
  기본군에서 나가는 준동형으로 분류하고 1차 코호몰로지를 계산합니다.
- [아벨군의 두 번째 분류 공간](delooping.md)에서는 K(A, 2)를 만들고
  네 변이 상수인 정사각형에서 원래의 군을 복원합니다.
- [범주와 요네다 보조정리](yoneda.md)에서는 항등사상에서의 값으로 자연변환을
  복원하고 요네다 매장이 충실충만함을 증명합니다.
- [Rezk 완비화](rezk.md)에서는 동형을 경로로 바꾸고 서로 다른 경로가 단면에
  어떻게 다르게 작용하는지 확인합니다.
- [점별 왼쪽 Kan 연장](kan.md)에서는 가중 여극한으로 함자를 구성하고
  한 점에서 출발한 집합의 연장을 계산합니다.
- [모나드와 클라이슬리 합성](monad.md)에서는 `bind`의 법칙을 이끌어 내고 임의의
  모노이드로 Writer 모나드를 만듭니다.
- [수반과 모나드 대수](adjunctions.md)에서는 두 수반에서 같은 모나드를
  복원하고 곱 함자와 지수 함자 사이의 수반을 분류합니다.
- [대수기하학과 스킴](geometry.md)에서는 자리스키 스펙트럼, 국소환, 구조층, 아핀
  차트와 사상을 구성합니다.
- [아핀 좌표 복원하기](affine.md)에서는 기본 열린집합의 함수를 복원하고
  방정식으로 닫힌 부분스킴을 정의합니다.
- [열린 몰입을 따라 스킴 붙이기](gluing.md)에서는 두 차트로 스킴을 구성하고
  사상과 전역 함수환을 구합니다.
- [미분과 접공간](differential.md)에서는 교차하는 두 직선의 접벡터를 구하고
  다항식, 이원수, 켈러 미분과 몫환의 관계를 살펴봅니다.
- [드람 코호몰로지와 호지 필트레이션](derham.md)에서는 닫힌 형식과 완전형식을
  구분하고 외적, 코호몰로지의 곱과 처음 두 페이지를 계산합니다.
- [사영직선과 체흐 코호몰로지](projective.md)에서는 아핀 차트 두 개에서
  사영직선의 호지 표를 계산하고 유수로 2차 동치류를 구합니다.
- [선다발과 전역 단면](bundles.md)에서는 두 국소 기저에서 선다발을 구성하고
  각 꼬임의 전역 단면을 구합니다.
- [사영직선의 꼬임과 유수 쌍대성](twists.md)에서는 두 차트에서 모든 꼬임의
  체흐 코호몰로지를 계산하고 유수로 완전 쌍대성을 증명합니다.
- [유도 대수기하학](derived.md)에서는 호모토피 가군, 단체 구조층과 분해를 이용한
  텐서곱을 구성하고 제곱 영 확장과 유도 자기교차를 살펴봅니다.
- [단체 다항식 대수](resolution.md)에서는 보통 대수와 단체 대수에서
  함자적인 다항식 구성을 얻습니다.
- [여접 복합체](cotangent.md)에서는 켈러 미분을 복원하고 분할 전사의 1차
  호몰로지를 계산합니다. 다항식 대수에서는 양의 차수 순환을 채웁니다.
- [유도 호지 스펙트럼 열의 첫 세 페이지](hodge.md)에서는 두 미분을 거쳐
  남는 여법선류를 추적하고 다항식 대수의 세 번째 페이지를 계산합니다.

## 검증

- [증명과 테스트](tests.md)에서 개별 모듈 검사, 예제 실행과 Agda 교차 검증 방법을 설명합니다.

## 읽어 볼 프로그램

| 소스 | 살펴볼 내용 |
| --- | --- |
| [groups](../../examples/modules/groups.jhp) | 정수와 비트에 같은 매개변수화된 모듈 적용하기 |
| [univalence.jhp](../../examples/univalence.jhp) | 런타임 표현이 다른 두 타입 사이의 운반 |
| [tactics.jhp](../../examples/tactics.jhp) | 신호등의 색이 세 번 뒤에 되돌아온다는 증명 |
| [circle.jhp](../../examples/circle.jhp) | 한 바퀴마다 두 값을 맞바꾸는 이중 덮개 |
| [winding.jhp](../../examples/winding.jhp) | 원 위의 네 루프에 대한 부호 있는 감김수 |
| [torus.jhp](../../examples/torus.jhp) | 군의 경로에서 얻는 두 감김수 |
| [eight.jhp](../../examples/eight.jhp) | 경로에서 계산한 소거표로 단어 약분하기 |
| [grove.jhp](../../examples/grove.jhp) | 크기 인덱스가 있는 나무와 숲 |
| [sheets.jhp](../../examples/sheets.jhp) | 인덱스가 있는 이중 덮개에서의 운반 |
| [orientation.jhp](../../examples/orientation.jhp) | 군의 루프를 따라 감김수의 부호 바꾸기 |
| [f2.jhp](../../examples/f2.jhp) | 증명된 체의 덧셈과 곱셈 |
| [scheme.jhp](../../examples/scheme.jhp) | Spec(𝔽₂ × 𝔽₂)의 두 차트에서 함수 붙이기 |
| [node.jhp](../../examples/node.jhp) | 두 직선이 만나는 점과 각 축에서 접벡터 구하기 |
| [differential.jhp](../../examples/differential.jhp) | 이원수 환에서 사라지지 않는 1차 코호몰로지의 생성원 |
| [plane.jhp](../../examples/plane.jhp) | 두 제곱 영 변수로 만든 2차 형식의 동치류 |
| [projective.jhp](../../examples/projective.jhp) | 사영직선의 두 좌표에서 유수로 2차 동치류 읽기 |
| [shift.jhp](../../examples/shift.jhp) | 두 멱등원이 제곱 영 확장의 π₁에 작용하는 방식 |
| [cardinal.jhp](../../examples/cardinal.jhp) | 대각선의 비트를 뒤집어 표에 없는 행 만들기 |
| [derived.jhp](../../examples/derived.jhp) | 유도 자기교차의 미분과 호모토피류 |
| [yoneda.jhp](../../examples/yoneda.jhp) | 모든 배선에서 두 전등의 상태 복원하기 |
| [state.jhp](../../examples/state.jhp) | 상태 모나드로 전등의 상태를 저장하고 복원하기 |
| [writer_algebra.jhp](../../examples/writer_algebra.jhp) | 두 Writer 대수에서 같은 로그를 적용하거나 무시하기 |
| [monad.jhp](../../examples/monad.jhp) | Writer 모나드로 전등 명령을 순서대로 합치기 |
| [rose.jhp](../../examples/rose.jhp) | 각 노드에서 자식 트리의 리스트 접기 |
| [context.jhp](../../examples/context.jhp) | 입력에 따라 결과 타입이 달라지는 함수 해석하기 |
