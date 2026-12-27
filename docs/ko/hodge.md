# 유도 호지 스펙트럼 열의 첫 세 페이지

이원수환의 상수항 사상 $k[\varepsilon]/(\varepsilon^2)\to k$에 대한
보통의 상대 1차 미분형식은 모두 0입니다. 그런데 [여접 복합체](cotangent.md)의
1차 호몰로지에는 이원수의 계수가 남습니다. [다항식 분해](resolution.md)의
각 단계에 상대 드람 복합체를 적용하면 같은 류가 쌍차수 $(1,-1)$에
나타납니다. 이 류는 $d_1$과 $d_2$를 차례로 거친 뒤에도 남습니다.

작은 가환환 사이의 사상 $u:R\to A$에 대해 다음과 같이 계산합니다.
줄표는 여기서 계산하지 않은 항입니다.

| 가정 | 위치 | $E_1$ | $E_2$ | $E_3$ |
| --- | --- | --- | --- | --- |
| 임의의 $u$ | $(p,0)$ | $\Omega^p_{A/R}$ | $H^p_{\mathrm{dR}}(A/R)$ | — |
| 임의의 $u$, $q>0$ | $(0,-q)$ | $0$ | $0$ | $0$ |
| $A$가 대수로서 $R[X]$의 수축상 | $(p,0)$ | $\Omega^p_{A/R}$ | $H^p_{\mathrm{dR}}(A/R)$ | $H^p_{\mathrm{dR}}(A/R)$ |
| 같은 수축상이고 $q>0$ | $(p,-q)$ | $0$ | $0$ | $0$ |
| $u$에 환 준동형인 단면이 있고 $I=\ker u$ | $(1,-1)$ | $I/I^2$ | $I/I^2$ | $I/I^2$ |

마지막 행의 첫 두 페이지에서는 주어진 단면 $A\to R$로 $A$의 작용을
정의합니다. 세 번째 페이지에서는 덧셈군의 동형을 증명합니다.
이원수환의 상수항 사상에서는 임의의 $k$에 대해 $b\varepsilon$에서
얻은 류의 좌표가 $b$입니다.

## 두 차수

$P(B)=R[U(B)]$, $P_n=P^{n+1}(A)$, $X^p_n=\Omega^p_{P_n/R}$라고
씁시다. 면 사상과 퇴화 사상은 대수 사상이 유도하는 사상을 통해
[미분형식에 작용](../../hodge/columns.jhp)하며
[외미분](../../hodge/differential.jhp)과 교환합니다.
이렇게 $R$ 위의 [단체 코체인 복합체](../../hodge/diagram.jhp)를 만듭니다.
일반적으로 $\mathrm d(a\omega)=\mathrm da\wedge\omega+a\,\mathrm d\omega$이므로
이 단계에서는 계수를 $P_n$에 그대로 둡니다.

무어 정규화 $N_q X^p=\bigcap_{i<q}\ker\partial_i$의 경계 사상은
$\partial_q$입니다. 특히 $N_0 X^p=X^p_0$입니다. 형식 차수 $p$는
오른쪽으로 갈수록 커지고 단체 호몰로지 차수 $q$의 코호몰로지 지표는
$-q$입니다. 코드에서는 두 인수가 모두 자연수이고 **`q, p` 순서**로
들어갑니다.

$$
E_1^{p,-q}=H_q(N X^p),\qquad
d_1[z]=[\mathrm dz],\qquad
E_2^{p,-q}=H^p(E_1^{\bullet,-q},d_1).
$$

[첫 페이지](../../simplicial/page.jhp)에서는 대표원 위의 공식과 $d_1^2=0$을
증명합니다. [두 번째 페이지](../../simplicial/secondpage.jhp)에는
[스칼라 작용](../../simplicial/pagemodule.jhp)도 유도됩니다.
[`derivedHodgePage`](../../tests/derivedhodge.jhp)는 표준 분해에서
각 행의 복합체를 구성합니다. 한 원소의 호몰로지류를 얻으려면
[`hodge/term.jhp`](../../hodge/term.jhp)를 불러오세요.

```jihoop check
import "@libmath/algebra/ring.jhp" { CommRing }
import "@libmath/data/nat.jhp" { Nat, zero }
import "@libmath/hodge/term.jhp" { DerivedHodgeTerm, HodgeColumn, hodgeCycleClass }
import "@libmath/resolution/algebra.jhp" { RAlgebra }

def vertex[R: Type](K: CommRing(R), A: RAlgebra(K), p: Nat,
    x: HodgeColumn(K, A, p, zero)) -> DerivedHodgeTerm(K, A, zero, p) {
    hodgeCycleClass(K, A, zero, p, x)
}
```

## q = 0인 행에서 보통 드람 복합체 얻기

증대 사상은 꼭짓점의 미분형식을 $A$의 상대 미분형식으로 보냅니다.
이 사상의 표적이 변의 경계로 나눈 몫임을 보이려면 두 끝에서 값이
일치하는 사상을 몫으로 내릴 수 있으면 됩니다. 집합 사이의 단면
$a\mapsto[a]$는 일반적으로 덧셈과 곱셈을 보존하지 않습니다.
대신 $x\in P_0$마다 양 끝이 $x$와 $[u_0(x)]$인
[변](../../resolution/polynomialedges.jhp)이 있습니다.
여기서 $u_0:P_0\to A$는 변수에 값을 대입하는 사상입니다.

형식 차수에 대한 귀납법에 [`formSymbolUniversal`](../../derham/symboliso.jhp)을
씁니다. 아벨군 $M$에 값을 갖는 가법 사상 $T:\Omega^{p+1}_{B/R}\to M$은
$f(a,x)=T(\mathrm da\wedge x)$와 일대일로 대응합니다. 이때 $f$는
각 인수에 대해 가법이고 첫 인수가 밑환에서 오면 0입니다. 또 다음
관계식을 만족합니다. 두 번째 식은 $y$의 차수가 정의될 때 적용합니다.

$$
f(ab,x)=f(b,ax)+f(a,bx),\qquad
f(a,\mathrm da\wedge y)=0.
$$

이렇게 쓰면 $M$에 $B$의 작용을 주지 않고도 곱의 미분법을 쓸 수
있습니다. 1차에서는 $\operatorname{Hom}_{\mathbb Z}(B,M)$에 값을 갖는
미분을 만든 뒤 $1$에서 평가합니다. [이원수 예제](../../tests/formsymbol.jhp)에서
표적은 이원수환 자체이고 $T(\mathrm d\varepsilon)=1$,
$T(\varepsilon\,\mathrm d\varepsilon)=0$입니다.

먼저 $a$를 들어 올린 원소 하나를 고정하고 그 퇴화 변으로 $x$에 대해
사상을 내립니다. 이어서 $a$에 대한 변을 사용해 어떤 원소로 들어 올려도
결과가 같음을 보입니다. [`formsHZero`](../../hodge/zero.jhp)는 집합
사이의 단면과 이러한 변이 주어진 임의의 증대 단체 대수에 적용됩니다.
표준 분해에서 [꼭짓점의 비교 사상](../../tests/hodgezero.jhp)은
외미분과 교환합니다. 따라서 [행 전체](../../tests/hodgerow.jhp)가
[보통 드람 복합체](derham.md)와 코체인 복합체로서 동형입니다.

## 순환을 채우는 두 가지 방법

가중치 0에서 집합 사상 $x\mapsto[x]$는 첫 위치에 퇴화 사상 하나를
더 줍니다. $\mathbf F_2$에서 [모든 변수에 1을 대입](../../tests/hodgefunctions.jhp)하면
$[0]$조차 0이 아님을 알 수 있습니다. [순환을 채우는 구성](../../simplicial/firstsection.jhp)은
$[x]-[0]$에서 시작해 보통 퇴화 사상들로 원하는 면을 마지막 위치까지
옮깁니다. 이 방법으로 함수의 양의 차수 순환마다 그 순환을 경계로 갖는
정규화 사슬을 직접 얻습니다.

```jihoop check
import "@libmath/algebra/ring.jhp" { CommRing }
import "@libmath/data/nat.jhp" { Nat, suc, zero }
import "@libmath/foundations/contractible.jhp" { IsContr }
import "@libmath/hodge/functions.jhp" { hodgeFunctionsExact }
import "@libmath/hodge/standard.jhp" { DerivedHodgeTerm }
import "@libmath/resolution/algebra.jhp" { RAlgebra }

theorem functions[R: Type](K: CommRing(R), A: RAlgebra(K), q: Nat)
    -> IsContr(DerivedHodgeTerm(K, A, suc(q), zero)) {
    hodgeFunctionsExact(K, A, q)
}
```

$P_0\to A$에 대수 사상인 단면이 있으면 마지막 위치에 퇴화 사상 하나를
더 얻습니다. 이 사상은 모든 차수의 미분형식에 작용합니다.
[대수 사상 $A\to R[X]\to A$의 합성이 항등사상일 때](../../resolution/section.jhp)
그런 단면을 만들 수 있습니다. [소멸 증명](../../hodge/free.jhp)에서 변수
타입은 임의로 택할 수 있고 비어 있어도 됩니다. 남은 행에서는 수평
방향의 드람 미분을 계속 계산해야 합니다.

```jihoop check
import "@libmath/algebra/ring.jhp" { CommRing }
import "@libmath/data/nat.jhp" { Nat, suc }
import "@libmath/foundations/contractible.jhp" { IsContr }
import "@libmath/hodge/free.jhp" { polynomialHodgeExact }
import "@libmath/hodge/standard.jhp" { DerivedHodgeTerm }
import "@libmath/resolution/algebra.jhp" { polyAlgebra }

theorem positive[R: Type](K: CommRing(R), X: Type, q: Nat, p: Nat)
    -> IsContr(DerivedHodgeTerm(K, polyAlgebra(K, X), suc(q), p)) {
    polynomialHodgeExact(K, X, q, p)
}
```

## 가중치 1에서의 여법선류

각 단체 차수에서 $\omega\mapsto 1\otimes\omega$가
[비교 사상](../../hodge/comparison.jhp)을 유도합니다.

$$
E_1^{1,-q}\longrightarrow
H_q\bigl(N(A\otimes_{P_\bullet}\Omega^1_{P_\bullet/R})\bigr)
=H_q(L_{A/R}).
$$

[0차](../../tests/hodgecompare.jhp)에서는 켈러 미분과 비교해 역을
구성합니다. 이제 $u$에 환 준동형인 단면 $h$가 있다고 합시다.
1차에서 [변으로 들어 올리는 단면](../../hodge/section.jhp)은
$\mathrm d[a]$를 $\mathrm d[c(h(a))]$로 보냅니다. 여기서 $c:R\to P_0$는
계수 사상이고 $P_1$의 대괄호는 변수를 나타냅니다. 이 단면은 퇴화
사상을 통해 $P_0$ 위에서 선형입니다. [삼각형 항등식](../../simplicial/balance.jhp)에
따르면 이 단면에서 0인 변의 코사이클을 계산할 때 계수는 증대 사상으로
보낸 값만 알면 됩니다. 이 성질로 [코사이클을 텐서곱으로 내리고](../../hodge/coefficients.jhp)
루프를 들어 올려 [1차의 역](../../tests/hodgeone.jhp)을 얻습니다.

$r\in I$이면 두 변 $\mathrm d[c(r)]$와 $\mathrm d[c(0)]$의 양 끝은
각각 $0$과 $\mathrm d[0]$으로 같습니다. 앞의 변에서 뒤의 변을 빼면
루프가 됩니다. 루프 자체를 정의하려면 $u(r)=0$만 알면 됩니다.

```jihoop check
import "@libmath/algebra/ring.jhp" { CommRing }
import "@libmath/data/nat.jhp" { Nat, suc, zero }
import "@libmath/differential/point.jhp" { PointIdeal }
import "@libmath/hodge/loop.jhp" { hodgeSymbol }
import "@libmath/hodge/standard.jhp" { DerivedHodgeTerm }
import "@libmath/resolution/algebra.jhp" { RAlgebra, algBase, algRing }

def one : Nat { suc(zero) }

def relation[R: Type](K: CommRing(R), A: RAlgebra(K),
    r: PointIdeal[fst(A), R](algRing(K, A), K, algBase(K, A)))
    -> DerivedHodgeTerm(K, A, one, one) {
    hodgeSymbol(K, A, r)
}
```

[루프의 비교 사상](../../tests/hodgesymbol.jhp)은 이 차이를
$r\bmod I^2$로 보냅니다. 환의 단면이 있으면 $E_1^{1,-1}$의 모든 류가
이 형태의 루프로 표현된다는 명제를 증명할 수 있습니다. 각 류마다
대표원을 택하는 함수는 필요하지 않습니다. 두 항 모두 $P_1$의 완전형식이므로
[나가는 미분](../../tests/hodgedifferential.jhp)은 루프에서 0입니다.
들어오는 미분의 정의역은 가중치 0의 계산으로 사라집니다.
따라서 [`hodgeSecondConormal`](../../tests/hodgesecond.jhp)은
$E_2^{1,-1}$과 $I/I^2$ 사이의 $A$-가군 동형을 주며 대표원 공식도
그대로 유지합니다. 같은 파일의 `dualHodgeCoordinates`는 $b$를 복원하고
`epsilonSurvives`는 $\mathbf F_2$에서 $\varepsilon$과 $0$의 류를 구별합니다.

## 두 번째 미분 계산하기

$M_q=N_q X^\bullet$로 쓰고 그 안에서 세로 경계가 0인 원소들을 $Z_q$라
합시다. 가로 미분 $\mathrm d$는 정규화된 경계 $\partial$와 가환합니다.
서로 이웃한 두 행에서 다음 [코사슬 복합체의 완전열](../../simplicial/verticalrows.jhp)을
얻습니다.

$$
0\longrightarrow Z_{q+1}\longrightarrow M_{q+1}
\xrightarrow{\partial} Z_q\longrightarrow E_1^{\bullet,-q}
\longrightarrow 0.
$$

[차수를 2만큼 올리는 연결 사상](../../cohomology/transgression.jhp)은
모든 쌍 $(x,y)$ 중에서 $\mathrm d x=\partial y$를 만족하는 쌍들의 군에
정의한 사상을 몫으로 내려서 만듭니다. 여핵의 원소를 들어 올릴 수 있다는
사실은 명제적 절단으로 주어지므로 모든 류에 대해 원상을 고르는 함수가
필요하지 않습니다.

$x\in Z_q^p$와 $y\in M_{q+1}^{p+1}$이 이 식을 만족하면 가환하는
미분에 대한 [부호 규약](../../cohomology/exactrows.jhp)에 따라 다음을 얻습니다.

$$
d_2:E_2^{p,-q}\longrightarrow E_2^{p+2,-q-1},
\qquad d_2[x]=[\mathrm d y].
$$

실제로 $\partial\mathrm d y=\mathrm d^2 x=0$입니다. 새 대표원은 가로
미분에 대해서도 닫혀 있으므로 다음에는 $0$을 원상으로 택할 수 있어
$d_2^2=0$입니다. [단체 복합체에서의 구성](../../simplicial/secondd.jhp)은
미분과 그 제곱이 0이라는 증명을 함께 돌려줍니다.

```jihoop check
import "@libmath/algebra/ring.jhp" { CommRing }
import "@libmath/cohomology/second.jhp" { SecondComplex }
import "@libmath/data/nat.jhp" { Nat }
import "@libmath/simplicial/firstpage.jhp" { SimplicialCochain, pageTerms, simplicialPage }
import "@libmath/simplicial/secondd.jhp" { simplicialSecond }

def secondArrows[R: Type, X: Nat -> Nat -> Type](K: CommRing(R), B: SimplicialCochain(K, X))
    -> SecondComplex[pageTerms[R, X](K, B)](simplicialPage[R, X](K, B)) {
    simplicialSecond[R, X](K, B)
}
```

**미분이 0이 아닌 예제.** 아벨군 $G$를 하나 정하고 이웃한 두 행의
모든 가로 차수에 $G^2$를 놓습니다. 가로 미분과 두 행 사이의 세로
경계를 모두 $(a,b)\mapsto(b,0)$으로 정합니다. 세로 호몰로지를 취하면
두 행 모두 각 항이 $G$이고 $d_1=0$입니다. 원소 $b$를 한 행에서
$(0,b)$로 들어 올린 다음 다른 행에서 다시 $(0,b)$를 택합니다.
계산 결과인 $(b,0)$의 좌표는 $b$입니다. 따라서 $d_2$가 동형이며
[이 예제의 증명](../../tests/second.jhp)은 정의역과 공역이 모두 $E_3$에서
사라짐을 보입니다. 이 예제는 일반적인 완전열에서 미분의 구성을 검사합니다.

## 세 번째 페이지에 남는 류

[ThirdPageTerm](../../cohomology/third.jhp)은 나가는 사상의 핵을 들어오는
사상의 상으로 나눈 몫입니다. 들어오는 화살표의 출발점이 지표 범위
밖이면 그 상을 0으로 둡니다. 특히 $(1,-1)$에서는 나가는 사상만
확인하면 됩니다.

```jihoop check
import "@libmath/algebra/group.jhp" { unit }
import "@libmath/algebra/hom.jhp" { GroupIso }
import "@libmath/cohomology/cochain.jhp" { Cochain }
import "@libmath/cohomology/second.jhp" { PageCohomology, SecondComplex, pageCohomologyGroup }
import "@libmath/cohomology/third.jhp" { ThirdPageTerm, thirdPageGroup, thirdPageIso }
import "@libmath/data/nat.jhp" { Nat, suc, zero }

def one : Nat { suc(zero) }
def two : Nat { suc(one) }

def survives[H: Nat -> Nat -> Type](E: (q: Nat) -> Cochain(H(q)), D: SecondComplex[H](E),
    closed: (x: PageCohomology[H](E, one, one)) -> {
        let m = suc(two)
        Path(PageCohomology[H](E, two, m), fst(fst(D)(one, one))(x), unit(pageCohomologyGroup[H](E, two, m)))
    }) -> GroupIso(ThirdPageTerm[H](E, D, one, one), PageCohomology[H](E, one, one),
        thirdPageGroup[H](E, D, one, one), pageCohomologyGroup[H](E, one, one)) {
    thirdPageIso[H](E, D, one, one, fn x => refl, closed)
}
```

$r\in I$를 나타내는 스칼라 루프는 단체 자체에서 이미 닫혀 있습니다.
따라서 [닫힌 대표원에 관한 보조정리](../../simplicial/secondclosed.jhp)를
적용하면 임의의 환 사상에 대해 이 류에서 $d_2$의 값이 0입니다.
분할 전사에서는 이런 류들로 해당 항 전체를 덮습니다.
[비교 사상](../../tests/hodgetransgression.jhp)은 세 번째 페이지의 류를
만들 때 사용한 각 대표원을 $E_2$에서 그대로 돌려줍니다. 여법선 좌표와
합성하면 $E_3^{1,-1}\cong I/I^2$를 얻으며 좌표도 $r\bmod I^2$로 유지됩니다.

다항식 대수의 수축상에서는 $(p,0)$에서 출발하는 미분의 도착점
$(p+2,-1)$이 이미 $E_1$에서 0입니다.
[바닥 행 판정법](../../cohomology/thirdrow.jhp)으로
[세 번째 페이지](../../tests/hodgecollapse.jhp)를 계산하면 바닥 행에서
보통 드람 코호몰로지를 얻고 나머지 행은 사라집니다.

## 표수 2의 아핀 직선

$A=R[t]$일 때 다항식 분해의 [꼭짓점](../../hodge/vertices.jhp) $[f]$와
$[f]\,\mathrm d[t]$는 각각 $f$와 $f\,\mathrm dt$로 갑니다. 대괄호는
0단계의 변수를 나타냅니다. [두 항 복합체의 좌표](../../derham/linecoordinates.jhp)를
쓰면 임의의 밑환에서 $d_1([f])=[f']\,\mathrm d[t]$가 류 사이의 등식으로 성립합니다.

```jihoop check
import "@libmath/algebra/polyline.jhp" { Univariate, polyT }
import "@libmath/algebra/polynomial.jhp" { polyRing }
import "@libmath/algebra/ring.jhp" { CommRing, ringOne }
import "@libmath/cohomology/cochain.jhp" { Cochain, cochainD }
import "@libmath/data/nat.jhp" { Nat, suc, zero }
import "@libmath/derham/linecoordinates.jhp" { AffineLineCoordinates, lineDifferentialAt }
import "@libmath/foundations/unit.jhp" { One }

theorem derivativeOfT[R: Type, X: Nat -> Type](K: CommRing(R), C: Cochain(X),
    a: Univariate(K) -> X(zero), b: Univariate(K) -> X(suc(zero)),
    e: AffineLineCoordinates[R, X](K, C, a, b)) ->
    Path(X(suc(zero)), cochainD[X](C, zero, a(polyT(K))), b(ringOne(fst(polyRing(K, One))))) {
    lineDifferentialAt[R, X](K, C, a, b, e, polyT(K))
}
```

$2=0$이면 [아핀 직선의 계산](../../tests/hodgeline.jhp)에서
$E_2^{1,0}$과 $\ker(D:R[t]\to R[t])$ 사이의 동형을 얻습니다.
$f\,\mathrm dt$의 류는 $Df$로 갑니다. 특히 $\mathbf F_2$에서
첫 번째 미분은 $t$를 0이 아닌 형식으로 보냅니다. 다음 페이지에서
$\mathrm dt$의 류는 0이고 $t\,\mathrm dt$의 좌표는 $1$입니다.
세 번째 페이지에서도 이 두 류는 구별됩니다.

## 적용 범위와 검사

위 공식은 주어진 다항식 분해를 사용합니다. 분해 선택에 대한 독립성,
유계가 아닌 전체 복합체로의 수렴, 해석적 호지 분해는 여기서 다루지
않습니다. 여러 모듈을 합치는 [통합 증명](tests.md)은
[테스트 계획](../../tests/checks/imports.jhp)에 등록된 검사 한도로 실행합니다.

```sh
jihoop test imports/derivedhodge imports/formsymbol imports/hodgezero imports/hodgerow
jihoop test imports/hodgefunctions imports/hodgefree
jihoop test imports/hodgecompare imports/hodgeone imports/hodgesymbol
jihoop test imports/hodgedifferential imports/hodgesecond imports/hodgeline
jihoop test imports/transgression imports/second imports/simplicialsecond
jihoop test imports/hodgetransgression imports/hodgecollapse
```
