# 모나드와 클라이슬리 합성

[Writer 예제](../../examples/monad.jhp)에서는 버튼을 누를 때마다 두 가지를
돌려줍니다. 값은 상태를 뒤집은 횟수가 홀수인지 나타내고, 로그는 전등에 내릴 명령을
담습니다. 먼저 꺼진 전등으로, 그다음에는 켜진 전등으로 실행해 보세요.

```sh
jihoop check category/monad.jhp
jihoop check category/kleisli.jhp
jihoop run examples/monad.jhp
jihoop run examples/monad.jhp -- on
```

처음 실행한 결과입니다.

```text
start off
buttons      lamp  flips
on   flip    off   odd
flip on      on    odd
flip flip    off   even
on   off     off   even
```

첫 두 줄에서 상태를 뒤집은 횟수는 같습니다. 하지만 전등을 켠 뒤 뒤집으면 꺼지고,
뒤집은 뒤 켜면 켜지므로 로그가 다릅니다. 두 번 뒤집으면 처음 상태로 돌아갑니다.
그래서 인자를 주면 세 번째 줄의 결과가 바뀝니다.

아래 예제는 각각 독립된 파일입니다. 하나를 `demo.jhp`로 저장하고
`jihoop check demo.jhp`를 실행해 보세요.

## 단위와 곱

[범주](yoneda.md#화살표와-제한) `C : Category.{o, h}(O)`의 대상과
사상은 서로 다른 우주에 있어도 됩니다. 같은 두 우주 준위를 쓰는
[Monad(C)](../../category/monad.jhp)는 자기 함자 `T : C → C`, 두
자연변환과 세 가지 법칙을 한데 묶습니다. 단위 `η : Id ⇒ T`는 값을 `T` 한 겹으로
감쌉니다. 곱 `μ : T ∘ T ⇒ T`는 두 겹을 한 겹으로 합칩니다. `x`에서의 성분은 각각
`eta(C, M, x)`와 `mu(C, M, x)`입니다.

모든 사상 `f : x → y`에 대해 자연성으로 다음 식이 성립합니다.

$$
\begin{aligned}
T(f)\circ\eta_x &= \eta_y\circ f,\\
T(f)\circ\mu_x &= \mu_y\circ T(T(f)).
\end{aligned}
$$

[Transformation](../../category/functor.jhp)은 성분들의 모임과 자연성
증명을 쌍으로 묶습니다. 첫 번째 식은 단위의 가환 사각형을 나타냅니다.
`unitSquare`는 `x`에서 `T(y)`로 가는 두 합성이 같음을 보입니다.

각 경로를 따라가는 순서가 `compose`의 인자 순서입니다. jihoop에서
`compose(C, x, y, z, f, g)`는 `g ∘ f`를 뜻합니다.

```jihoop check
import "@libmath/category/category.jhp" { Category, Hom, compose }
import "@libmath/category/monad.jhp" { Monad, eta, monadMap, monadObj, monadUnit }

theorem unitSquare[O: Type](C: Category(O), M: Monad(C), x: O, y: O, f: Hom(C, x, y))
    -> Path(Hom(C, x, monadObj(C, M, y)),
        compose(C, x, monadObj(C, M, x), monadObj(C, M, y), eta(C, M, x), monadMap(C, M, x, y, f)),
        compose(C, x, y, monadObj(C, M, y), f, eta(C, M, y))) {
    snd(monadUnit(C, M))(x, y, f)
}
```

두 번째 사각형의 증명은 `snd(monadMultiplication(C, M))(x, y, f)`입니다. 세 법칙은
각 대상에서 사상 사이의 경로로 주어집니다.

| 증명 | 등식 | 뜻 |
| --- | --- | --- |
| `monadLeftUnit` | μ(x) ∘ η(T x) = id(T x) | 바깥에 한 겹을 더하고 합치면 원래대로 돌아옵니다. |
| `monadRightUnit` | μ(x) ∘ T(η(x)) = id(T x) | 안쪽에 한 겹을 더하고 합치면 원래대로 돌아옵니다. |
| `monadAssoc` | μ(x) ∘ μ(T x) = μ(x) ∘ T(μ(x)) | 세 겹을 어느 쪽부터 합쳐도 결과가 같습니다. |

항등 모나드의 두 자연변환은 모든 성분이 항등사상입니다. 두 단위 법칙은 범주의 항등
법칙으로 증명합니다. 결합 법칙의 양변은 처음부터 같은 합성입니다.

```jihoop check
import "@libmath/category/category.jhp" { Category, Hom, catId }
import "@libmath/category/monad.jhp" { eta, identityMonad }

theorem trivialUnit[O: Type](C: Category(O), x: O)
    -> Path(Hom(C, x, x), eta(C, identityMonad(C), x), catId(C, x)) { refl }
```

## 곱에서 bind로

계산 `f : x → T y`의 [클라이슬리 확장](../../category/kleisli.jhp)
`bind(C, M, x, y, f)`는 사상 `f* = μᵧ ∘ T(f) : T x → T y`입니다. `f`에 함자를
적용하면 한 겹이 더 생기고 곱으로 두 겹을 합칩니다.

| 증명 | 등식 |
| --- | --- |
| `unitBind` | f* ∘ ηₓ = f |
| `bindUnit` | (ηₓ)* = id(T x) |
| `bindBind` | g* ∘ f* = (g* ∘ f)* |

첫 번째 증명은 자연성으로 단위와 `f`의 순서를 바꾼 뒤 `monadLeftUnit`을
적용합니다. 두 번째는 `monadRightUnit`입니다. 세 번째에서는 먼저 `muBind`가 곱의
자연성과 `monadAssoc`를 이용해 `g* ∘ μᵧ = (g*)*`를 보입니다. 여기에 함자성을
적용하면 됩니다.

범주 `kleisli(C, M)`의 대상은 `C`와 같습니다. `x`에서 `y`로 가는 사상은 계산
`x → T y`이고 항등사상은 `ηₓ`이며, `f` 다음에 `g`를 합성하면 `g* ∘ f`입니다. 세
확장 법칙으로 범주의 법칙을 증명합니다. 예를 들어 다음 경로는 `f` 앞에 항등 계산을
넣어도 결과가 같음을 보입니다.

```jihoop check
import "@libmath/category/category.jhp" { Category, Hom, compose }
import "@libmath/category/kleisli.jhp" { kleisli, unitBind }
import "@libmath/category/monad.jhp" { Monad, eta, monadObj }

theorem start[O: Type](C: Category(O), M: Monad(C), x: O, y: O, f: Hom(C, x, monadObj(C, M, y)))
    -> Path(Hom(C, x, monadObj(C, M, y)),
        compose(kleisli(C, M), x, x, y, eta(C, M, x), f), f) {
    unitBind(C, M, x, y, f)
}
```

## 임의의 모노이드로 만드는 Writer

곱 `·`와 항등원 `e`가 있는 로그의 [모노이드](algebra.md) `W`와 값의 집합 `A`를
택합니다. [Writer](../../category/writer.jhp)는 자연수를 인덱스로 하는
작은 범주를 사용합니다. 대상은 집합 `A`, `W × A`, `W × (W × A)` 등이고 사상은 이들
사이의 모든 함수입니다. 다음 인덱스로 가면 로그가 하나 늘어납니다. 이 타입족은
`T`에 대해 닫혀 있으며 모든 집합을 담는 작은 타입이 필요하지 않습니다.

$f(a)=(v,b)$일 때 연산은 다음과 같습니다.

$$
\begin{aligned}
T(g)(w,a) &= (w,g(a)),\\
\eta(a) &= (e,a),\\
\mu(u,(v,a)) &= (u\cdot v,a),\\
\operatorname{bind}(f)(u,a) &= (u\cdot v,b).
\end{aligned}
$$

모나드 법칙을 증명할 때는 값을 고정하고 모노이드의 두 항등 법칙과 결합 법칙을
로그에 적용합니다. 바깥 로그가 먼저 옵니다. 전등 예제의 모노이드는 불 값 위의
함수들로 이루어지며 곱은 `f · g = g ∘ f`입니다. 교환 법칙을 가정할 필요가
없습니다.

이번에는 논리곱으로 모든 단계가 성공했는지 기록해 봅시다. 한 단계가 실패하면 다음
단계가 성공하더라도 합친 로그는 거짓입니다.

```jihoop check
import "@libmath/algebra/f2.jhp" { f2Mul }
import "@libmath/category/category.jhp" { Category }
import "@libmath/category/kleisli.jhp" { bind }
import "@libmath/category/monad.jhp" { Monad }
import "@libmath/category/writer.jhp" { writerCategory, writerMonad }
import "@libmath/data/nat.jhp" { Nat, zero }
import "@libmath/foundations/product.jhp" { Prod }
import "@libmath/foundations/sets.jhp" { boolSet }

def C : Category(Nat) { writerCategory[Bool, Bool](f2Mul, boolSet) }
def M : Monad(C) { writerMonad[Bool, Bool](f2Mul, boolSet) }
def step(b: Bool) -> Prod(Bool, Bool) { (true, !b) }

theorem remember(b: Bool) -> Path(Prod(Bool, Bool),
    bind(C, M, zero, zero, step, (false, b)), (false, !b)) { refl }
```

[jihoop 테스트](../../tests/monad.jhp)는 세 모나드 법칙에서 로그에 관한 등식을
추출합니다. [반례](../../tests/monad_bad.jhp)를 보면 두 단위 법칙만으로는 충분하지
않은 이유를 알 수 있습니다. [CheckMonad.agda](../../tests/CheckMonad.agda)는
Cubical Agda의 안전 모드로 클라이슬리 합성과 Writer를 독립적으로 검사합니다.
명령과 범위는 [독립적인 수학 검증](tests.md#독립적인-수학-검증)을 참고하세요.

## 수반과 전치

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
경로의 끝점들이 일치하지 않습니다. [테스트](../../tests/adjunction.jtest)는
곱의 불리언을 뒤집는 자연변환을 단위로 쓰거나 후합성에 대한 자연성을
만족하지 않는 가역 함수족을 쓴 경우도 거부합니다.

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
