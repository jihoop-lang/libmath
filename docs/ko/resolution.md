# 단체 다항식 대수

$R$-대수 $A$의 바탕 집합의 각 원소 $x$에 대해 변수 $[x]$ 하나를 두고
$P(A)=R[U(A)]$라고 씁니다. 표준 다항식 분해의 $n$차 항은 $P^{n+1}(A)$입니다.
단체 대수 $A_\bullet$에 적용하면 대각선 $P^{n+1}(A_n)$을 얻습니다.
변수의 열거나 동등성 판정은 필요하지 않습니다.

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
