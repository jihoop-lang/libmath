# Rezk 완비화

범주의 두 대상은 같지 않아도 동형일 수 있습니다.
[Rezk 완비화](../../category/rezk.jhp)는 소범주 $C$를 유니밸런트 범주에
매장합니다. 그러면 $C$의 동형마다 두 대상의 상을 잇는 경로가 생기고,
서로 다른 동형은 서로 다른 경로를 줍니다.

```jihoop check
import "@libmath/category.jhp" *

theorem paths[A: Type](C: Category(A), x: A, y: A)
    -> Equiv(Iso(C, x, y), Path(Rezk(C), fst(rezkUnit(C))(x), fst(rezkUnit(C))(y))) {
    rezkPaths(C, x, y)
}
```

## 같은 두 라벨을 잇는 서로 다른 경로

불리언 집합에 `false`와 `true`라는 라벨을 각각 붙이고, 바탕 집합 사이의
모든 함수를 사상으로 취합니다. 두 라벨은 `Bool`에서 서로 다르지만 항등함수와
부정 함수가 모두 이들을 잇는 동형입니다. 부정 함수에 해당하는 경로는 각
단면의 뒤에 부정 함수를 합성합니다. 이 경로를 따라 항등 단면을 운반하면 부정 함수로
계산됩니다.

```jihoop check
import "@libmath/category.jhp" *
import "@libmath/foundations/sets.jhp" { boolSet }
import "@libmath/topology/sheets.jhp" { colorSwap }

def C: Category(Bool) { setCategory[Bool](fn _ => Bool, fn _ => boolSet) }
def swap: Iso(C, false, true) { equivSetIso((Bool, boolSet), (Bool, boolSet), colorSwap) }
def p: Path(Rezk(C), fst(rezkUnit(C))(false), fst(rezkUnit(C))(true)) {
    fst(rezkPaths(C, false, true))(swap)
}

theorem changed(b: Bool) -> Path(Bool, transport(path i => fst(fst(p(i)))(false), fn x => x)(b), !b) {
    refl
}
```

[두 라벨 예제](../../tests/rezk_labels.jhp)에서는 이 계산으로 두 경로를
구별합니다. 또한 대상 함수에 역함수가 있을 수 없음도 보입니다. 역함수가
있다면 두 라벨의 상을 잇는 경로를 `false`와 `true` 사이의 등식으로
되돌릴 수 있기 때문입니다.

## 표현 가능하다는 증거를 가진 전층

[요네다 함자](yoneda.md#요네다-매장)를 $Y$라 합시다. 대상 타입 `Rezk(C)`는
이 함자의 [본질적 상](../../category/essential.jhp)입니다.

$$
\sum_{P : \mathrm{Presheaf}(C)}
  \left\| \sum_{x : C} \mathrm{Iso}(Y(x),P) \right\|.
$$

세로 막대는 명제적 절단을 뜻합니다. 전층이 표현 가능하다는 증거만 남깁니다.
표현 대상을 실제로 선택해 저장하면 앞 예제에서 중복된 라벨도 남습니다.
`Presheaf(C)`는 `Type1`에 살지만 $C$가 소범주이면 자연변환과 그 역법칙은
`Type`에 삽니다. 그러므로 표현에 해당하는 타입에 `Trunc`를 적용할 수 있습니다.

- `rezkCompletion(C)`는 이 전층 사이의 모든 자연변환을 사상으로 취합니다.
  충만 부분범주에 속한다는 조건이 명제이므로 전층 범주의 유니밸런스에서
  `rezkUnivalent(C)`를 얻습니다.
- `rezkUnit(C)`는 $x$를 $Y(x)$로 보내며 $x$와 항등 동형으로 만든 표현을
  절단해 함께 저장합니다. `rezkFullyFaithful`은 요네다에서 따르고
  `rezkEssentiallySurjective`는 저장된 절단 증거를 돌려줍니다.
- `rezkPathAction`은 $d:x\cong y$의 경로를 따라 $h:z\to x$를 운반한 값이
  합성 $d\circ h$와 같음을 보입니다.

## 출발 범주가 이미 유니밸런트한 경우

유니밸런트 범주로 가는 함자가 충실충만하고 본질적으로 전사라고 합시다.
`weakEquivalenceCriterion`은 출발 범주의 유니밸런스와 대상 함수의
가역성 사이에 동치가 있음을 보입니다. 정방향에서는 충실충만성으로부터
경로 타입 사이의 동치를 얻습니다. 그러면 대상 함수의 각 섬유가
[명제](../../foundations/fiberpaths.jhp)이므로 절단된 표현으로부터
그 섬유의 원소를 얻을 수 있습니다.

이 결과를 완비화에 적용한 것이 `rezkCriterion`입니다. 대상 함수의 역함수를
단위 함자의 상에 적용하면 원래 대상으로 계산됩니다.

```jihoop check
import "@libmath/category.jhp" *

theorem recover[A: Type](C: Category(A), U: IsUnivalent(C), x: A) -> {
    let inverse = fst(snd(fst(rezkCriterion(C))(U)))
    Path(A, inverse(fst(rezkUnit(C))(x)), x)
} { refl }
```

## 보편 성질

Rezk 완비화의 단위 함자를 $J:C\to\widehat C$라고 쓰겠습니다.
유니밸런트 범주 $E$에 대해 $J$와의 전합성은 다음 동치입니다.

$$
J^*:\operatorname{Fun}(\widehat C,E)\simeq\operatorname{Fun}(C,E).
$$

[`@libmath/rezk.jhp`](../../rezk.jhp)를 가져오면 이 보편 성질과
[점별 왼쪽 Kan 연장](kan.md)을 함께 쓸 수 있습니다.
$E$의 두 우주 준위는 독립적으로 정할 수 있습니다. 역함수 `rezkExtend`는
표현된 대상에서 바로 계산됩니다.

```jihoop check
import "@libmath/rezk.jhp" *

theorem universal.{c, v}[A: Type, T: Type.{c}](C: Category(A), E: Category.{c, v}(T), W: IsUnivalent(E))
    -> Equiv(Functor.{1, 0, c, v}[Rezk(C), T](rezkCompletion(C), E), Functor.{0, 0, c, v}[A, T](C, E)) {
    rezkUniversal.{c, v}[A, T](C, E, W)
}

theorem extendAt.{c, v}[A: Type, T: Type.{c}](C: Category(A), E: Category.{c, v}(T),
    W: IsUnivalent(E), G: Functor.{0, 0, c, v}[A, T](C, E), x: A)
    -> Path(T, fst(rezkExtend.{c, v}[A, T](C, E, W, G))(fst(rezkUnit(C))(x)), fst(G)(x)) { refl }
```

[섬유 정리](../../category/rezkuniversal.jhp) `rezkUnique`는 각 $G:C\to E$에
대해 쌍 $(H,p)$의 타입이 축약 가능하다고 말합니다. 여기서 $p:HJ=G$입니다.
제한을 증명하는 경로까지 포함한 유일성입니다.
$H,L:\widehat C\to E$에 대해 `rezkTransformations`는 다음 동치도 줍니다.

$$
\operatorname{Nat}(H,L)\simeq\operatorname{Nat}(HJ,LJ).
$$

이때는 **표적이 임의의 범주여도 됩니다**. 앞서 본 두 라벨 범주를 표적으로
삼아도 제한 위의 자연변환은 유일하게 연장됩니다.
[같은 예제](../../tests/rezk_extension.jhp)에서는 그 범주로 돌아가는 항등
함자의 연장이 불가능하다는 사실도 증명합니다. 그런 연장이 있다면 두 라벨의
상을 잇는 경로에서 원래 라벨들을 잇는 경로를 얻게 됩니다.

## 연장과 제한의 수반 동치

입력에 따라 다음 연산을 고릅니다.

- 도식 $G:C\to E$가 있으면 `rezkUniversal`로 두 함자 타입 사이를
  오갑니다. 역함수는 `rezkExtend`입니다.
- $H,L$이 이미 $\widehat C$ 위에 정의되어 있으면 `rezkTransformations`의
  역함수로 $t:HJ\to LJ$를 $H\to L$로 올립니다. 표적 $E$는 임의의 범주입니다.
- $C$ 위의 두 도식 사이에 $t:G\to K$가 있고 표적 $E$가 유니밸런트이면
  `rezkExtendTransformation`이 두 도식과 사상을 함께 연장합니다.
  표현 $d:Y(x)\cong P$를 주면 연장된 자연변환의 성분은 $t_x$입니다.

```jihoop check
import "@libmath/rezk.jhp" *

theorem component[A: Type, T: Type](C: Category(A), E: Category(T), W: IsUnivalent(E),
    G: Functor[A, T](C, E), K: Functor[A, T](C, E), t: Transformation[A, T](C, E, G, K),
    x: A, P: Presheaf(C), d: Iso(allPresheaves(C), representable(C, x), P)) -> {
    let n = rezkExtendTransformation[A, T](C, E, W, G, K, t)
    let y = rezkPresented(C, x, P, d)
    Path(Hom(E, fst(G)(x), fst(K)(x)), fst(n)(y), fst(t)(x))
} {
    rezkExtendTransformationAt[A, T](C, E, W, G, K, t, x, P, d)
}
```

마지막 연산은 하나의 함자 $L$의 사상 작용입니다. 위 예제에서
`w = rezkAdjointEquivalence[A, T](C, E, W)`를 취합니다.
`fst(w)`는 $L$이고 `snd(w)`는 [수반 동치](../../category/rezkadjoint.jhp)
$L\dashv J^*$입니다. 단위와 여단위는 모두 가역이고 삼각 항등식을 만족합니다.
표현 $d:Y(x)\cong P$와 $H:\widehat C\to E$에 대한
[성분 계산](../../tests/rezk_components.jhp)은 다음과 같습니다.

$$
\eta_{G,x}=\mathrm{id}_{Gx},\qquad
\varepsilon_{H,P}=H(d),\qquad
\varepsilon^{-1}_{H,P}=H(d^{-1}).
$$

[두 라벨 예제](../../tests/rezk_map.jhp)에서 $G$는 모든 불리언 함수를
유지하고, $K$는 `true` 라벨에서만 부정으로 좌표를 바꿉니다.
자연변환 $G\to K$는 `false`에서 항등으로, `true`에서 부정으로 작용합니다.
`Bool` 위의 항등 함수로 같은 전층 $Y(\mathrm{true})$를 두 라벨에서 각각
표현하면 두 성분이 달라집니다. 두 표현 사이에서 $K$의 연장도 부정으로
좌표를 바꾸므로 자연성이 성립합니다.

## 대표 대상을 고르지 않아도 되는 이유

[일반 정리](../../category/weakextension.jhp)는 충실충만하고 본질적으로 전사인
임의의 $F:C\to D$에 적용됩니다. 명제 절단을 만들기 위해 $C$의 대상 타입과
$D$의 사상 타입이 작아야 합니다. $C$와 $D$의 유니밸런스는 가정하지 않습니다.

1. $y:D$에서 동형 $d:Fx\cong y$는 $D(F-,y)$의 보편 단면입니다.
   따라서 $Gx$가 가중 여극한의 꼭짓점입니다.
2. $E$가 유니밸런트이면 여극한 타입은 명제입니다.
   [`weakLanValues`](../../category/weaklan.jhp)는 절단된 표현을 이 타입으로
   제거합니다. 이렇게 얻은 점별 연장 $H$의 단위 $G\to HF$가 가역이므로
   경로 $HF=G$가 생깁니다.
3. 함자 $L$이 주어지고 $G=LF$이면 $L$ 자체가 점별 연장입니다. $d$에서의
   다리가 동형 $L(d)$이기 때문입니다. 주어진 여원뿔의 보편성은 항상 명제이므로
   [자연변환의 제한](../../category/weakrestriction.jhp)에는 $E$의 유니밸런스가
   필요 없습니다. $E$가 유니밸런트이면 두 점별 연장을 비교해 나머지 역함수
   법칙 $H=L$을 얻습니다.

같은 가정으로 [`weakAdjointEquivalence`](../../category/weakadjoint.jhp)를
얻습니다. 2단계에서 [Kan 수반](kan.md)의 단위가 가역이고, 3단계에서
제한 함자가 충실충만하므로 여단위도 가역입니다.

## 표현을 주고 계산하기

표현 $d:Y(x)\cong P$와 $e:Y(y)\cong Q$가 주어지면
[계산 법칙](../../category/rezkbeta.jhp)에 따라 $h:P\to Q$에서의 연장을
계산할 수 있습니다. 함자 $G$를 $e^{-1} h d$가 나타내는 사상에 적용하면 됩니다.
$t:HJ\to LJ$의 연장은 $P$에서 $L(d)\circ t_x\circ H(d^{-1})$로 계산됩니다.

두 라벨 예제로 돌아갑니다. 함자 $G$는 라벨을 잊고 불리언 함수는 모두 유지합니다.
$Y(\mathrm{true})$를 한 번은 항등 사상으로, 한 번은 `false`에서 오는
뒤바꿈으로 표현합니다. 두 표현 사이에서 바탕 전층의 항등 자연변환은
불리언 부정으로 작용합니다.

```jihoop check
import "@libmath/rezk.jhp" *
import "@libmath/foundations/sets.jhp" { boolSet }
import "@libmath/topology/sheets.jhp" { colorSwap }

def C: Category(Bool) { setCategory[Bool](fn _ => Bool, fn _ => boolSet) }
def X: SetObject { (Bool, boolSet) }
def swap: Iso(C, false, true) { equivSetIso(X, X, colorSwap) }
def G: Functor.{0, 0, 1, 0}[Bool, SetObject](C, allSets) {
    (fn _ => X, (fn x => fn y => fn h => h, (fn x => refl, fn x => fn y => fn z => fn f => fn g => refl)))
}

theorem change(b: Bool) -> {
    let P = representable(C, true)
    let y = rezkPresented(C, false, P, fst(yonedaIso(C, false, true))(swap))
    let H = rezkExtend.{1, 0}[Bool, SetObject](C, allSets, allSetsUnivalent, G)
    let m = mapArrow.{1, 0, 1, 0}[Rezk(C), SetObject](rezkCompletion(C), allSets, H)
    Path(Bool, m(fst(rezkUnit(C))(true), y, idNat(C, P), b), !b)
} { refl }
```

예제와 거부 사례는 `jbuild test rezk rezk-errors`로 확인합니다.
같은 버전의 `jihoop`과 `jproof`로 `jbuild test rezk-replay`를 실행하면
완비화, 두 가지 연장 성질과 계산 법칙을 독립적으로 검사합니다.
