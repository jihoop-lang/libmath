# 점별 왼쪽 Kan 연장

두 함자 $F:C\to D$와 $G:C\to E$가 주어졌을 때 왼쪽 Kan 연장은 함자
$H:D\to E$와 자연변환 $\eta:G\to H F$로 이뤄집니다. 모든 자연변환
$G\to L F$는 $\eta$를 거쳐 유일한 자연변환 $H\to L$로 분해되어야 합니다.
여기서는 $H$의 값을 대상마다 하나씩 구성합니다.
[Rezk 완비화](rezk.md)의 단위 함자를 따라 도식을 연장할 때도 이 방법을 씁니다.

## 전층을 가중치로 하는 여극한

도식 $G:C\to E$를 단지 표현 가능하다고만 알려진 모든 전층으로 연장하려면
대표 대상을 고르지 않고도 함숫값을 결정할 수 있어야 합니다.
꼭짓점이 $t:E$인 [가중 여원뿔](../../category/weighted.jhp)은 각 단면
$h:P(x)$마다 사상 $\ell_x(h):Gx\to t$를 갖습니다.
$f:x\to y$와 $h:P(y)$에 대해 다음 등식이 성립합니다.

$$
\ell_x(P(f)(h)) = \ell_y(h) \circ G(f).
$$

`WeightedColimit`은 꼭짓점, 여원뿔, 그리고 다른 모든 여원뿔로 가는
매개 사상이 유일하게 존재한다는 증명으로 이뤄집니다. `colimitMap`으로
매개 사상을 얻고 `colimitBeta`로 각 다리와의 합성을 계산합니다.
여극한에서 출발하는 두 사상을 비교할 때는 `colimitExt`를 씁니다.

$P=Y(z)$일 때 꼭짓점은 $Gz$이고 $f:x\to z$에 대응하는 다리는 $G(f)$입니다.
다른 여원뿔로 가는 매개 사상은 그 여원뿔을 $z$의 항등 사상에서 평가하면
얻을 수 있습니다.

```jihoop check
import "@libmath/category.jhp" *

theorem evaluate[A: Type, T: Type](C: Category(A), E: Category(T), G: Functor[A, T](C, E),
    z: A, t: T, l: WeightedCocone[A, T](C, E, G, representable(C, z), t)) -> {
    let K = representableColimit[A, T](C, E, G, z)
    Path(Hom(E, fst(G)(z), t),
        colimitMap[A, T](C, E, G, representable(C, z), K, t, l), fst(l)(z, catId(C, z)))
} { refl }
```

더 일반적으로 [보편 단면](../../category/representablecolimits.jhp)
$q:P(z)$는 동치 $C(x,z)\simeq P(x)$로 단면을 분류합니다.
이때 `universalColimit`이 만드는 매개 사상은 $q$에서의 평가로 계산됩니다.
$P$와 두 범주의 대상 타입, 두 사상 타입의 우주 준위는 서로 독립적입니다.

두 여극한 사이에는 항상 동형 `colimitIso`가 있습니다. $E$가 유니밸런트이면
[`weightedColimitProp`](../../category/univalentcolimits.jhp)이 이 동형으로부터
여극한 전체의 경로를 구성합니다. 따라서 여극한 타입으로 명제 절단을 제거할 수
있습니다. [두 라벨 반례](../../tests/weighted_labels.jhp)는 여기서 유니밸런스가
하는 역할을 보여 줍니다. 양쪽 라벨 모두 같은 보편 여원뿔의 꼭짓점이 될 수
있으나 두 라벨 사이에는 경로가 없습니다.

## 여극한의 모임에서 함자 만들기

$y:D$마다 [`kanWeight`](../../category/kan.jhp)가 전층
$P_y(x)=D(Fx,y)$를 줍니다. 각 $P_y$를 가중치로 하는 $G$의 여극한을
`LanValues`에 담습니다. $E$에 다른 여극한이 존재한다고 가정할 필요는
없습니다. 주어진 여원뿔의 다리를 $k_y(x,h):Gx\to H(y)$로 쓰겠습니다.

사상 $r:y\to z$가 주어지면 각 단면 $h:Fx\to y$ 뒤에 $r$을 합성합니다.
이렇게 얻은 다리 $k_z(x,r\circ h)$로 가중치가 $P_y$인 여원뿔을 만듭니다.
그 매개 사상을 $H(r)$로 정의하면 `lanMapBeta`가 다음 등식을 줍니다.

$$
H(r)\circ k_y(x,h) = k_z(x,r\circ h)
$$

매개 사상의 유일성으로 [`pointwiseLan`](../../category/pointwiselan.jhp)의
두 함자 법칙을 증명합니다. $x$에서의 [단위](../../category/kan.jhp)는
$k_{Fx}(x,\mathrm{id}_{Fx})$입니다.

## 보편 성질

각 $L:D\to E$에 대해 `kanRestrict`는 $s:H\to L$을 $(sF)\circ\eta$로
보냅니다. [`IsLeftKanExtension`](../../category/kanextension.jhp)은
바로 이 함수가 동치일 것을 요구합니다. 그 역함수
[`lanLift`](../../category/kanlift.jhp)는 $t:G\to LF$를 다리 $L(h)\circ t_x$에
대한 매개 사상들로 보냅니다. 자연성 사각형의 두 경로가 모든 다리에서
일치하므로 매개 사상들은 자연변환을 이룹니다.
여기에는 유니밸런스 가정이 필요 없습니다.

```jihoop check
import "@libmath/category.jhp" *

theorem extend[A: Type, B: Type, T: Type](C: Category(A), D: Category(B), E: Category(T),
    F: Functor[A, B](C, D), G: Functor[A, T](C, E), K: LanValues[A, B, T](C, D, E, F, G),
    L: Functor[B, T](D, E)) -> {
    let H = pointwiseLan[A, B, T](C, D, E, F, G, K)
    let R = composeFunctor[A, B, T](C, D, E, F, L)
    Equiv(Transformation[B, T](D, E, H, L), Transformation[A, T](C, E, G, R))
} {
    let H = pointwiseLan[A, B, T](C, D, E, F, G, K)
    let k = pointwiseLanProof[A, B, T](C, D, E, F, G, K)
    lanTransformations[A, B, T](C, D, E, F, G, H, k, L)
}
```

[일반 정리](../../tests/kan.jhp)에서는 세 범주의 대상과 사상에 해당하는
여섯 우주 준위를 각각 독립적으로 지정할 수 있습니다.

## 전합성의 왼쪽 수반

$G$를 고정하면 `lanLift`로 주어진 자연변환 하나를 분해할 수 있습니다.
서로 다른 도식 사이의 사상도 연장하려면 **모든** $G$에 대해
[왼쪽 Kan 연장](../../category/kanadjunction.jhp) `K(G)`를 택합니다.
각 `K(G)`는 $L(G)$, 단위 $\eta_G$, 위의 보편 성질로 구성됩니다.
단위는 $G$에서 전합성 $F^*$로 가는 [보편 사상](adjunctions.md)입니다.
그래서 `lanFunctor`는 $t:G\to J$를 받아 $\eta_J\circ t$를 $\eta_G$를
통해 분해합니다. 분해의 유일성으로 두 함자 법칙이 따라옵니다.
$K(G)$ 사이의 호환 조건을 따로 줄 필요가 없습니다.

`kanAdjunction`은 수반 $L\dashv F^*$를 줍니다. 이제 사상 공간의 동치는
$G$와 비교 함자 $H:D\to E$ 양쪽에 대해 자연스럽습니다. 모든 $G$와
$y$에 대한 여극한 `V(G,y)`가 있으면 `pointwiseAdjunction`을 바로 씁니다.

```jihoop check
import "@libmath/rezk.jhp" *

theorem assemble[A: Type, B: Type, T: Type](C: Category(A), D: Category(B), E: Category(T),
    F: Functor[A, B](C, D), V: (G: Functor[A, T](C, E)) -> LanValues[A, B, T](C, D, E, F, G)) -> {
    let X = functorCategory[A, T](C, E)
    let Y = functorCategory[B, T](D, E)
    let K = pointwiseExtensions[A, B, T](C, D, E, F, V)
    let L = lanFunctor[A, B, T](C, D, E, F, K)
    let P = precomposition[A, B, T](C, D, E, F)
    Adjunction[Functor[A, T](C, E), Functor[B, T](D, E)](X, Y, L, P)
} {
    pointwiseAdjunction[A, B, T](C, D, E, F, V)
}
```

$h:Fx\to y$에 해당하는 다리를 $k^G_y(x,h)$라고 씁시다.
[`lanTransformationBeta`와 `kanCounitBeta`](../../category/kanaction.jhp)를
쓰면 다리 위에서 다음과 같이 계산됩니다.

$$
L(t)_y\circ k^G_y(x,h) = k^J_y(x,h)\circ t_x,\qquad
\varepsilon_{H,y}\circ k^{HF}_y(x,h) = H(h).
$$

즉 `lanTransformation`은 $h$를 그대로 두고 입력 도식을 바꿉니다.
여단위는 함자 $H$를 $h$에 적용해 다리를 평가합니다.

## 단위가 가역인 경우

다리 하나로 보편 성질 전체를 판정할 수 있습니다. 보편 단면 $q:P(z)$가
주어지면 [`universalColimitCriterion`](../../category/representablecolimits.jhp)은
여원뿔 $k$의 여극한 법칙과 $k_z(q)$의 가역성이 동치임을 보여 줍니다.
$k$를 $Gz$에서의 여극한과 비교하면 그 비교 사상은 평가에 의해
$k_z(q)$입니다. 역으로 이 다리의 역 사상을 이용하면 다른 모든 여원뿔로
가는 유일한 매개 사상을 얻습니다.

$F$가 충실충만하고 $d:Fz\cong y$이면 $d$는 $P_y$의 보편 단면입니다.
제한 사상이 $f:x\to z$를 $d\circ F(f)$로 보내기 때문입니다.
$F$의 적용과 $d$의 후합성이 모두 동치입니다. 이제 $d$로 $Fz$의 항등
사상을 택하면 그 다리는 정확히 $\eta_z$이므로 단위가 자연동형입니다.

```jihoop check
import "@libmath/category.jhp" *
import "@libmath/category/fullyfaithfullan.jhp" { lanUnitIso }

theorem compare[A: Type, B: Type, T: Type](C: Category(A), D: Category(B), E: Category(T),
    F: Functor[A, B](C, D), G: Functor[A, T](C, E), full: FullyFaithful[A, B](C, D, F),
    H: Functor[B, T](D, E), K: PointwiseLan[A, B, T](C, D, E, F, G, H))
    -> NaturalIso[A, T](C, E, G, composeFunctor[A, B, T](C, D, E, F, H)) {
    lanUnitIso[A, B, T](C, D, E, F, G, full, H, K)
}
```

같은 도식의 [두 점별 연장](../../category/lancomparison.jhp)에 대해
`lanComparison`은 여극한의 비교 사상들을 자연동형으로 조립합니다.
표적이 유니밸런트이면 `lanComparisonPath`가 이 자연동형을 함자의 등식으로
바꿉니다. $F$가 충실충만한 경우 `lanSection`은 $HF$와 $G$의 등식을 줍니다.

## 연장 함자의 충실충만성

선택한 각 연장의 단위가 가역이면 연장 함자 자체가
[충실충만합니다](../../category/kanfaithful.jhp). 도식 $G,J$ 사이에서
수반에 따라 $L(G)\to L(J)$를 옮기면 $G\to L(J)F$를 얻습니다. 이 사상
뒤에 $\eta_J^{-1}$를 합성하면 원래 자연변환 $G\to J$가 복원됩니다.

`lanFullyFaithful`에는 Kan 연장의 모임과 각 단위가 가역이라는 증명을
줍니다. 충실충만한 $F$를 따른 점별 연장에서는 `pointwiseInvertibleUnit`이
이 증명을 줍니다. 전합성까지 충실충만하면 [여단위 판정법](adjunctions.md)으로
나머지 역 사상을 얻습니다. `pointwiseAdjointEquivalence`는 연장 함자
$L$과 수반 동치 $L\dashv F^*$를 함께 돌려줍니다.
[Rezk 완비화](rezk.md)는 두 조건을 모두 만족합니다.

## 한 점에서 집합 연장하기

$F$가 $D$의 대상 $d$를 고르고 $G$가 집합 $X$를 고른다고 합시다.
$y$에서의 [연장](../../category/copower.jhp)은 각 $h:d\to y$마다 $X$의
복사본을 하나씩 가집니다. 즉 $H(y)=D(d,y)\times X$입니다. 이 연장의
보편 성질은 매개변수를 가진 공변 [요네다 보조정리](yoneda.md)입니다.

$$
\operatorname{Nat}(H,L)\simeq (X\to L(d)).
$$

$u:X\to L(d)$의 연장은 $(h,x)$를 $L(h)(u(x))$로 보냅니다.
아래에서는 $D$로 집합의 범주를, $L$로 항등 함자를, $u$로 불리언
부정 함수를 택했습니다. 연장은 입력을 먼저 뒤집은 뒤 $h$를 적용합니다.

```jihoop check
import "@libmath/category.jhp" *
import "@libmath/foundations/sets.jhp" { boolSet }

def X: SetObject { (Bool, boolSet) }
def E: Category.{1, 0}(SetObject) { allSets }
def I: Functor.{1, 0, 1, 0}[SetObject, SetObject](E, E) { idFunctor.{1, 0}[SetObject](E) }

theorem flipFirst(Y: SetObject, h: Bool -> fst(Y), b: Bool) -> {
    let e = copowerYoneda.{1, 0}[SetObject](E, X, X, I)
    let t = fst(snd(snd(e)))(fn x => !x)
    Path(fst(Y), fst(t)(Y, (h, b)), h(!b))
} { refl }
```

이 [예제](../../tests/copower.jhp)는 단위 $x\mapsto(\mathrm{id},x)$에
역함수가 없다는 것도 증명합니다. 예를 들어 첫 좌표는 불리언 상수 함수가
될 수 없습니다.

[수반 전체](../../tests/copower_adjunction.jhp)를 만들 때는
`copowerDiagramValues`로 끝 범주 위의 모든 도식에 대해 여극한을 구합니다.
불리언 예제에서 부정의 연장은 $(h,b)$를 $(h,\neg b)$로 보냅니다.
단위는 $b$를 $(\mathrm{id},b)$로 보내고 항등 함자에서의 여단위는
$(h,b)$를 $h(b)$로 평가합니다. 부정의 연장 뒤에 이 여단위를 합성하면
앞의 `flipFirst`가 나옵니다.

성공과 거부 예제는 `jbuild test weighted kan rezk-errors`로 확인합니다.
같은 버전의 `jihoop`과 `jproof`를 사용해
`jbuild test weighted-replay kan-replay`를 실행하면 증명을 독립적으로 검사합니다.
