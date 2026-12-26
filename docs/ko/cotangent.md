# 여접 복합체

가환환 사이의 사상 $p:R\to A$를 생각합시다. 여접 복합체 $L_{A/R}$에는
미분과 그 사이의 관계가 함께 담깁니다. 예를 들어 이원수환에서 상수항을
취하는 사상 $k[\varepsilon]/(\varepsilon^2)\to k$에 대해 다음을 얻습니다.

| 차수 | 호몰로지 | 계산 |
| --- | --- | --- |
| 0 | $0$ | $k$의 모든 원소를 밑환으로 들어 올릴 수 있으므로 상대 미분은 0입니다. |
| 1 | $k$ | 순환 $\mathrm d[b\varepsilon]-\mathrm d[0]$의 좌표는 $b$입니다. |

[1차 계산](../../tests/cotangentdual.jhp)은 임의의 작은 가환환 $k$에서
성립합니다. 특히 $\mathbf F_2$에서 $b=1$인 순환은 경계로 나눈 뒤에도
0이 아닙니다. 화살표를 뒤집으면 문제가 달라집니다. 포함 사상
$k\to k[\varepsilon]/(\varepsilon^2)$의 경우는
[0차 예제](../../tests/cotangentzero.jhp)에서 볼 수 있습니다.

## A-가군의 사슬 복합체

다항식 대수 $P(B)=R[U(B)]$는 $B$의 각 원소에 변수 하나를 부여합니다.
[표준 다항식 분해](resolution.md) $P_n=P^{n+1}(A)$를 사용합니다.
$\epsilon_n:P_n\to A$를 평가 사상이라 합시다. 각 차수에서 다음 가군을 취합니다.

$$
X_n=A\otimes_{P_n}\Omega^1_{P_n/R}.
$$

[증대 사상에서의 미분형식](../../cotangent/forms.jhp)은 이 스칼라 확장을
구현합니다. $A$ 위의 사상 $f:P_n\to P_m$은 $1\otimes\mathrm dx$를
$1\otimes\mathrm d(f(x))$로 보냅니다.
[합성 법칙의 증명](../../cotangent/simplicial.jhp)에는 증대 사상이 각 원소에서
일치한다는 사실만 필요합니다. 다항식 대수에서는 각 $1\otimes\mathrm d[x]$의
값을 임의로 지정하면 [formsAtFree](../../cotangent/basis.jhp)에 의해
이 가군에서 나가는 선형 사상이 유일하게 정해집니다.

[정규화 복합체](../../simplicial/normalized.jhp)는 $N_0=X_0$으로 두고
$n>0$이면 $N_n=\bigcap_{i<n}\ker d_i$로 둡니다. 마지막 면 $d_n$을
그대로 경계 사상으로 사용합니다. [호몰로지](../../simplicial/homology.jhp)는
들어오는 경계 사상의 공역을 **순환 가군**으로 잡고 그 여핵을 취한 것입니다.
상에 속한다는 조건에 명제적 절단을 쓰므로 대표원을 고를 필요가 없습니다.

| [complex.jhp](../../cotangent/complex.jhp)의 이름 | 뜻 |
| --- | --- |
| `CotangentLevels(K, A, n)` | 정규화하기 전의 $X_n$ |
| `CotangentTerms(K, A, n)` | $N_n$ |
| `cotangentComplex(K, A)` | 가군, 경계 사상과 두 번 합성하면 0이 된다는 증명 |
| `CotangentH(K, A, n)`와 `cotangentHModule(K, A, n)` | 호몰로지와 그 위의 $A$-가군 구조 |

여기서 `K`는 $R$의 환 구조입니다. `RAlgebra(K)` 타입의 값 `A`는
공역의 타입, 환 구조와 사상 $p$를 묶습니다.

## 0차 호몰로지와 켈러 미분

꼭짓점에서 정의한 선형 사상이 경계를 0으로 보낼 필요충분조건은 각 변의
두 면을 같은 값으로 보내는 것입니다. 실제로 변 $e$를 $e-s_0d_0e$로
바꾸면 경계가 $d_1e-d_0e$인 [정규화된 변](../../simplicial/vertices.jhp)이
됩니다. $x\in P_0$일 때 $[x]\in P_1$의 두 끝점은 $x$와
$[\epsilon_0(x)]$입니다. 두 끝점에서 값이 같은 $P_0$ 위의 미분은
[$A$ 위의 미분으로 내려갑니다](../../cotangent/descent.jhp).
이로써 $H_0(L_{A/R})\cong\Omega^1_{A/R}$를 얻습니다.
[cotangentHZeroD](../../cotangent/zero.jhp)는 이 동형이
$\mathrm d[a]$를 $\mathrm da$로 보낸다는 정리입니다.

```jihoop check
import "@libmath/algebra/ring.jhp" { CommRing }
import "@libmath/cotangent/complex.jhp" { CotangentH, cotangentHModule }
import "@libmath/cotangent/descent.jhp" { AlgForms, algFormsModule }
import "@libmath/cotangent/zero.jhp" { cotangentHZero }
import "@libmath/data/nat.jhp" { zero }
import "@libmath/algebra/moduleiso.jhp" { ModuleIso }
import "@libmath/resolution/algebra.jhp" { RAlgebra, algRing }

def compare[R: Type](K: CommRing(R), A: RAlgebra(K)) ->
    ModuleIso[fst(A), CotangentH(K, A, zero), AlgForms(K, A)](
        algRing(K, A), cotangentHModule(K, A, zero), algFormsModule(K, A)) {
    cotangentHZero(K, A)
}
```

[quotientHZero](../../cotangent/quotient.jhp)는 $p$가 전사라는 가정만으로
이 가군이 축약 가능함을 증명합니다. 주어진 미분이 0이라는 사실은 명제이므로
원상을 구체적으로 선택할 필요가 없습니다.

## 분할 전사의 1차 호몰로지

$I=\ker p$로 놓고 $r\in I$에 대응하는 $P_0$의 상수를 $c(r)$라고 씁시다.
$X_1$의 두 원소 $\mathrm d[c(r)]$과 $\mathrm d[c(0)]$은 첫 면이 모두
0이고 마지막 면이 모두 $\mathrm d[0]\in X_0$입니다. $[0]$도 변수이므로
그 미분은 0이 아닐 수 있습니다. 두 원소의 차는 임의의 $p$에 대해
[순환](../../cotangent/cycles.jhp)을 이룹니다.

```jihoop check
import "@libmath/algebra/ring.jhp" { CommRing }
import "@libmath/cotangent/complex.jhp" { CotangentH }
import "@libmath/cotangent/cycles.jhp" { conormalSymbol }
import "@libmath/data/nat.jhp" { suc, zero }
import "@libmath/differential/point.jhp" { PointIdeal }
import "@libmath/resolution/algebra.jhp" { RAlgebra, algBase, algRing }

def relation[R: Type](K: CommRing(R), A: RAlgebra(K),
    r: PointIdeal[fst(A), R](algRing(K, A), K, algBase(K, A))) ->
    CotangentH(K, A, suc(zero)) {
    conormalSymbol(K, A, r)
}
```

이제 환 준동형 $h:A\to R$가 있고 $ph=1_A$라고 합시다.
그러면 $H_1(L_{A/R})\cong I/I^2$인 $A$-가군 동형이 존재하고 위 순환의
동치류는 $r\bmod I^2$로 갑니다. 이 비교에 단면 $h$를 사용합니다.

1. [변으로 1차 호몰로지를 표현합니다](../../simplicial/first.jhp).
   각 꼭짓점 $\mathrm d[y]$를 첫 면이 0인 변 $\mathrm d[c(h(y))]$로
   들어 올립니다. 이 변들을 0으로 보내고 모든 삼각형에 대해
   $f(d_1w)=f(d_2w)+f(d_0w)$를 요구합니다.
   [퇴화 삼각형](../../simplicial/triangles.jhp) 두 개를 차례로 빼면
   정규화된 경계에서 이 조건을 확인하는 것으로 충분합니다.
2. 다항식 생성원에서 [면 사상을 계산합니다](../../cotangent/faces.jhp).
   $D(w)=f(1\otimes\mathrm dw)$, $\lambda(x)=D([x])$로 놓으면
   위 관계식은 $w\in P_1$에 대해 $\lambda(d_0w)=\lambda(d_1w)+D(w)$가
   됩니다. 여기서 $\lambda$ 안의 면 사상은 다항식에 작용합니다.
3. $\delta(r)=\lambda(c(r))$로 [미분을 복원합니다](../../cotangent/lower.jhp).
   $[y]\mapsto h(y)$를 대입하면 $\lambda$의 모든 값이 $\delta$로부터
   정해집니다. 거꾸로 점에서의 미분이 주어지면
   [두 올림의 차](../../cotangent/difference.jhp)로
   [삼각형 관계식](../../cotangent/raise.jhp)을 얻습니다. 이런 미분을
   표현하는 가군은 [점에서의 여접 가군](differential.md) $I/I^2$입니다.

[비교 정리의 증명](../../tests/cotangentone.jhp)은
[cotangentFirstPresentation](../../cotangent/one.jhp)과
[compareConormal](../../cotangent/conormal.jhp)을 연결하고 각 $r\in I$에서
동형의 값을 확인합니다. 정칙열 가정은 필요하지 않습니다.

[유도 호지 스펙트럼 열](hodge.md)에서는 분해의 원래 계수를 유지합니다.
$\omega\mapsto 1\otimes\omega$로 유도한 사상에 의해 이 차수의 가중치 1인
항도 같은 여법선 가군과 동형입니다.

## 다항식 대수

$R$-대수 사상 $A\to R[X]\to A$의 합성이 항등 사상이라고 합시다.
변수를 들어 올려 [대수 준동형인 단면](../../resolution/section.jhp)
$s:A\to P(A)$를 얻습니다. $s$에 $P^{n+1}$을 적용하면
$P_n\to P_{n+1}$인 사상이 생깁니다. 이 사상 뒤에 마지막 면을 적용하면
원래 원소로 돌아옵니다. 다른 면들은 차수를 하나 낮춘 사상과
[교환합니다](../../resolution/extrafaces.jhp). 이 사상을 미분하면 양의 차수
순환을 그 순환이 경계인 [정규화된 사슬](../../simplicial/filling.jhp)로
보냅니다. 따라서 호몰로지를 취하기 전에 이미 경계 사상의 선형 단면을 얻습니다.

```jihoop check
import "@libmath/algebra/ring.jhp" { CommRing }
import "@libmath/cotangent/complex.jhp" { CotangentH }
import "@libmath/cotangent/free.jhp" { polynomialCotangentExact }
import "@libmath/data/nat.jhp" { Nat, suc }
import "@libmath/foundations/contractible.jhp" { IsContr }
import "@libmath/resolution/algebra.jhp" { polyAlgebra }

theorem positive[R: Type](K: CommRing(R), X: Type, n: Nat) ->
    IsContr(CotangentH(K, polyAlgebra(K, X), suc(n))) {
    polynomialCotangentExact(K, X, n)
}
```

변수 타입은 비어 있거나 무한해도 되며 등호를 판정할 필요도 없습니다.
여기서는 위에서 구성한 표준 모형을 계산했습니다. 임의의 다른 분해로 모형을
바꾸는 데에는 별도의 불변성 증명이 필요합니다.

## 증명 검사

저장소 최상위 디렉터리에서 다음 명령으로 검사하세요. 1차 계산의 통합
검사에서는 여러 모듈을 함께 사용하므로 전체 검사 한도를 높입니다.

```sh
jbuild test imports/simplicialmodule imports/simplicialfirst
jbuild test imports/cotangent imports/cotangentzero imports/cotangentfree
jbuild test imports/cotangentrelations imports/cotangentone imports/cotangentdual
```
