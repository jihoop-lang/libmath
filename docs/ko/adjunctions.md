# 수반과 모나드 대수

하나의 [모나드](monad.md)를 서로 다른 함자 쌍에서 얻을 수 있습니다.
클라이슬리 범주는 계산을 나타내고 에일렌베르크–무어 범주는 그 계산을
해석하는 방법을 나타냅니다. 두 구성 모두 원래 모나드를 복원합니다.
각 jihoop 예제는 따로 검사할 수 있습니다.

## 전치와 삼각 항등식

`F : C → D`와 `G : D → C`가 있다고 합시다.
[수반](../../category/adjunction.jhp)은 두 자연변환인 단위
$\eta : \mathrm{Id} \Rightarrow GF$와 여단위
$\varepsilon : FG \Rightarrow \mathrm{Id}$를 줍니다.
삼각 항등식은 각 대상에서 단위를 넣고 여단위를 적용하면 항등 사상을
얻는다는 뜻입니다.

$$
\varepsilon_{Fx} \circ F(\eta_x) = \mathrm{id}_{Fx},
\qquad G(\varepsilon_y) \circ \eta_{Gy} = \mathrm{id}_{Gy}.
$$

두 번째 표현인 `HomAdjunction`은 `x`와 `y`에 자연스러운
$D(Fx,y)$와 $C(x,Gy)$의 동치를 줍니다. 사상 $h : Fx \to y$에
[transposeAlong](../../category/adjunction.jhp)을 적용하면
$G(h) \circ \eta_x$를 얻습니다. 역함수는 $k : x \to Gy$를
$\varepsilon_y \circ F(k)$로 보냅니다. 자연성과 삼각 항등식으로
두 왕복 법칙을 증명합니다. [반대 방향](../../category/fromhom.jhp)에서는
$\mathrm{id}_{Fx}$에 동치를 적용해 단위를 얻고
$\mathrm{id}_{Gy}$에 역함수를 적용해 여단위를 얻습니다.

[adjunctionPresentations](../../category/adjunctionpath.jhp)는 두 구성이
수반 구조 전체에서 서로 역이라는 사실을 증명합니다. 예를 들어 모든
사상의 전치가 같으면 두 자연 동치 사이에 경로가 있습니다. 동치의
역함수 자료와 자연성 증명이 각각 명제이기 때문입니다.
두 범주의 대상과 사상의 우주 수준은 모두 달라도 됩니다.

```jihoop check
import "@libmath/category.jhp" *

theorem compare[A: Type, B: Type](C: Category(A), D: Category(B),
    F: Functor[A, B](C, D), G: Functor[B, A](D, C))
    -> Equiv(Adjunction[A, B](C, D, F, G), HomAdjunction[A, B](C, D, F, G)) {
    adjunctionPresentations[A, B](C, D, F, G)
}
```

[곱과 지수](../../category/exponential.jhp)로 예를 들어 봅시다.
집합 `W`를 고정합니다. 함수 `W × X → Y`를 전치하면 `x`를 인자로
받아 각 `w`에 `(w, x)`에서의 함숫값을 대응시키는 함수를 돌려줍니다.
단위는 `w`와 `x`를 짝짓고 여단위는 `w`에서 함수의 값을 계산합니다.

```jihoop check
import "@libmath/category.jhp" *
import "@libmath/foundations/product.jhp" { Prod }
import "@libmath/foundations/sets.jhp" { boolSet }

def bit : SetObject { (Bool, boolSet) }

theorem pack(x: Bool, w: Bool)
    -> Path(Prod(Bool, Bool), fst(fst(exponentialAdjunction(bit)))(bit, x, w), (w, x)) { refl }

theorem apply(h: Bool -> Bool, w: Bool)
    -> Path(Bool, fst(fst(snd(exponentialAdjunction(bit))))(bit, (w, h)), h(w)) { refl }
```

`pack`의 `(w, x)`를 `(x, w)`로 바꿔 보세요. 두 쌍의 타입은 같지만
경로의 끝점들이 일치하지 않습니다. [테스트](../../tests/checks/adjunction.jhp)는
곱의 불리언을 뒤집는 자연변환을 단위로 쓰거나 후합성에 대한 자연성을
만족하지 않는 가역 함수족을 쓴 경우도 거부합니다.

## 보편 사상으로 왼쪽 수반 구성하기

함자 $G:D\to C$만 주어졌다고 합시다. $x:C$마다 대상 $Fx:D$와
사상 $\eta_x:x\to G(Fx)$를 택해 모든 $k:x\to Gy$가
$G(h)\circ\eta_x$로 유일하게 분해되게 합니다. 이것이
[`UniversalArrow`](../../category/universalarrow.jhp)입니다.
이 성질로 $F$가 각 사상 $f:x\to x'$에 어떻게 작용하는지도 결정됩니다.
$\eta_{x'}\circ f$를 분해해 $F(f)$를 얻고, 분해의 유일성으로
함자 법칙을 증명합니다.

```jihoop check
import "@libmath/rezk.jhp" *

theorem free[A: Type, B: Type](C: Category(A), D: Category(B), G: Functor[B, A](D, C),
    U: (x: A) -> UniversalArrow[A, B](C, D, G, x)) -> {
    let F = universalLeftAdjoint[A, B](C, D, G, U)
    Adjunction[A, B](C, D, F, G)
} { universalAdjunction[A, B](C, D, G, U) }
```

$x$에서의 단위는 처음에 준 $\eta_x$입니다. $y$에서의 여단위는
$\mathrm{id}_{Gy}$를 분해해서 얻는 사상입니다. 둘 다 직접 계산됩니다.
$F$와 자연변환인 단위가 이미 있으면 `adjunctionByUnit`이 같은 보편 성질을
바로 사용합니다.

왼쪽 수반의 [충실충만성](../../category/adjointcriterion.jhp)은 단위의
가역성과 동치입니다. 한 방향을 증명하려면 $\varepsilon_{Fx}$를
$F$를 따라 올립니다. 삼각 항등식과 자연성에 의해 이 올림이 $\eta_x$의
역 사상입니다. 쌍대적으로 오른쪽 수반이 충실충만할 필요충분조건은
여단위가 가역이라는 것입니다. `AdjointEquivalence`는 두 조건을 모두
만족하는 수반을 담습니다. `adjointUnitIso`와 `adjointCounitIso`로 두
자연동형을 얻습니다.

[집합의 범주에서 끝 범주로 가는 유일한 함자](../../tests/initial_adjunction.jhp)를
생각해 봅시다. 그 왼쪽 수반은 공집합을 고릅니다. 단위는 가역이지만
`Bool`에서 여단위의 역 사상이 존재하면 `Bool -> Empty` 함수를 얻게
됩니다. `jihoop test kan/arrows kan/initial`로 일반 구성과 예제를 검사합니다.

## 수반에서 모나드 복원하기

`F`가 `G`의 왼쪽 수반이면 [adjunctionMonad](../../category/adjunctionmonad.jhp)는
자기 함자 `GF`와 수반의 단위를 사용합니다. 곱셈 $G(\varepsilon_{Fx})$는
`GFGF` 가운데의 `FG`를 없앱니다. 두 삼각 항등식에서 단위 법칙을 얻습니다.
$\varepsilon_{Fx}$에 대한 여단위의 자연성에 `G`를 적용하면 결합 법칙을 얻습니다.

이번에는 `C` 위의 모나드 `M`에서 시작합니다.
[클라이슬리 수반](../../category/kleisliadjunction.jhp)의 `kleisliFree`는
`f`를 `η ∘ f`로 보냅니다. 오른쪽 수반 `kleisliForget`은 사상에 `bind`를
적용합니다. 양쪽 사상 집합이 모두 $C(x, T(y))$이므로 전치는 항등 함수입니다.
합성 함자는 대상에서 원래 함자와 같고, 사상에서도 오른쪽 단위 법칙에 의해 일치합니다.

[kleisliRecovery](../../category/kleislirecovery.jhp)는 두 자연변환과 모든
법칙을 포함해 수반에서 얻은 모나드와 `M` 사이에 경로를 만듭니다. 이 경로를
따라 곱셈 성분을 꺼내 봅시다. 경로를 따라 `C`의 대상이 변하지 않으므로
두 끝점의 타입이 정확히 일치합니다.

```jihoop check
import "@libmath/category.jhp" *

theorem recoverJoin[O: Type1](C: Category.{1, 0}(O), M: Monad(C), x: O)
    -> Path(Hom(C, monadObj(C, M, monadObj(C, M, x)), monadObj(C, M, x)),
        mu(C, kleisliMonad(C, M), x), mu(C, M, x)) {
    path i => mu(C, kleisliRecovery(C, M, i), x)
}
```

증명을 `refl`로 바꾸면 실패합니다. 복원한 곱셈은 항등사상을 확장하므로
함자의 항등사상 보존 법칙과 `C`의 항등 법칙을 사용해야 합니다.

## 에일렌베르크–무어 범주

모나드 `M`의 [대수](../../category/eilenbergmoore.jhp)는 대상 `x`와
다음 식을 만족하는 작용 $a : T(x) \to x$로 이루어집니다.

$$
a \circ \eta_x = \mathrm{id}_x,\qquad
a \circ \mu_x = a \circ T(a).
$$

첫 식은 순수한 값을 해석하면 그 값이 그대로 나온다는 뜻입니다. 두 번째
식은 두 층을 해석하는 두 방법이 같다고 말합니다. 대수 사이의 사상
$f : (x,a) \to (y,b)$는 $f \circ a = b \circ T(f)$를 만족합니다.
이들이 `eilenbergMoore(C, M)`의 사상입니다. `C`의 우주 준위가 `o, h`이면
대수 범주의 준위는 `max(o, h), h`입니다. 대상에는 구조 사상이 포함되며
각 사상 집합에는 사상 사이의 등식만 추가됩니다.

`x` 위의 [자유 대수](../../category/freealgebra.jhp)는 $(T(x),\mu_x)$입니다.
$f : x \to y$를 $(y,b)$로 가는 대수 사상으로 확장하려면 `f`에 `T`를
적용한 뒤 `b`로 해석합니다. 이 확장을 생성원에 제한하면 `f`를 되찾습니다.
`freeAlgebraUnique`는 생성원에 제한한 값이 같은 모든 대수 사상이 이 확장과
같다는 정리입니다.

```jihoop check
import "@libmath/category.jhp" *

theorem extension[O: Type](C: Category(O), M: Monad(C), x: O, Y: MonadAlgebra(C, M),
    f: Hom(C, x, fst(Y)))
    -> Path(Hom(C, x, fst(Y)), compose(C, x, monadObj(C, M, x), fst(Y),
        eta(C, M, x), fst(freeAlgebraLift(C, M, x, Y, f))), f) {
    freeAlgebraBeta(C, M, x, Y, f)
}

theorem recover[O: Type1](C: Category.{1, 0}(O), M: Monad(C))
    -> Path(Monad(C), eilenbergMooreMonad(C, M), M) {
    eilenbergMooreRecovery(C, M)
}
```

자유 함자와 망각 함자 사이의 수반에서 단위는 `η`입니다. 여단위는 각 대수의
작용으로 값을 해석합니다. 자유 대수에서는 이 작용이 바로 `μ`입니다.
따라서 [복원 경로](../../category/eilenbergrecovery.jhp)를 따라 대상과 사상,
단위와 곱셈의 각 성분이 모두 일정합니다.

### Writer 로그 해석하기

[Writer 대수](../../category/writeralgebra.jhp)는 로그를 모노이드 작용으로
해석합니다. 불리언 로그에서 `true`는 뒤집기 한 번을 나타내며 두 번 뒤집으면
원상태로 돌아갑니다. `writerRegular`는 이전 값에 뒤집기를 적용합니다.
`writerDiscard`는 로그를 무시합니다. 두 경우 모두 순수한 값 위의 항등 함수를
확장하지만 목표 대수가 다릅니다.

```jihoop check
import "@libmath/category.jhp" *
import "@libmath/algebra/f2.jhp" { f2Add, xor2 }
import "@libmath/algebra/monoid.jhp" { Monoid, monoidSet }
import "@libmath/data/nat.jhp" { Nat, zero }

def flips : Monoid(Bool) { fst(fst(f2Add)) }
def C : Category(Nat) { writerCategory[Bool, Bool](flips, monoidSet(flips)) }
def M : Monad(C) { writerMonad[Bool, Bool](flips, monoidSet(flips)) }

theorem applyLog(u: Bool, x: Bool)
    -> Path(Bool, fst(freeAlgebraLift(C, M, zero, writerRegular(flips), fn y => y))((u, x)), xor2(u, x)) {
    refl
}
```

`jihoop run examples/writer_algebra.jhp`를 실행한 다음 `-- on`을 덧붙여
다시 실행해 보세요. [예제](../../examples/writer_algebra.jhp)는 두 작용으로
항등 함수를 각각 확장합니다. [실패 예제](../../tests/checks/eilenberg_errors.jhp)에서는
`true`이면 무조건 전등을 켜는 작용을 거부합니다. 이 작용을 두 번 적용하면
합친 로그가 비어 있어도 전등이 항상 켜지기 때문입니다.

## 커링으로 얻는 상태 모나드

[곱과 지수 사이의 수반](../../category/exponential.jhp)은 `allSets` 위의
[stateMonad(W)](../../category/state.jhp)를 만듭니다. 이 모나드는 `X`를
`W → W × X`로 보냅니다. 첫 계산이 `(w', x)`를 돌려주면 클라이슬리 합성은
새 상태 `w'`에서 `x`를 입력으로 다음 계산을 실행합니다.
[전등 예제](../../examples/state.jhp)의 `exchange`는 새 값을 저장하고
이전 값을 돌려줍니다. `toggle`은 새 값을 뒤집고 저장해 둔 결과를 유지합니다.

```jihoop check
import "@libmath/category.jhp" *
import "@libmath/foundations/product.jhp" { Prod }
import "@libmath/foundations/sets.jhp" { boolSet }

def bit : SetObject { (Bool, boolSet) }
def lamp : Category.{1, 0}(SetObject) { kleisli(allSets, stateMonad(bit)) }
def exchange : Hom(lamp, bit, bit) { fn next => fn old => (next, old) }
def toggle : Hom(lamp, bit, bit) { fn saved => fn state => (!state, saved) }

theorem flipAfterWrite(next: Bool, old: Bool)
    -> Path(Prod(Bool, Bool),
        compose(lamp, bit, bit, bit, exchange, toggle, next, old), (!next, old)) { refl }
```

`jihoop run examples/state.jhp`와 `jihoop run examples/state.jhp -- on`을
실행해 보세요. 두 경우 모두 뒤집은 직후에는 전등이 꺼집니다. 마지막 행은
`exchange`를 두 번 실행해서 처음 상태로 되돌립니다.

## 주어진 수반과 대수 범주 비교하기

$F \dashv G$에서 얻은 모나드를 `M`이라 합시다.
[비교 함자](../../category/algebracomparison.jhp) $K : D \to C^M$는
`y`를 대수 $(Gy, G(\varepsilon_y))$로 보냅니다. 오른쪽 삼각 항등식으로
단위 법칙을 얻고 여단위 성분에 대한 자연성으로 곱셈 법칙을 얻습니다.
`comparisonOnFree`는 $K \circ F$가 자유 대수 함자와 같음을 보입니다.
대수의 작용을 잊는 망각 함자를 `U`라 하면 `comparisonForget`은
$U \circ K$가 `G`와 같음을 보입니다.

[상태 모나드](../../category/statealgebra.jhp)에서 $K(Y)$의 기저 집합은
`W → Y`입니다. 계산은 새 상태와 함수를 돌려줍니다. 대수의 작용은
새 상태에서 이 함수의 값을 구합니다.

```jihoop check
import "@libmath/category.jhp" *
import "@libmath/foundations/sets.jhp" { boolSet }

def bit : SetObject { (Bool, boolSet) }
def M : Monad(allSets) { stateMonad(bit) }
def E : Category.{1, 0}(MonadAlgebra(allSets, M)) { eilenbergMoore(allSets, M) }

theorem univalent : IsUnivalent(E) { eilenbergMooreUnivalent(allSets, M, allSetsUnivalent) }

theorem readAfterFlip : Path(Bool, algebraAction(allSets, M, stateAlgebra(bit, bit),
    fn w => (!w, fn b => b), false), true) { refl }

theorem full : FullyFaithful.{1, 0, 1, 0}[SetObject, MonadAlgebra(allSets, M)](
    allSets, E, stateComparison(bit)) {
    stateComparisonFullyFaithful(bit, false)
}
```

`stateComparisonFullyFaithful`에 초기 상태 `w₀`를 주는 이유는 무엇일까요?
대수 사상 `m : (W → X) → (W → Y)`가 주어지면 `x`를
`m(fn _ => x, w₀)`로 보내는 함수 `X → Y`를 복원합니다.
`fn w => (w₀, fn _ => h(w))`에서 작용을 보존한다는 식을 쓰면, 임의의
`h`에 이 함수를 점별로 적용한 결과가 `m(h)`임을 보일 수 있습니다.
`W`가 비어 있으면 두 불리언 상수 함수에서 같은 대수 사상을 얻습니다.
[반례](../../tests/state_comparison.jhp)에서 이 사실을 증명합니다.

### 어떤 대수를 상태 평가로 나타낼 수 있나요?

모든 상태 대수에 [표현](../../category/stateclassification.jhp)이 있습니다.
$X$에서의 작용을 $a$라 두고 $p_w(x) = a(\lambda v.\,(w,x))$라 씁니다.
두 번 쓰면 두 번째 값이 남으므로 곱셈 법칙에서 $p_v(p_w(x)) = p_w(x)$를
얻습니다. 집합 $Y$를 모든 $p_w$의 공통 고정점으로 정의합니다.
이 집합의 각 원소 $x$는 어떤 값을 써도 바뀌지 않습니다.
$X$와 $W \to Y$ 사이에는 다음 두 함수가 있습니다.

* `stateObserve`는 $x$를 $w \mapsto p_w(x)$로 보냅니다.
* `stateAssemble`은 $h$를 $a(\lambda w.\,(w,h(w)))$로 보냅니다.
  이 식에서는 각 $h(w)$의 기저 원소를 사용합니다.

두 함수가 서로 역임은 곱셈 법칙과 단위 법칙으로 보입니다.
`stateRepresentation`은 대수 동형을 줍니다.
[algebraSquarePath](../../category/univalentalgebras.jhp)는 기저 동형과
작용의 가환 사각형으로 대수 사이의 경로를 직접 만듭니다.
`stateRepresentationTransport`는 여기서 얻은 기저 집합의 경로를 따라
원소를 운반하면 `stateObserve`를 적용한 결과가 나옴을 보입니다.

```jihoop check
import "@libmath/category.jhp" *
import "@libmath/foundations/sets.jhp" { boolSet }

def bit : SetObject { (Bool, boolSet) }
def A : MonadAlgebra(allSets, stateMonad(bit)) { stateAlgebra(bit, bit) }

theorem observe(h: Bool -> Bool, v: Bool, w: Bool)
    -> Path(Bool, fst(stateObserve(bit, A, h, v))(w), h(v)) { refl }

theorem assemble(h: Bool -> Bool) -> Path(Bool -> Bool,
    stateAssemble(bit, A, fn v => stateConstant(bit, bit, h(v))), h) { refl }
```

이 표현은 $W$가 비어 있어도 성립합니다. $w_0$를 하나 고르면 모든 쓰기에
고정되는 함수를 $w_0$에서 평가하여 `stateAlgebra(W, Y)`의 매개변수 $Y$를
복원할 수 있습니다. 따라서 `stateClassification(W, w₀)`는 집합의 타입과
상태 대수의 타입 사이의 동치입니다.

작은 $W$에 대해서는 [두 판정 정리](../../category/stateinhabited.jhp)로
필요충분조건을 얻습니다. `stateComparisonCriterion`은 원소가 존재한다는
명제 `Trunc(fst(W))`와 비교 함자의 충실충만성이 동치임을 보입니다.
`stateObjectCriterion`은 같은 명제가 대상 함수의 가역성과 동치임을
보입니다. 두 역방향 증명에 공통으로 쓰는 매개변수는 $Y = \lVert W \rVert$입니다.
함수 $w \mapsto |w|$는 모든 쓰기에 고정됩니다. 대상 함수의 역을 쓰면 이
고정점에서 $Y$의 원소를 복원합니다. 충실충만성을 쓰면 입력과 무관하게
이 함수를 돌려주는 대수 사상에서 `Bool`을 $Y$로 보내는 함수를 얻습니다.

### 대수 사이의 경로

`C`가 유니밸런트 범주이면 [대수 범주](../../category/univalentalgebras.jhp)도
유니밸런트 범주입니다. 동형의 정방향 사상이 작용을 보존하면 역방향
사상도 작용을 보존합니다. 작용에 관한 가환 사각형에서 두 동형을 뒤집으면
역방향의 등식을 얻습니다. 가환 사각형은 기저 대상의 경로를 따라 작용 사이의
종속 경로를 줍니다. 망각 함자의 상에서 사상의 같음과 경로의 같음을 판별할 수
있으므로 [univalentByLift](../../category/embedding.jhp)로 양방향 합성이
항등임을 증명합니다. [슬라이스 범주](../../category/univalentslice.jhp)도 같은
논증을 사용합니다.

`setAlgebraTransport`는 집합 위의 임의의 모나드에 대해 원소의 운반을 계산합니다.
상태와 결과가 모두 불리언일 때, 결과를 부정하는 동형을 따라 `h`를 운반하면
`fn w => !h(w)`를 얻습니다. 입력을 부정하면 다른 상태를 읽게 됩니다.
[실패 예제](../../tests/checks/eilenberg_errors.jhp)에서는 이 함수를 대수 사상으로 쓰는
시도를 거부합니다.

## 자유 대수 사이의 사상으로 보는 클라이슬리 사상

클라이슬리 사상 $f : x \to M y$는 $x$와 $y$ 위의 자유 대수 사이의 사상을
정합니다. 그 기저 사상이 `bind(C, M, x, y, f)`입니다. 이 사상을 생성원에
제한하면 $f$를 복원합니다. 따라서 두 자유 대수 사이의 각 사상은 유일한
클라이슬리 사상에서 옵니다.

```jihoop check
import "@libmath/category.jhp" *

theorem embedding[O: Type](C: Category(O), M: Monad(C)) ->
    FullyFaithful[O, MonadAlgebra(C, M)](
        kleisli(C, M), eilenbergMoore(C, M), freeAlgebraEmbedding(C, M)) {
    freeAlgebraFullyFaithful(C, M)
}
```

$F \dashv G$이고 $M = GF$라고 합시다.
[클라이슬리 비교 함자](../../category/kleislicomparison.jhp)
$L : \mathrm{Kl}(M) \to D$는 $x$를 $Fx$로 보내고 $f$를
$\varepsilon_{Fy} \circ F(f)$로 보냅니다. 사상에 적용한 연산이 바로
역전치이므로 $L$은 충실충만 함자입니다.

* `kleisliComparisonFree`는 $L \circ \text{kleisliFree}$가 $F$와 같음을 보입니다.
* `kleisliComparisonForget`은 $G \circ L$이 `kleisliForget`과 같음을 보입니다.
* [kleisliFactor](../../category/kleisliadjunction.jhp)는 $f$를 순수하게
  올린 사상과 $y$에서의 클라이슬리 여단위의 합성으로 나타냅니다.
  대상에 대한 작용을 $F$로 고정하면 이 두 종류의 사상을 어디로 보내는지에
  따라 $L$이 유일하게 결정됩니다. `kleisliComparisonUnique`가 이를 증명합니다.

이제 $L$에 앞 절의 비교 함자 $K : D \to C^M$를 합성합니다.
[comparisonTriangle](../../category/kleisliembedding.jhp)은 $K \circ L$에서
`freeAlgebraEmbedding`으로 가는 함자 사이의 경로를 줍니다. 대상에서
이 경로는 상수입니다. 사상에서는 역전치에 $G$를 적용하면 `bind`가 된다는
사실을 나타냅니다.

### 클라이슬리 범주는 언제 유니밸런트 범주인가요?

클라이슬리 자유 함자는 대상을 그대로 둡니다. `C`가 유니밸런트 범주일 때
[판정 정리](../../category/univalentkleisli.jhp)는 모든 클라이슬리 동형을
`C`의 유일한 동형에서 순수하게 올릴 수 있다는 조건과 $\mathrm{Kl}(M)$이
유니밸런트 범주라는 조건이 동치임을 보입니다. 항등 모나드는 이 조건을
만족합니다. `identityKleisliUnivalent`가 그 증명입니다.

불리언 상태에서는 `exchange`가 자기 자신의 역입니다. 순수하게 올린 사상은
입력 상태를 그대로 보존합니다. 입력이 `true`이고 상태가 `false`일 때
`exchange`는 `true`를 기록합니다. 아래의 경로 `p`는 순수하게 올린 동형과
`swap`을 잇기 때문에 `false`에서 `true`로 가는 경로를 주어 모순입니다.

```jihoop check
import "@libmath/category.jhp" *
import "@libmath/foundations/decidable.jhp" { boolApart }
import "@libmath/foundations/empty.jhp" { Empty }
import "@libmath/foundations/sets.jhp" { boolSet }

def bit : SetObject { (Bool, boolSet) }
def M : Monad(allSets) { stateMonad(bit) }
def K : Category.{1, 0}(SetObject) { kleisli(allSets, M) }
def exchange : Hom(K, bit, bit) { fn next => fn old => (next, old) }
def swap : Iso(K, bit, bit) { (exchange, (exchange, (refl, refl))) }

theorem notUnivalent : IsUnivalent(K) -> Empty {
    fn U => {
        let lifts = fst(kleisliUnivalenceCriterion(allSets, M, allSetsUnivalent))(U)
        let p = snd(snd(lifts(bit, bit)))(swap)
        boolApart(false, path i => fst(fst(p(i))(true, false)))
    }
}
```

대수 범주에서 `swap`의 상은 `bit` 위의 자유 대수에 루프를 만듭니다.
[기저 집합의 경로를 따른 운반](../../tests/kleisli_swap.jhp)은 계산 `h`를
`fn w => (snd(h(w)), fst(h(w)))`로 보냅니다. 항상 `(false, true)`를
돌려주는 계산의 값이 달라지므로 이 루프는 `refl`과 다릅니다.

## 수반은 어떤 의미에서 유일한가요?

`G`와 `J`가 모두 `F`의 오른쪽 수반이라고 합시다. `G`의 여단위
$\varepsilon^G_y : FGy \to y$를 `J`와의 수반으로 전치하면
$\alpha_y : Gy \to Jy$를 얻습니다. 이 사상은
$\varepsilon^J_y \circ F(\alpha_y) = \varepsilon^G_y$를 만족하는
유일한 사상입니다. 이 성분들은 [자연동형](../../category/rightadjoint.jhp)을
이룹니다. 두 수반의 역할을 바꾸면 역동형을 얻습니다.

`C`가 [유니밸런트 범주](univalence.md#유니밸런트-범주)이면 이 자연동형은
쌍 $(G, F \dashv G)$의 타입에서 경로를 만듭니다. 앞의 식으로 여단위 사이의
종속 경로를 얻고, $\alpha_{Fx} \circ \eta^G_x = \eta^J_x$로 단위 사이의
종속 경로를 얻습니다. [rightAdjointProp](../../category/univalentadjunctions.jhp)은
두 경로를 사용해 쌍이 같음을 증명합니다. [사상의 방향을 뒤집으면](../../category/oppositeadjunction.jhp)
왼쪽 수반에 대한 쌍대 명제도 얻습니다.

```jihoop check
import "@libmath/category.jhp" *
import "@libmath/foundations/proposition.jhp" { IsProp }

theorem oneRight[A: Type, B: Type](C: Category(A), D: Category(B), U: IsUnivalent(C),
    F: Functor[A, B](C, D)) -> IsProp(RightAdjoint[A, B](C, D, F)) {
    rightAdjointProp[A, B](C, D, U, F)
}

theorem oneLeft[A: Type, B: Type](C: Category(A), D: Category(B), V: IsUnivalent(D),
    G: Functor[B, A](D, C)) -> IsProp(LeftAdjoint[A, B](C, D, G)) {
    leftAdjointProp[A, B](C, D, V, G)
}
```

두 함자를 모두 고정하면 어떻게 될까요? `Bool × -`와 `Bool → -`를 봅시다.
[입력을 뒤집는 예](../../tests/adjoint_swap.jhp)에서는 단위를
$x \mapsto (w \mapsto (\neg w, x))$로, 여단위를
$(w,h) \mapsto h(\neg w)$로 바꿉니다. 각 삼각형에서 입력을 두 번
뒤집으므로 삼각 항등식이 성립합니다. 두 단위는 `false`에서 값이 다르므로
서로 다른 수반 구조를 얻습니다. 오른쪽 수반이 변할 수 있으면 두 쌍을 잇는
경로를 첫 번째 성분에 사영해 지수 함자의 루프를 얻습니다. 이 루프를 `Bool`에서
평가한 경로를 따라 `h`를 운반하면 `fn w => h(!w)`가 됩니다. 항등 함수를
운반한 뒤 `false`에 적용하면 이 루프가 상수 경로와 다름을 알 수 있습니다.

## 수반 구조 분류하기

기준이 되는 수반 $F \dashv G$를 고정합니다. 임의의 `J`에 대해 앞에서
구한 자연동형으로 다음 [동치](../../category/adjunctioniso.jhp)를 얻습니다.

$$
\mathrm{Adjunction}(F,J) \simeq \mathrm{NaturalIso}(G,J).
$$

역함수는 각 전치 뒤에 주어진 자연동형의 성분을 합성합니다. 이 동치로
두 함자를 고정한 수반 구조의 타입이 집합이라는 `adjunctionSet`을 증명합니다.
`C`가 유니밸런트 범주이면 `adjunctionPaths`는 수반 구조와 함자 범주에서
`G`에서 `J`로 가는 경로가 동치임을 보입니다.

집합 범주에서 `F = W × -`와 `J = V → -`를 택합시다. 반대 범주에
[요네다 보조정리](yoneda.md)를 적용하면 `W → -`에서 `V → -`로 가는
모든 자연동형은 유일한 동치 `e : V ≃ W`를 앞에 합성하는 방식으로 작용합니다.
이로써 [productAdjunctions](../../category/exponentialisos.jhp)가 두 함자 사이의
모든 수반 구조를 분류합니다. `productAdjunctionBy`로 만든 구조에서 단위는
`e(v)`와 `x`를 짝짓고 여단위는 `e⁻¹(w)`에서 함숫값을 구합니다. 임의의 수반
구조에서 `productAdjunctionRead`는 아무 `x`에나 단위를 적용한 뒤 첫 좌표를
읽어 `e(v)`를 복원합니다.

`W = V = Bool`일 때는 정확히 두 가지 선택이 있습니다. 순열을 `false`에
적용한 결과로 두 선택을 구별합니다.

```jihoop check
import "@libmath/category.jhp" *
import "@libmath/foundations/equivalence.jhp" { composeEquiv }
import "@libmath/foundations/sets.jhp" { boolSet }
import "@libmath/topology/boolaut.jhp" { boolPermutation, boolPermutations }

def bit : SetObject { (Bool, boolSet) }
def choices : Equiv(ProductAdjunction(bit, bit), Bool) {
    composeEquiv[ProductAdjunction(bit, bit), Equiv(Bool, Bool), Bool](
        productAdjunctions(bit, bit), boolPermutations)
}

theorem usual : Path(Bool, fst(choices)(exponentialAdjunction(bit)), false) { refl }
theorem flip : Path(Bool, fst(choices)(productAdjunctionBy(bit, bit, boolPermutation(true))), true) { refl }
```

[매개변수 테스트](../../tests/product_adjunctions.jhp)에서는 두 원소 집합의
서로 다른 표현 사이에 수반을 구성하고, `W = One`이고 `V = Bool`일 때
수반이 존재하지 않음을 증명합니다.
