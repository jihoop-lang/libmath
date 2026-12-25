# 단체 다항식 대수

$R$-대수 $A$의 바탕 집합의 각 원소 $x$에 대해 변수 $[x]$ 하나를 두고
$P(A)=R[U(A)]$라고 씁니다. 표준 다항식 분해의 $n$차 항은 $P^{n+1}(A)$입니다.
단체 대수 $A_\bullet$에 적용하면 대각선 $P^{n+1}(A_n)$을 얻습니다.
변수들을 열거하거나 등호를 판정할 필요가 없습니다.

[freeSimplicialRing](../../resolution/diagonal.jhp)은 보통 대수 $A$에서
단체환을 구성합니다. 단체 대수의 경우 상수환 $R$에서 오는 사상과
[diagram.jhp](../../resolution/diagram.jhp)의 `asSimplicialAlgebra`를
사용한 뒤 `freeDiagonal`을 적용합니다. 결과에는 밑환에서 오는 사상이
남아 있습니다. `forgetAlgebra`로 [바탕 단체환](derived.md)을 얻습니다.

## 단체 연산의 구성

[반복 다항식 대수](../../resolution/tower.jhp)는 $P^{n+1}(A)$부터
$A$까지 $n+2$개 단계로 이루어집니다. 한 단계 올라가는 집합의 함수는
$x$를 $[x]$로 보냅니다. 변수에 임의의 값을 배정하면 자유대수의 보편
성질에 따라 유일한 대수 준동형으로 확장됩니다.

[단체 연산](../../derived/simplex.jhp)은 양 끝점을 고정하는 단조 사상으로
절단점에 작용합니다. [단계와의 대응](../../resolution/levels.jhp)은 이 두
끝점을 보존합니다. 주어진 $A\to B$에서 시작해 한 단계씩
[사상을 들어 올립니다](../../resolution/lift.jhp). 이웃한 두 절단점의 상이
같으면 새 변수를 평가합니다. 상이 두 칸 떨어져 있으면 값을 두 번 연속
변수로 넣습니다.

[towerUnique](../../resolution/unique.jhp)는 밑에서 사상을 비교한 뒤
생성원에서 비교합니다. 이 방법으로 대수도 함께 바뀌는 경우를 포함해
모든 연산에 대한 [항등과 합성 법칙](../../resolution/action.jhp)을
증명합니다. 단체 $R$-대수의 사상은 [resolveMap](../../resolution/functor.jhp)을
유도합니다. 차수별 항등과 합성 법칙은 `polynomialMapId`와
`polynomialMapCompose`입니다.

[처음 두 차수와 함자성](../../tests/freediagonal.jhp)은
`jbuild test imports/freediagonal`로 검사하세요.

[생성원에서의 공식](../../resolution/brackets.jhp)은 $d_0[x]=x$와
$d_{i+1}[x]=[d_i x]$입니다. 가장 아래에서는 평가 사상을 씁니다.
이 공식으로 [여접 복합체](cotangent.md)의 경계 사상을 계산합니다.
평가 사상에 [대수 준동형인 단면](../../resolution/section.jhp)이 있으면
마지막에 추가한 퇴화 사상이 미분 가군에도 작용합니다.
이 사상으로 [유도 호지 스펙트럼 열](hodge.md)에서 단체 차수가 양수인
순환을 모든 형식 차수에서 채울 수 있습니다.

## 증대 사상이 약동치인 이유

[평가 사상](../../resolution/augmentation.jhp)은 모든 단계의 다항식을
평가합니다. 단면은 각 원소를 그에 대응하는 중첩 변수로 보냅니다.
평가한 뒤 단면을 적용하는 합성은 바탕 단체 집합에서 항등 사상과
호모토픽합니다. 절단점 $i$에서 [수축](../../resolution/contraction.jhp)은
단계의 사상 $j\mapsto\max(i,j)$를 적용한 뒤 빠진 괄호를 다시 붙입니다.
단조 사상은 두 값의 최댓값을 보존하므로 모든 단체 연산과 호환됩니다.

단면은 영점을 보존하지 않을 수 있습니다. 단체 집합의 사상 $s$에 대해
[pointFunction](../../derived/based.jhp)은 $x$를 $s(x)-s(0)$으로 보냅니다.
영점을 보존하는 함수 $f$가 [호모토피류 위에 함수를 유도하는 이유](../../derived/basedpi.jhp)를
살펴봅시다. 정규화된 사슬 $z$가 $d_{n+1}z=y-x$를 만족한다고 합시다.
마지막 퇴화 사상을 써서 $t=s_n x$로 놓으면 $f(t+z)-f(t)$의 앞쪽 면은
모두 0이고 마지막 면은 $f(y)-f(x)$입니다. 이 계산은 0차에서도 성립합니다.
[프리즘 증명](../../derived/homotopypi.jhp)에서는 영점에서의 값을 빼고
다시 시작 사상을 뺍니다. 이렇게 얻은 프리즘 항들의 교대합이 두 끝값의
차이를 경계로 갖는 사슬입니다.

[weakRetraction](../../derived/retraction.jhp)은 호모토피류 위에서 양쪽
역함수 법칙을 증명합니다. 단체 대수에는 [diagonalWeak](../../resolution/weak.jhp)를,
상수환 위의 단체환에는 `weakOverConstants`를, 보통 대수에는
`freeAugmentationWeak`를 적용하세요. [resolveWeak](../../resolution/invariance.jhp)는
자연성과 셋 중 둘의 성질로 원래 사상이 약동치일 필요충분조건이
`resolveMap`으로 얻은 사상이 약동치임을 증명합니다.
[두 종류의 입력](../../tests/freeweak.jhp)은 `jbuild test imports/freeweak`로
검사하세요.

## 엄밀한 푸시아웃

[tensorDiagram](../../tensor/diagram.jhp)은 단체환의 도표 $A\leftarrow R\to B$에서
차수마다 주어진 환의 푸시아웃을 모아 단체환을 만듭니다. 밑환도 차수에 따라
달라질 수 있습니다. [diagramPushout](../../tensor/universal.jhp)은 엄밀한 단체환
사상에 대한 보편 성질을 증명합니다. [tensorHom](../../tensor/change.jhp)은 도표
사상에 작용합니다. 유도 텐서곱이 약동치에 대해 불변인지는 별도로 증명해야 합니다.
