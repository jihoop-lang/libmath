# 수학 라이브러리

이 문서의 예제는 기존 Jihoop 0.30 문법을 사용합니다. `.jhl` 모듈을 쓰려면
[Jihoop 0.32 안내](https://github.com/jihoop-lang/libmath/blob/main/LAMBDA.ko.md)를 참고하세요.

libmath는 Jihoop으로 작성한 수학 구조와 증명의 모음입니다.
브라우저에서 바로 실행하거나 [내 컴퓨터에 설치](#내-컴퓨터에서-실행하기)해 보세요.

## 첫 증명

전등 스위치를 두 번 누르면 어떻게 될까요? **실행**을 눌러 처음 상태와
스위치를 누를 때마다 전등이 어떻게 바뀌는지 확인하세요.

```jihoop run
import "@libmath/algebra/f2.jhp" { xor2 }

def toggle(light: Bool) = xor2(light, true)
theorem twice(light: Bool) ->
    toggle(toggle(light)) == light by decide

let start = false
let once = toggle(start)
println(start, once, toggle(once))
```

`false true false`가 출력됩니다. [`xor2`](../../algebra/f2.jhp)는 두 비트를 더한 뒤
2로 나눈 나머지를 구합니다. `true`를 더하면 전등이 켜지거나 꺼집니다.
`start`를 `true`로 바꾸면 어떤 값 세 개가 나올지 예상한 다음 다시 실행해 보세요.

[스위치 예제 전체](https://jihoop-lang.github.io/libmath/?lang=ko&example=switches#playground)를
열어 주소를 공유해 보세요. 언어나 예제를 바꾸면 주소도 바뀝니다.
섹션 사이를 **뒤로** 또는 **앞으로** 이동하면 주소에 표시된 언어와
예제로 돌아갑니다.
주소에는 원래 예제만 담깁니다. **이 탭에 저장됨**이 보이면 새로고침하거나
다른 예제를 열었다가 돌아와도 편집한 내용이 남습니다. **실행**을 눌러
이어서 확인하세요. **예제 초기화**는 현재 예제의 수정 내용만 지웁니다.
저장할 수 없다는 안내가 보이면 페이지를 떠나기 전에 코드를 복사하세요.

`twice`는 처음에 전등이 **켜져 있을 때와 꺼져 있을 때**를 모두 다룹니다.
정리의 결론에 쓴 `==`는 `Path(Bool, toggle(toggle(light)), light)`의 증명을
요구합니다. `decide` 전술이 가능한 입력을 하나씩 검사합니다.

1. `by decide`를 `by ?`로 바꿔 보세요. Jihoop이 아직 증명할 목표를 보여 주고
   `by decide`를 제안합니다. 플레이그라운드 출력에서 밑줄 친 파일 이름과
   위치를 누르면 편집기의 오류 지점으로 돌아갑니다. `by decide`로 고치면
   증명이 완성됩니다.
2. 정리 안의 `toggle(toggle(light))`를 `toggle(light)`로 바꿔 보세요.
   Jihoop이 프로그램을 실행하기 전에 반례를 찾습니다.
   `light : Bool = true`일 때 한 번만 누르면 전등이 꺼집니다.

## 두 번 누르면 원래대로 돌아오는 이유

처음 상태 `x`에 같은 비트 `y`를 두 번 더하면 어떻게 될까요?
`y`가 `false`이면 두 번 모두 `x`가 그대로입니다. `true`이면 첫 증명에서
본 스위치와 같습니다. 두 경우를 한 번에 증명해 봅시다.

```jihoop check
import "@libmath/algebra/f2.jhp" { xor2, xorAssoc, xorSelf, xorZero }

theorem cancel(x: Bool, y: Bool) -> xor2(xor2(x, y), y) == x by {
    rw xorAssoc(x, y, y)
    rw xorSelf(y)
    exact xorZero(x)
}
```

`rw`는 라이브러리의 정리를 이용해 등식의 일부를 바꿉니다.
`xorAssoc`로 두 `y`를 한데 묶고 `xorSelf`로 그 합을 `false`로 바꿉니다.
남은 목표 `xor2(x, false) == x`는 `xorZero(x)`가 증명하는 등식과 정확히 같습니다.

## 전등 64개 켜고 끄기

[전등을 여러 개 고르려면](https://jihoop-lang.github.io/libmath/?lang=ko&example=lamps.jihoop#playground)
64비트 마스크에서 해당하는 자리를 1로 표시하세요.
마지막 세 전등이 `101`이고 마스크가 `011`이면 오른쪽 두 스위치를
눌렀을 때 `110`이 됩니다. 같은 스위치를 다시 누르면 `101`로 돌아옵니다.
프로그램은 이 값을 십진수로 5, 6, 5 순서로 출력합니다.

[검증한 모듈](https://github.com/jihoop-lang/libmath/blob/main/algebra/lamps.jihoop)은 비트별 배타적 논리합으로
각 자리에서 두 원소를 가진 군의 덧셈을 계산합니다.
`bv_decide`는 모든 초기 상태와 마스크에 대해 두 번 누르면 원래 상태로
돌아오고 선택하지 않은 전등은 그대로임을 증명합니다.
`twice`에서 두 번째 마스크를 `1u64`로 바꿔 두 마스크가 같아야 하는 이유를
확인하세요. 저장소에서 `jihoop test --offline lamps`로 두 경우를 검사합니다.

## 내 컴퓨터에서 실행하기

[Jihoop 0.30.0](https://github.com/jihoop-lang/jihoop/releases/tag/v0.30.0)을 설치하세요.
기존 프로젝트라면 처음 두 명령은 생략합니다.

```sh
jihoop init switches
cd switches
jihoop add libmath git https://github.com/jihoop-lang/libmath.git branch main
jihoop fetch
```

위의 `jihoop add` 명령을 `jihoop add libmath`로 줄여도 같은 Git URL과
`main` 브랜치를 사용합니다.

첫 프로그램을 `project.jhp` 옆에 `switches.jhp`로 저장한 뒤
`jihoop run --offline switches.jhp`를 실행하세요. libmath 0.2.2을 사용하려면
위 명령에서 `branch main`을 `tag v0.2.2`로 바꾸세요. `project.jhp`와
`jihoop.lock`은 함께 커밋합니다.

## 마이너스 1은 홀수일까?

이 증명을 `odd.jhp`로 저장하고 `jihoop check odd.jhp`를 실행해 보세요. 첫 줄은
홀짝성을 판정하는 연산을, 다음 두 줄은 정수와 자연수의 생성자를 가져옵니다.

```jihoop check
import "@libmath/algebra/parity.jhp" { oddInt }
import "@libmath/data/integer.jhp" { Below }
import "@libmath/data/nat.jhp" { zero }

theorem minusOneIsOdd : Path(Bool, oddInt(Below(zero)), true) { refl }
```

## 보조정리 두 개로 1 더하기

[자연수 모듈](../../data/nat.jhp)의 보조정리 두 개를
[`simp` 전술](https://jihoop-lang.github.io/jihoop/docs/ko/tactics/#등식-증명)에
넘겨 보세요. `plusSucRight`가 `suc`를 덧셈 바깥으로 옮기고,
`plusZeroRight`가 `suc` 안의 `plusNat(n, zero)`를 `n`으로 바꿉니다.

```jihoop check
import "@libmath/data/nat.jhp" { Nat, zero, suc, plusNat, plusSucRight, plusZeroRight }

theorem addOne(n: Nat) -> Path(Nat, plusNat(n, suc(zero)), suc(n)) by {
    simp only [plusSucRight, plusZeroRight]
}
```

`only` 뒤의 목록에서 `plusZeroRight`를 지우고 다시 검사해 남은 목표를 확인하세요.

## 0.2.2에서 달라진 점

[실습 창](https://jihoop-lang.github.io/libmath/?lang=ko#playground)에서 예제를
바꿔도 편집 내용이 남습니다. 브라우저의 뒤로 가기와 앞으로 가기로 작업하던
예제로 돌아가거나 오류 메시지를 선택해 해당 코드 위치로 이동할 수 있습니다.

## 0.2.1에서 달라진 점

새 스위치 예제는 함수를 실행하고 같은 코드의 성질을 증명합니다.
[검사 안내](tests.md#큐비컬-증명-파일-다시-검사하기)에서는 같은 버전의 `jproof`로
모든 입력을 살핀 증명과 등식을 바꿔 가며 만든 증명을 각각 다시 검사합니다.
기존 모듈 경로와 증명은 그대로 사용할 수 있습니다.

0.2.0에서는 [구면의 차수](algebra.md)로 π₂(S²) ≅ ℤ를 계산하고
[연결된 원 덮개 사이의 사상](covermaps.md)을 분류합니다.
[점별 왼쪽 Kan 연장](kan.md)과 [Rezk 완비화](rezk.md) 장에서는 보편 성질을 다룹니다.
이원수의 ε 계수가 [여접 복합체](cotangent.md)에서
[유도 호지 스펙트럼 열](hodge.md)의 셋째 페이지까지 어떻게 남는지도
살펴보세요.

## 모듈 찾기

[불 값의 부정](https://jihoop-lang.github.io/jihoop/docs/ko/tactics/)으로 증명을 더 연습해 보세요. 군에 익숙하면
[감김수](hit.md#감김수)에서 [기본군](algebra.md)으로 이어 가세요. 기하학이
궁금하다면 [멱영원이 있는 점](geometry.md#0이-아닌-멱영원이-있는-점)과 그
[유도 자기교차](derived.md#유도-자기교차)를 비교해 보세요.

| 주제 | 불러올 경로의 예 | 더 읽을 내용 |
| --- | --- | --- |
| [기초](../../foundations/) | `@libmath/foundations/cubical.jhp` | [경로와 유니밸런스](https://jihoop-lang.github.io/jihoop/docs/ko/cubical/), [몫](quotients.md) |
| [자료형](../../data/) | `@libmath/data/integer.jhp` | [벡터](families.md), [리스트](nested.md), [타입이 있는 구문](inductive.md) |
| [기수](../../cardinal/) | `@libmath/cardinal.jhp` | [가산성, 알레프, 베트와 극한](cardinal.md) |
| [대수학](../../algebra/) | `@libmath/algebra/group.jhp` | [군, 환, 체](algebra.md), [몫군](quotients.md) |
| [대수기하학](../../geometry/) | `@libmath/geometry.jhp` | [아이디얼, 스펙트럼과 스킴](geometry.md) |
| [근기와 축약](../../reduced.jhp) | `@libmath/reduced.jhp` | [멱영원과 몫환](affine.md) |
| [소아이디얼 분리](../../descent/) | `@libmath/descent.jhp` | [거듭제곱과 영점 집합](affine.md) |
| [아핀 좌표](../../affine/) | `@libmath/affine.jhp` | [전역 단면과 기본 열린집합](affine.md) |
| [닫힌 몰입](../../closed/) | `@libmath/closed.jhp` | [방정식과 사상의 분해](affine.md) |
| [스킴 붙이기](../../gluing/) | `@libmath/gluing.jhp` | [두 열린 몰입의 보편 성질](gluing.md) |
| [다항식 대수](../../polynomial.jhp) | `@libmath/polynomial.jhp` | [형식적 미분과 대입](differential.md) |
| [켈러 미분](../../differential/) | `@libmath/differential.jhp` | [미분, 접공간과 완전열](differential.md) |
| [코체인 복합체](../../cohomology/) | `@libmath/cohomology.jhp` | [몫과 필트레이션을 갖는 복합체](derham.md) |
| [미분형식](../../derham/) | `@libmath/derham.jhp` | [드람 코호몰로지와 호지 필트레이션](derham.md) |
| [체흐 코호몰로지](../../cech/) | `@libmath/cech.jhp` | [단면의 일치와 전체 복합체](projective.md) |
| [사영직선](../../projective/) | `@libmath/projective.jhp` | [로랑 다항식, 형식과 유수](projective.md) |
| [가군층](../../sheaves/) | `@libmath/sheaves.jhp` | [국소 기저와 복원](bundles.md) |
| [선다발](../../line/) | `@libmath/line.jhp` | [전이 함수로 붙이기](bundles.md) |
| [차트 좌표](../../charts/) | `@libmath/charts.jhp` | [전역 단면과 일치하는 다항식 쌍](bundles.md) |
| [꼬임](../../twist/) | `@libmath/twist.jhp` | [꼬임의 체흐 코호몰로지와 쌍대성](twists.md) |
| [유도 대수기하학](../../derived/) | `@libmath/derived/core.jhp` | [유도 아핀, 호모토피와 예제](derived.md) |
| [다항식 분해](../../resolution/) | `@libmath/resolution/diagonal.jhp` | [단체 다항식 대수](resolution.md) |
| [단체 가군](../../simplicial/) | `@libmath/simplicial/normalized.jhp` | [정규화 사슬과 호몰로지](cotangent.md) |
| [여접 복합체](../../cotangent/) | `@libmath/cotangent/complex.jhp` | [미분과 관계식](cotangent.md) |
| [유도 호지 스펙트럼 열](../../hodge/) | `@libmath/hodge/term.jhp` | [미분과 고차 항](hodge.md) |
| [위상수학](../../topology/) | `@libmath/topology/winding.jhp` | [원과 토러스](hit.md), [호프 타입족](hit.md#호프-타입족을-따라-정사각형-들어-올리기), [8자 공간](eight.md) |
| [범주론](../../category/) | `@libmath/category/yoneda.jhp` | [전층](yoneda.md), [모나드](monad.md) |

군, 환, 체와 몫 라이브러리를 함께 쓰려면 `@libmath/algebra.jhp`를 불러오세요.
`@libmath/commutative.jhp`에는 환 준동형, 가군, 분할 제곱 영 확장, 아이디얼,
몫환과 국소화가 들어 있습니다. `@libmath/geometry.jhp`에서도 이 모듈을
불러옵니다. 기본군과 그 계산에는 `@libmath/topology.jhp`를 쓰세요.
[표시 복합체와 군의 토서](algebra.md#군의-분류-공간) 및
[모노드로미에 의한 분류](classifying.md)에는
`@libmath/classifying.jhp`를 쓰세요. [1차 코호몰로지](classifying.md#1차-코호몰로지)는
`@libmath/firstcohomology.jhp`로 계산할 수 있습니다.
[K(A, 2)의 구성](delooping.md)에는 `@libmath/delooping.jhp`를 쓰세요.
[구면](delooping.md#구면의-2차-코호몰로지)과 [토러스의 2차 코호몰로지](delooping.md#토러스의-2차-코호몰로지)는 `@libmath/secondcohomology.jhp`로 계산합니다.
[현수의 2차 코호몰로지](delooping.md#현수의-2차-코호몰로지)는 `@libmath/suspension.jhp`로 계산합니다.
[우주 안의 루프와 이중 덮개](universe.md)에는 `@libmath/universe.jhp`를 쓰세요.
[덮개와 틀 토서](coverings.md)에는 `@libmath/coverings.jhp`를 쓰세요.
[차수로 덮개를 판정](cyclic.md#원의-자기-사상이-덮개가-되는-조건)하거나
[덱 군을 계산](cyclic.md#원-사상의-덱-변환)하거나
[원 사상을 들어 올리려면](cyclic.md#한-원-사상을-다른-원-사상을-따라-들어-올리기)
`@libmath/circlecovers.jhp`를 쓰세요.
[경로족과 보편 덮개](deck.md), [순환 덮개 사이의 경로](cyclic.md#순환-덮개-사이의-경로)에는 `@libmath/deck.jhp`를 쓰세요.
`@libmath/hit.jhp`, `@libmath/families.jhp`, `@libmath/inductive.jhp`는 예제를
귀납적 정의의 종류별로 묶습니다.

기초, 자료형, 범주론에는 각각 `@libmath/foundations.jhp`, `@libmath/data.jhp`,
`@libmath/category.jhp`를 씁니다. 이 파일들은 각 분야의 선언을
[다시 공개](https://jihoop-lang.github.io/jihoop/docs/ko/modules/#공개할-이름-정하기)합니다. 개별 모듈을 가져오면
그 모듈의 공개 이름을 쓸 수 있고 검사하는 증명도 줄어듭니다. 루프 감김수의
홀짝성을 계산하려면 루프와 그 위에 작용하는 연산을 각각 가져옵니다.

```jihoop check
import "@libmath/topology/circle.jhp" { loop }
import "@libmath/topology/loopparity.jhp" { loopParity }

theorem oneTurnIsOdd : Path(Bool, fst(loopParity)(loop), true) { refl }
```

[전체 작업량 한도](https://jihoop-lang.github.io/jihoop/docs/ko/compiler/#큐비컬-작업량-한도)는 불러온 모듈에도 적용됩니다.
`@libmath/geometry.jhp`, `@libmath/derived/core.jhp`,
`@libmath/derived/spec.jhp`, `@libmath/derived.jhp`는 각각 단독으로 기본 한도
안에서 검사할 수 있습니다. 마지막 파일에는 유도 자기교차의 전체 구성이 들어
있습니다. 개별 구성은
[유도 대수기하학 모듈 선택](derived.md#불러올-모듈-선택하기)을 참고하세요.
`proof.jhp`에 `geometry.jhp`와 `derived.jhp`가 모두 필요하면
`jihoop check --cubical-total 32000000 proof.jhp`로 이번 실행의 한도를 높일 수
있습니다.

## 기존 구성 활용하기

개념을 정의하는 모듈을 선택하세요. 예를 들어 자연수에 관한 증명에는
[nat.jhp](../../data/nat.jhp)를 불러오면 됩니다.
[natset.jhp](../../data/natset.jhp)는 같은 두 수를 잇는 두 경로가
일치한다는 증명을 추가합니다. [integer.jhp](../../data/integer.jhp)와
[intset.jhp](../../data/intset.jhp)도 같은 방식으로 나뉩니다.

| 필요한 것 | 시작할 모듈 | 활용 예 |
| --- | --- | --- |
| `One`과 `star` | [foundations/unit](../../foundations/unit.jhp) | 빈 환경과 전체 열린집합 |
| `IsProp`, `IsSet`과 부분 타입 | [foundations/sets](../../foundations/sets.jhp) | 구조, 단면과 사상 집합 |
| 집합의 곱 | [foundations/product](../../foundations/product.jhp) | Writer와 군의 직접곱 |
| 이항 연산과 그 보존 | [algebra/operation](../../algebra/operation.jhp) | 군과 환의 준동형 |
| 결합 법칙과 항등원 법칙 | [algebra/monoid](../../algebra/monoid.jhp) | Writer, 군과 환 |
| 군 준동형 | [algebra/grouphom](../../algebra/grouphom.jhp) | 환 사상과 군 동형 |
| 가군과 선형 사상 | [algebra/module](../../algebra/module.jhp) | 제곱 영 확장과 π₀의 πₙ 위 작용 |
| 선형 동형 | [algebra/moduleiso](../../algebra/moduleiso.jhp) | 유도 아핀의 호모토피 가군에 주는 좌표 |
| 연산과 법칙으로 만든 가환환 | [algebra/commlaws](../../algebra/commlaws.jhp) | 국소화와 단면환 |
| 구조를 보존하는 사상의 범주 | [category/structured](../../category/structured.jhp) | 군과 환 |
| [구조 동일성](univalence.md#구조-동일성) | [foundations/structure](../../foundations/structure.jhp) | 구조의 의존 경로가 주어진 동치 |
| [유니밸런트 범주](univalence.md#유니밸런트-범주) | [category/univalent](../../category/univalent.jhp) | 집합과 군 사이의 경로, 가역 사상의 범주와 반대 범주 |
| 환의 도표 | [category/ringcategory](../../category/ringcategory.jhp) | 단체환과 단면의 제한 |

하나의 정의를 여러 [우주 수준](https://jihoop-lang.github.io/jihoop/docs/ko/cubical/#우주-매개변수)에서 쓸 수 있습니다. 예를
들어 단면환은 `Type1`에 있고 각 점의 싹은 `Type`에 있습니다. 환 준동형에 대한 일반
정리 `mapZero`를 둘 사이의 값매김에 바로 적용할 수 있습니다.

```jihoop check
import "@libmath/algebra/ring.jhp" { ringZero }
import "@libmath/algebra/ringhom.jhp" { mapZero }
import "@libmath/geometry/ringsheaf.jhp" { RingSections, RingSheaf, ringsAt, sectionZero }
import "@libmath/geometry/sectionring.jhp" { sectionEvaluation, sectionRing }
import "@libmath/geometry/sheaf.jhp" { fiber }
import "@libmath/geometry/space.jhp" { Open, Points, Space }

theorem evaluateZero(T: Space, O: RingSheaf(T), U: Open(T), x: Points(T), u: fst(U)(x))
    -> Path(fiber(T, fst(O), x), fst(sectionZero(T, O, U))(x, u), ringZero(fst(ringsAt(T, O, x)))) {
    mapZero[RingSections(T, O, U), fiber(T, fst(O), x)](
        sectionRing(T, O, U), ringsAt(T, O, x), sectionEvaluation(T, O, U, x, u))
}
```

## 기존 증명 갱신하기

- 컴파일러와 이 라이브러리를 각각 갱신합니다. 의존성은 `jihoop update libmath`로
  바꾸고 `jihoop.lock`을 함께 커밋하세요.
- 직접 쓰는 모듈을 명시하세요. 예를 들어 벡터를 다루면서 `Int`를 쓰려면
  `data/integer.jhp`를, Writer에서 군의 곱을 쓰려면 `algebra/product.jhp`를,
  집합에서 유니밸런스 정리를 쓰려면 `foundations/univalence.jhp`를 추가합니다. 세
  경로는 모두 `@libmath/`로 시작합니다. `GroupIso`에는
  `@libmath/algebra/hom.jhp`가 필요합니다.
- `propLine`, `homUnit`, `homInverse` 등 일부 증명은 이제 불투명합니다. 경로의
  끝점은 여전히 계산됩니다. 가변 차원에서 본문을 펼치던 증명은 명시된 경로를
  사용하세요.
- `EnvUnit`, `startEnv`, `IsProp1`, `IsSet1`과 `CommRingLaws1`은 여전히
  동작합니다. 새 코드에는 `One`, `star`, `IsProp`, `IsSet`과 `CommRingLaws`를 쓸
  수 있습니다.
- 점별 증명으로 `Coordinates`를 만들었다면 `makeCoordinates`를 호출하세요. 저장된
  증명은 이제 단면 전체를 비교합니다. 줄기로 가는 사상에는 `evaluateAt`을 쓰세요.
- 중첩 쌍으로 `SimplicialRing`이나 `SimplicialHom`을 만들었다면 같은 점별 법칙을
  `makeSimplicialRing`과 `makeSimplicialHom`에 전달하세요. 법칙은 `actId`,
  `actCompose`, `simplicialNatural`로 읽습니다. 저장된 증명은 이제 환 준동형
  전체를 비교합니다.
