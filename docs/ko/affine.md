# 아핀 좌표 복원하기

환의 원소 $a$는 $\operatorname{Spec} A$ 위의 정칙함수를 정합니다.
각 점의 줄기에서 이 함수의 값은 분수 $a/1$입니다. 이 분수들을 알면
원래의 $a$를 알아낼 수 있을까요? 모든 정칙함수를 이렇게 쓸 수 있을까요?

[국소환](geometry.md#국소환-복원하기)에서는 닫힌 점에서 싹을 읽으면 됩니다.
$A$에 0이 아닌 멱영원이 있어도 이 방법은 유효합니다. 일반적인 환에서는
어떤 소필터가 존재하는지에 관한 가정을 명시하고 복원합니다. 아래 코드
블록을 하나씩 저장해 `jihoop check --offline demo.jhp`로 검사하세요.

## 점을 쓰지 않는 자리스키 열린집합

[ZOpen](../../constructive/opens.jhp)은 근기 아이디얼로 열린집합을
표현합니다. `fst(U)(a)`는 $D(a)\le U$라는 뜻입니다. 열린집합의 타입은
`Type1`에 속하지만 포함 관계는 작은 명제입니다. 공집합에 해당하는
아이디얼은 멱영원 전체입니다. [zProduct](../../constructive/frame.jhp)는
$D(ab)$가 $D(a)$와 $D(b)$의 교집합임을 증명합니다. 아이디얼 몫으로
교집합 연산의 오른쪽 수반을 만들어 임의의 작은 합집합에 대한 분배법칙을 얻습니다.

작은 족 $g:J\to A$에 대해 [zCover](../../constructive/basis.jhp)는
$D(a)\le\bigvee_j D(g_j)$와 어떤 $n$에 대해 $a^n$이 $g$로 생성한
아이디얼에 속한다는 명제가 동치임을 보입니다. $a=1$이면
`zUnitCover`로 $1$ 자체의 소속 여부만 확인하면 됩니다. 두 정리 모두
점이나 분리 원리를 사용하지 않습니다.

[zCompact](../../constructive/compact.jhp)는 임의의 열린집합으로 이루어진
덮개에도 적용됩니다. 유한 목록 두 개를 이어 붙일 수 있으므로 유한 부분족으로
덮이는 원소들은 근기 아이디얼을 이룹니다. 유한 부분덮개의 존재는 명제적
절단으로 주어지므로 특정 목록을 선택하지 않습니다.
`jbuild test imports/zariskiframe`으로 이원수 위의 $D(ε)=\bot$ 등
예제를 확인하세요.

환 준동형 $h:A\to B$에 따른 역상은 $D(a)$를 $D(h(a))$로 보냅니다.
[zPull](../../constructive/maps.jhp)은 전체 열린집합과 두 열린집합의
교집합, 작은 합집합을 보존하고 항등 사상과 합성에 맞게 작동합니다.
[zUnitCriterion](../../constructive/restriction.jhp)은 $D(g)\le D(f)$와
$A[1/g]$에서 $f$가 가역이라는 조건을 동일시합니다. 이로부터 얻은
제한 사상 $A[1/f]\to A[1/g]$은 바탕환의 원소를 보존하며 두 전층
법칙을 만족합니다. [zPointCover](../../constructive/points.jhp)는
덮개를 소필터의 덮개로 보내고 `zRestrictAtPoints`는 분수의 제한을
기존 구조층의 제한과 비교합니다. 역방향인 `zReflectCover`는
`RadicalDetection(C)`를 명시적으로 받습니다.

### 준콤팩트 열린집합의 작은 격자

[zCompactCriterion](../../constructive/finiteopens.jhp)은 열린집합이
준콤팩트일 필요충분조건이 유한 개 기본 열린집합의 합집합으로 표현되는
것임을 보입니다. 덮개의 지표는 임의의 작은 타입입니다. 유한 표현의
존재는 명제적 절단으로 충분합니다.

[ZLattice](../../constructive/lattice.jhp)는 작은 집합입니다. 환 원소들의
목록은 각각에 대응하는 $D(f)$들의 합집합을 나타냅니다. 두 합집합이
서로를 덮으면 두 목록을 동일시합니다. 목록을 몰라도 그 동치류는 유일하므로
`zLatticeEquiv`는 선택 원리 없이 이 집합을 준콤팩트 열린집합의 부분타입과
동일시합니다. [유한 합집합과 교집합, 분배법칙](../../constructive/latticeops.jhp)으로
유계 분배격자를 이룹니다. 빈 목록은 최소 원소를 나타냅니다.
[zLatticePull](../../constructive/latticepull.jhp)은 역상과 일치하며
생성원 `zD(C, f)`를 $h(f)$에 해당하는 생성원으로 보냅니다.

순서 관계가 작은 유계 분배격자 $L$에 대해
[지지 함수](../../constructive/support.jhp) $d:A\to L$은 다음을 만족합니다.

$$
d(0)=\bot,\quad d(1)=\top,\quad
d(fg)=d(f)\wedge d(g),\quad d(f+g)\le d(f)\vee d(g).
$$

각 술어 $d(f)\le t$는 근기 아이디얼입니다. 따라서 목록에 적힌 값들의
상한은 그 동치류로 결정됩니다.
[zLatticeUniversal](../../constructive/universal.jhp)은 $d$를 확장하는 격자
준동형이 유일하게 존재함을 증명합니다. [zClassify](../../constructive/classify.jhp)는
양방향 동치를 줍니다. 작은 명제들을 함의로 정렬한 격자를 $L$로 택하면
[격자의 점](../../constructive/latticepoints.jhp)이 기존 소필터와 일치합니다.
점으로 모든 덮개를 판정할 수 있는지는 별개의 문제입니다.

`jbuild test imports/zariskilattice`로 이 대응과 모든 지지 함수가 $ε$을
최소 원소로 보낸다는 예제를 확인하세요.

### 기본 열린집합 안에서 계산하기

$A[1/f]$의 열린집합들은 [$D(f)$에 포함된 열린집합들](../../constructive/principal.jhp)과
동치입니다. 국소화 사상 $h$에 대해 열린집합 $V$는 $D(f)\wedge h^{-1}(V)$에
대응합니다. 여기서 $h^{-1}$은 근기 아이디얼의 역상입니다. 반대 방향의 사상은
`zPull`입니다. 이 동치는 `IsAway`를 만족하는 모든 표현에서 성립합니다.
[포함 관계를 양방향으로 보존](../../constructive/inside.jhp)하며 교집합과 작은 합집합을
보존하고 $D(h(a))$를 $D(fa)$로 보냅니다.

두 사상이 서로 역임을 보일 때 [zTesting](../../constructive/detection.jhp)을 씁니다.
$a$가 가역원이 되고 $U$의 원소가 모두 0이 되는 작은 환으로 가는 사상을
생각합니다. $a\in U$일 필요충분조건은 이런 환에서 항상 $1=0$이 되는 것입니다.
역방향은 $(A/U)[1/a]$ 하나로 증명할 수 있어 점에 관한 가정이 필요 없습니다.

$D(g)\le D(f)$이면 [zRestrictAway](../../constructive/nested.jhp)는 제한 사상 자체가
$g/1$에서의 국소화임을 증명합니다. 임의의 $f,g$에 대해 `zOverlapRing`은
$A[1/f][1/(g/1)]\cong A[1/(fg)]$를 주며, $A[1/f]$에서 온 모든 분수에서
그 사상은 제한 사상과 일치합니다. `jbuild test imports/zariskiprincipal`로
$D(0)$과 $D(1)$을 포함한 예제를 검사할 수 있습니다.

## 거듭제곱이 아이디얼에 들어가는 조건

점 $p$는 분모로 쓸 수 있는 원소들을 소필터로 기록합니다.
따라서 $p\in D(f)$는 $f$를 분모로 쓸 수 있다는 뜻입니다. 어떤
거듭제곱 $f^n$이 아이디얼 $I$에 속하면 $D(f)$의 모든 점에서 $I$의
원소 하나를 분모로 쓸 수 있습니다. 특히 이 아이디얼의 영점 집합 $V(I)$에서
$f$가 사라집니다.

이 방향과 $V(I)=V(\sqrt I)$는 구성적으로 증명합니다.
작은 타입에 값을 갖는 아이디얼에 대해 역방향을 증명할 때는 작은
명제의 배중률과 **$A$의 원소들에 대한 정렬 순서**를 받습니다.
[분리 정리](../../descent/separation.jhp)는 $f$의 거듭제곱을
하나도 포함하지 않는 아이디얼을 같은 성질의 소아이디얼로 확장합니다.
그 여집합인 소필터는 $D(f)$와 $V(I)$에 모두 속하는 점이 됩니다.

```jihoop check
import "@libmath/descent.jhp" *

theorem zeros[A: Type](C: CommRing(A), em: ExcludedMiddle, w: WellOrder(A),
    P: A -> Type, I: Ideal(C, P), f: A) ->
    Equiv(Radical(C, P, f), VanishesOn(C, P, f)) {
    radicalOfLocus(C, em, w, P, I, f)
}
```

## 전역 함수와 기본 열린집합

단면 $s$를 고정합니다. 환의 원소 $r$ 중에서 $rs$가 환의 원소로 표현되는
것들을 모으면 아이디얼이 됩니다. [분모를 모으는 논증](../../affine/recovery.jhp)으로
이 아이디얼이 모든 점의 소필터와 만남을 보입니다. $f=1$에 위 조건을
적용하면 아이디얼에 $1$이 들어가므로 $s$ 자체가 환의 원소에서 옵니다.
소멸자를 이용하면 이 원소가 유일하다는 것도 알 수 있습니다.

여기서는 아이디얼 소속 조건에 `Type1`에 사는 단면들의 등식이 들어갑니다.
[`RadicalDetection(C)`](../../affine/radical.jhp)는 이런 큰 술어도
다룹니다. 거듭제곱의 존재는 명제를 증명할 때만 사용합니다.
`orderedRadicalDetection`은 앞서 쓴 두 가정에 `PropositionalResizing`을
더해 이 원리를 증명합니다. 이 가정은 `Type1`의 명제를 동치인 작은 명제로
나타낼 수 있게 해 줍니다. 검사기가 전역으로 가정하는 원리는 없습니다.

```jihoop check
import "@libmath/affine.jhp" *

def functions[A: Type](C: CommRing(A), em: ExcludedMiddle, w: WellOrder(A),
    resize: PropositionalResizing) ->
    RingEquiv(A, Global(affineSpace(C)), C, globalRing(affineSpace(C))) {
    orderedAffineSections(C, em, w, resize)
}

def onBasic[A: Type](C: CommRing(A), h: RadicalDetection(C), f: A) ->
    RingEquiv(Away(C, f), PrincipalSections(C, f), awayRing(C, f), principalSectionRing(C, f)) {
    principalSectionEquiv(C, h, f)
}
```

두 번째 동치는 $A[1/f]$와 $\Gamma(D(f),\mathcal O)$를 동일시합니다.
[제한 사상](../../affine/principalrestriction.jhp)은 항등과 합성을
보존합니다. $D(fg)\subseteq D(f)$에서 분수가 $a/f^n\mapsto ag^n/(fg)^n$으로
바뀐다는 식은 별도 가정 없이 [단면에서 직접](../../affine/principalproduct.jhp)
증명됩니다.

## 사상의 방향이 바뀌는 이유

$\operatorname{Spec} A$에서 $\operatorname{Spec} B$로 가는 사상이 주어지면
각 좌표 $b/1$을 전역 함수로 당겨 오고 이를 $A$의 원소로 복원합니다.
따라서 출발점에서만 복원이 필요합니다. `RecoversGlobals`는 환에서 전역
함수로 가는 표준 사상에 양방향 역함수가 있다는 조건입니다.

```jihoop check
import "@libmath/affine/maps.jhp" { RecoversGlobals, affineMapsEquiv }
import "@libmath/algebra/ring.jhp" { CommRing }
import "@libmath/algebra/ringhom.jhp" { RingHom }
import "@libmath/geometry/scheme.jhp" { SchemeMorphism, affineScheme }

def readMaps[A: Type, B: Type](C: CommRing(A), D: CommRing(B), c: RecoversGlobals(C)) ->
    Equiv(RingHom(B, A, D, C), SchemeMorphism(affineScheme(C), affineScheme(D))) {
    affineMapsEquiv[B, A](D, C, c)
}
```

양쪽 모두에서 좌표를 복원할 수 있으면 [`affineMapIsoCriterion`](../../affine/mapsiso.jhp)으로
주어진 사상이 동형인지 판정할 수 있습니다. 복원 자료가 있는 환들의
범주에서는 [`recoveredSpecFullyFaithful`](../../affine/mapsfunctor.jhp)이
반변 함자의 충실충만성을 증명합니다. [밑환을 고정한 경우](../../affine/mapspoints.jhp)
아핀 공간의 $A$값 점은 $A$의 원소를 좌표로 갖는 튜플입니다. 예를 들어
$\mathbb F_2\times\mathbb F_2$에서 아핀 직선의 값은
[네 개](../../tests/affinemapspoints.jhp)이며 두 사영은 각각 한 비트를 읽습니다.

### 좌표환 사이의 경로

좌표를 복원할 수 있는 두 환 $R$과 $S$를 잡습니다. 전역 단면의 우주가
환의 원소보다 한 단계 높아도 `RecoversGlobals`의 두 증명은 경로로
이어집니다. 따라서 이런 환들의 충만 부분범주는 환 범주의 유니밸런스을
물려받습니다. 스펙트럼 함자의 충실충만성을 적용하면
[`recoveredSpecPaths`](../../affine/univalence.jhp)를 얻습니다.

$$
(R = S) \simeq \operatorname{Iso}(\operatorname{Spec} S, \operatorname{Spec} R)
$$

왼쪽 경로에는 좌표 복원 증명도 포함됩니다. 오른쪽의 동형을 경로로
바꾼 다음 이 경로를 따라 좌표를 운반하면 전역 단면을 당겨온 결과와
같습니다. 이 등식을 `recoveredSpecAction`이 증명합니다.

$R = \mathbb F_2 \times \mathbb F_2$에서는
[`twoGlobalRecovery`](../../geometry/twosections.jhp)가 두 좌표를 따로
읽습니다. 이 환의 자기동형은 항등과 두 인수의 교환뿐입니다. 따라서
이 예에서는 첫 번째 점의 상만 알면 **스킴 자기동형 전체**가 결정됩니다.

```jihoop check
import "@libmath/affine/twoautomorphisms.jhp" { twoPointAutomorphisms }
import "@libmath/geometry/isomorphism.jhp" { SchemeIso }
import "@libmath/geometry/twopoints.jhp" { sideOf, twoPoint }
import "@libmath/geometry/twosections.jhp" { twoScheme }

def Aut : Type1 { SchemeIso(twoScheme, twoScheme) }

theorem classify(d: Aut) -> Path(Aut,
    fst(twoPointAutomorphisms)(sideOf(fst(fst(d))(twoPoint(false)))), d) {
    snd(snd(snd(twoPointAutomorphisms)))(d)
}
```

불리언 값이 `false`이면 항등을, `true`이면 교환을 고릅니다.
[`twoPointAction`](../../affine/twoautomorphisms.jhp)은 각 점의 상을
계산합니다. [좌표 계산 예제](../../tests/affine_univalence.jhp)에서는
교환을 루프로 바꾸고 $(a,b)$를 운반해 $(b,a)$를 얻습니다.

### 두 점 스킴의 자기동형군

임의의 소아이디얼 $p$를 고릅니다. 각 스킴 자기동형을 $p$에서 평가하면
자기동형의 집합과 두 점 사이에 동치가 생깁니다. $p$를 $q$로 보내려면 두
점의 라벨에 배타적 논리합을 취하고 그 값에 해당하는 순열을 적용합니다.
[`twoPointEvaluation`](../../affine/twopointgroup.jhp)은 줄기의 사상까지
복원하는 양방향 역법칙을 증명합니다.

자기동형군은 $\mathbb F_2$의 덧셈군과 동형입니다. `twoPointGroupIso`의
정방향 사상은 비트를 순열로 보내고 역함수는 첫 소아이디얼의 상을 읽습니다.
`twoPointExt`는 이 점에서의 곱 법칙을 스킴 동형 사이의 등식으로 확장합니다.

```jihoop check
import "@libmath/affine/twoautomorphisms.jhp" { twoPointCode }
import "@libmath/affine/twopointgroup.jhp" { twoPointEvaluation, twoPointGroup, twoPointGroupIso }
import "@libmath/algebra/f2.jhp" { xor2 }
import "@libmath/algebra/group.jhp" { mul }
import "@libmath/geometry/isomorphism.jhp" { SchemeIso }
import "@libmath/geometry/twopoints.jhp" { twoSpec }
import "@libmath/geometry/twosections.jhp" { twoScheme }

def Aut : Type1 { SchemeIso(twoScheme, twoScheme) }

theorem evaluate(p: twoSpec) -> Equiv(Aut, twoSpec) { twoPointEvaluation(p) }

theorem composeCodes(d: Aut, e: Aut)
    -> Path(Bool, twoPointCode(mul(twoPointGroup, d, e)), xor2(twoPointCode(d), twoPointCode(e))) {
    snd(fst(snd(twoPointGroupIso)))(d, e)
}
```

[군 테스트](../../tests/twopointgroup.jhp)에서는 모든 자기동형의 제곱이
항등임을 증명합니다. 전체 계산은 `jbuild test categorical/two-group`으로
확인합니다. 같은 버전의 `jihoop`과 `jproof`로
`jbuild test categorical-replay/two-group spectrum-replay`를 실행하면
소아이디얼에 대한 작용, 양방향 점 사상의 합성, 전역 좌표의 운반을 독립적으로
검사합니다. 일반적인 좌표 운반을 검사하려면 큐비컬 증명서에서 서로 다른
바인더 아래의 항을 공유할 수 있어야 합니다.

## 방정식으로 닫힌 부분스킴 정의하기

$A$의 아이디얼 $I$로 몫을 취하면 닫힌 몰입
$\operatorname{Spec}(A/I)\to\operatorname{Spec} A$가 생깁니다.
그 상은 부분공간 위상을 갖는 $V(I)$이고 줄기 사이의 사상은 전사입니다.
$\operatorname{Spec} A$로 가는 사상이 이 닫힌 부분스킴을 거칠 필요충분조건은
$I$의 원소를 모두 당겨 왔을 때 **영단면**이 되는 것입니다.
이 보편 성질은 임의의 국소환 달린 공간을 출발점으로 삼을 수 있습니다.

```jihoop check
import "@libmath/closed.jhp" *

def solutions[A: Type](C: CommRing(A), P: A -> Type, I: Ideal(C, P), X: LocallyRingedSpace) ->
    Equiv(LRMorphism(X, affineSpace(quotientRing(C, P, I))), SolutionMaps(C, P, X)) {
    closedUniversal(C, P, I, X)
}
```

### 이차곡면을 보존하는 전단 변환

임의의 가환환에서 $Q=xz-y^2$로 놓고 $t$를 네 번째 좌표로 둡니다.
다음 다항식 전단 변환은 $Q$를 보존합니다.

$$
(x,y,z,t)\longmapsto(x+t(2y+tz),\ y+tz,\ z,\ t)
$$

새로 생기는 $2tyz+t^2z^2$가 $(y+tz)^2$을
전개할 때 생기는 항들과 상쇄되기 때문입니다. 앞의 두 좌표에서
매개변수 $t$를 $-t$로 바꾸면 역변환을 얻습니다. 두 항등식은
표수가 2일 때도 성립합니다.

[반사 증명](algebra.md#식을-정규화해-항등식-증명하기)으로 다음 대입을
검사하면 증서가 반사 경로로 계산됩니다. 결론은 다항식환 안의 경로입니다.

```jihoop check
import "@libmath/affine/shearcoordinates.jhp" *
import "@libmath/algebra/polynomialreflection.jhp" { substitutionProof }
import "@libmath/algebra/ring.jhp" { CommRing }

theorem invariant[R: Type](K: CommRing(R)) -> Path(ShearRing(K),
    fst(fst(shearAutomorphism(K)))(quadricPolynomial(K)), quadricPolynomial(K)) {
    substitutionProof(K, ShearCoordinate, shearLabel, shear, quadricForm, quadricForm, refl)
}
```

[`polynomialAutomorphism`](../../algebra/polynomialreflection.jhp)은
두 방향의 합성이 각 변수를 고정하는지 검사합니다. 상수는 정의상
고정되므로 다항식 귀납법으로 환 전체에서 두 역법칙을 얻습니다.
[`shearFixesGlobal`](../../affine/shear.jhp)은 전역 단면 $Q$를
당겨온 결과가 다시 $Q$임을 증명합니다.

같은 전단 변환을 두 번 적용하면 $x$에는 $(2t)(2y+2tz)$가,
$y$에는 $(2t)z$가 더해집니다.
[`shearInvolution`](../../affine/shearcoordinates.jhp)은 가정 $t+t=0$의
양변에 각각 $2y+2tz$와 $z$를 곱해 모든 좌표가 원래대로 돌아옴을
증명합니다. $\mathbb F_2$에서는 $t$가 어느 값이든 가정이 성립합니다.

$V(Q)$의 [닫힌 몰입](../../closed/principal.jhp)은 $(Q)$로 몫을
취해 얻습니다. 변환이 생성원을 고정하므로
[몫환의 동형](../../algebra/principaliso.jhp)이 유도됩니다.
[`hypersurfaceSchemeIso`](../../closed/hypersurface.jhp)는
이 환 동형에서 닫힌 부분 스킴의 동형을 만듭니다.
[`quadricShearSquare`](../../closed/shear.jhp)는 $V(Q)$에 제한한
변환 뒤에 포함 사상을 합성하는 것과 먼저 포함한 뒤 전체 공간에서
변환하는 것이 같음을 증명합니다. 두 스킴 사상 사이의 이 경로에는
단면과 줄기 위의 작용도 포함됩니다.

라이브러리 루트에서 `jihoop run examples/shear.jhp`를 실행하면
$t=1$일 때 $\mathbb F_2$ 위의 여덟 점을 확인할 수 있습니다.
$(0,0,1)$은 $(1,1,1)$로 이동합니다. 두 점 중 두 번째 점만 $D(x)$에 들어가므로
[제한한 사상과 항등 사상을 구별](../../tests/quadric_shear.jhp)할 수 있습니다.

## 점만 보면 놓치는 정보

멱영원을 모두 없애도 두 스펙트럼은 위상동형입니다. 배중률도 필요 없습니다.
특히 제곱이 0인 변수 $\varepsilon$을 추가해도 밑공간의 위상은 그대로입니다.

```jihoop check
import "@libmath/descent.jhp" *
import "@libmath/affine/infinitesimal.jhp" { dualSchemeObstruction }
import "@libmath/algebra/dualextension.jhp" { dualExtension }
import "@libmath/algebra/localring.jhp" { IsLocal }
import "@libmath/algebra/radical.jhp" { IsReduced }
import "@libmath/geometry/isomorphism.jhp" { SchemeIso }
import "@libmath/geometry/scheme.jhp" { affineScheme }

def reduction[A: Type](C: CommRing(A)) ->
    Homeomorphism(zariski(reducedRing(C)), zariski(C)) { reducedHomeomorphism(C) }

theorem different[A: Type](C: CommRing(A), c: IsLocal(C), h: IsReduced(C)) ->
    SchemeIso(affineScheme(C), affineScheme(dualExtension(C))) -> Empty {
    dualSchemeObstruction(C, c, h)
}
```

$A$가 축약 국소환이면 전역 함수환을 복원해 두 스킴을 구별할 수 있습니다.
$\mathbb F_2$ 위의 [두꺼운 점](../../tests/reducedspec.jhp)에는 0이 아닌 단면
$\varepsilon$이 있습니다. 모든 점이 $V(\varepsilon)$에 속해도 항등사상은
$\varepsilon$으로 정의한 [부분스킴을 거칠 수 없습니다](../../tests/closeduniversal.jhp).
방정식을 단면에서 검사해야 하는 이유입니다.

다음으로 [아핀 차트를 붙여](gluing.md) 스킴을 만듭니다. 고전적인 배경은
Stacks Project의 [아핀 스킴](https://stacks.math.columbia.edu/tag/01HR)과
[아핀 스킴으로 가는 사상](https://stacks.math.columbia.edu/tag/01I1)을 참고하세요.
