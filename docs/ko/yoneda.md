# 범주와 요네다 보조정리

`Hom(−, a)`에서 전층 `P`로 가는 자연변환은 `a`의 항등사상을 어디로
보내는지만 알면 완전히 결정됩니다. [요네다 보조정리](../../category/yoneda.jhp)는
다음 동치를 줍니다.

$$
\operatorname{Nat}(\operatorname{Hom}(-,a),P)
\simeq P(a).
$$

정방향 사상은 자연변환 $\alpha$를 $\mathrm{id}_a$에서 평가합니다.
역방향 사상은 $u\in P(a)$를 받아 각 화살표 $f:x\to a$를 $P(f)(u)$로
보냅니다. [배선을 바꿔 가며](https://jihoop-lang.github.io/libmath/?lang=ko&example=yoneda#playground)
두 전등의 상태를 확인해 보세요.

저장소 최상위 디렉터리에서 증명을 검사하고 [전등 두 개 예제](../../examples/yoneda.jhp)를
실행할 수 있습니다.

```sh
jihoop check category/yoneda.jhp
jihoop run examples/yoneda.jhp
```

```text
identity    on   off
swap        off  on
both left   on   on
both right  off  off
```

소켓이 두 개 있습니다. 배선은 각 전등을 어느 소켓에 연결할지 정합니다.
프로그램은 항등 배선에서 관찰한 두 상태만 저장한 뒤 위 동치의 역방향을
사용해 네 행을 모두 계산합니다.

아래 jihoop 예제는 각각 독립적입니다. 하나씩 `demo.jhp`로 저장하고
`jihoop check demo.jhp`를 실행해도 됩니다.

## 화살표와 제한

[Category.{o, h}(O)](../../category/category.jhp)에서 대상 타입 `O`는
`Type.{o}`에, 사상 집합은 `Type.{h}`에 속합니다. 두 수준이 모두 0이면
`Category(O)`로 씁니다. 대상 타입에는 고차 경로가 있을 수 있으며 동형과
대상 사이의 경로가 대응해야 한다는 조건은 없습니다. 호모토피 타입 이론의
용어로는 전범주입니다.

`f : x → y`와 `g : y → z`에 대해 `compose(C, x, y, z, f, g)`는
`g ∘ f`를 뜻합니다. `idThen`, `thenId`, `catAssoc` 경로가 이 인자 순서로
범주 법칙을 표현합니다. [함자](../../category/functor.jhp)는 대상과
화살표에 대한 두 사상, 그리고 항등사상과 합성을 보존한다는 증명을 묶습니다.
`Functor.{a, u, b, v}`는 출발 범주의 두 수준과 도착 범주의 두 수준을
차례로 받습니다. `FunctorOn`은 대상 사상을 먼저 고정합니다.

[전층](../../category/presheaf.jhp)은 각 대상에 집합 `sections(C, P, x)`를
대응시킵니다. `Presheaf.{o, h, v}(C)`의 세 번째 수준은 이 집합이 속한
우주를 지정합니다. 화살표 `f : x → y`는 제한을 통해 반대 방향으로
작용합니다. 이 연산을 `P(f)`라 쓰면 `P(g ∘ f) = P(f) ∘ P(g)`입니다.
표현 가능 전층 `Y(a) = Hom(−, a)`에서 제한은 `h : y → a`를
`h ∘ f : x → a`로 보냅니다.

`setValued`는 전층을 `opCategory(C)`에서 `allSets`로 가는 함자로
나타냅니다. `fromSetFunctor`는 함수의 경로를 단면에 적용해 점별 법칙을
복원합니다. `asTransformation`과 `asNatTrans`는 자연변환에 같은 일을
합니다. `presheafEquiv`와 `natTransEquiv`의 양방향 역법칙은 모두 계산으로
성립합니다.

```jihoop check
import "@libmath/category/category.jhp" { Category, Hom, compose }
import "@libmath/category/presheaf.jhp" { restrict }
import "@libmath/category/yoneda.jhp" { representable }

theorem precompose[O: Type](C: Category(O), x: O, y: O, a: O,
    f: Hom(C, x, y), h: Hom(C, y, a))
    -> Path(Hom(C, x, a), restrict(C, representable(C, a), x, y, f, h),
        compose(C, x, y, a, f, h)) { refl }
```

## 모든 성분 복원하기

자연변환 $t$와 단면 $u$에 대한 두 사상은 다음과 같습니다.

$$
\begin{aligned}
\operatorname{eval}(t) &= t_a(\mathrm{id}_a),\\
\operatorname{lift}(u)_x(f) &= P(f)(u).
\end{aligned}
$$

`t : NatTrans(C, Y(a), P)`는 성분 함수 `fst(t)`와 자연성 증명 `snd(t)`의
쌍입니다. 정방향 `yonedaEval`은 `tₐ(idₐ)`를 돌려줍니다. 역방향
`yonedaLift`는 단면 `u : P(a)`가 주어지면 `f : x → a`를 `P(f)(u)`로
보냅니다. 제한의 합성 법칙으로부터 자연성이 따릅니다.

```jihoop check
import "@libmath/category/category.jhp" { Category, Hom, catId }
import "@libmath/category/presheaf.jhp" { NatTrans, Presheaf, restrict, sections }
import "@libmath/category/yoneda.jhp" { representable, yoneda, yonedaEta }

theorem classify[O: Type](C: Category(O), a: O, P: Presheaf(C))
    -> Equiv(NatTrans(C, representable(C, a), P), sections(C, P, a)) {
    yoneda(C, a, P)
}

theorem recover[O: Type](C: Category(O), a: O, P: Presheaf(C),
    t: NatTrans(C, representable(C, a), P), x: O, f: Hom(C, x, a))
    -> Path(sections(C, P, x), restrict(C, P, x, a, f, fst(t)(a, catId(C, a))), fst(t)(x, f)) {
    path i => fst(yonedaEta(C, a, P, t, i))(x, f)
}
```

- `yonedaBeta`는 항등사상을 따라 단면을 제한한 뒤 `restrictId`를 적용합니다.
- `yonedaEta`는 `f`와 `idₐ`에서 자연성을 사용해
  `P(f)(tₐ(idₐ)) = tₓ(idₐ ∘ f) = tₓ(f)`를 얻습니다.
  `natExt`는 이 등식들을 자연변환 전체 사이의 경로로 합칩니다.
  각 단면 집합 안의 경로 타입은 명제이므로 증명 필드도 일치합니다.

동치 자체도 두 인자 모두에 대해 자연스럽습니다. `yonedaNaturalObject`는
`f : a → b`를 따른 제한과 `Y(f)`를 앞에 합성하는 연산이 같음을 보입니다.
`yonedaNaturalPresheaf`는 자연변환 `P → Q`를 적용하는 연산이 평가와
가환함을 보입니다. 역방향의 대응하는 식은 `yonedaLiftNaturalObject`와
`yonedaLiftNaturalPresheaf`에 있습니다. 공변 형태가 필요하면
`P : Presheaf(opCategory(C))`와 함께 `yoneda(opCategory(C), a, P)`를
사용하세요.

## 자연성이 필요한 이유

예제의 범주는 대상이 하나이고 모든 `Bool → Bool` 함수가 화살표입니다.
자연변환은 배선 `h`를 `neg ∘ h`로 보냅니다. `h ∘ neg`로 바꿔도
항등 배선에서는 같은 답을 얻습니다. 하지만 두 전등을 왼쪽 소켓에
연결하면 두 규칙이 다른 결과를 냅니다. 두 번째 규칙이 자연변환이 될
수 없다는 증명입니다.

```jihoop check
import "@libmath/category/category.jhp" { Category, catId, setCategory }
import "@libmath/category/presheaf.jhp" { Components, Naturality, Presheaf }
import "@libmath/category/yoneda.jhp" { representable }
import "@libmath/foundations/decidable.jhp" { boolApart }
import "@libmath/foundations/empty.jhp" { Empty }
import "@libmath/foundations/sets.jhp" { boolSet }
import "@libmath/foundations/unit.jhp" { One, star }

def C : Category(One) { setCategory[One](fn x => Bool, fn x => boolSet) }
def Y : Presheaf(C) { representable(C, star) }
def wrong : Components(C, Y, Y) { fn x => fn h => fn b => h(!b) }

theorem impossible(p: Naturality(C, Y, Y, wrong)) -> Empty {
    boolApart(true, path i => p(star, star, fn b => false, catId(C, star), i, false))
}
```

## 요네다 매장

`P = Y(b)`이면 역방향 사상은 `g : a → b`를 뒤에 `g`를 합성하는
연산으로 보냅니다. 이렇게 얻는 동치 `yonedaHom`과 함자 `yonedaEmbedding`은
화살표에 똑같이 작용합니다. `yonedaFullyFaithful`은 모든 대상 쌍에서
두 역법칙을 증명합니다.

`presheafCategory`는 전층족을 받아 그 사이의 모든 자연변환을 화살표로
둡니다. `yonedaEmbedding`에서는 `a ↦ Y(a)`로 인덱스가 붙은 족을 씁니다.
같은 화살표 사상으로 전층 자체를 대상으로 갖는 `allPresheaves`에
`yonedaFunctor`를 정의할 수 있습니다. 작은 범주에서 출발하면 이 전층
범주의 대상은 `Type1`에, 화살표는 `Type`에 속합니다.

```jihoop check
import "@libmath/category/category.jhp" { Category }
import "@libmath/category/functor.jhp" { FullyFaithful }
import "@libmath/category/presheaf.jhp" { Presheaf, allPresheaves }
import "@libmath/category/yoneda.jhp" { yonedaFunctor, yonedaFunctorFullyFaithful }

theorem embedding[O: Type](C: Category(O))
    -> FullyFaithful.{0, 0, 1, 0}[O, Presheaf(C)](C, allPresheaves(C), yonedaFunctor(C)) {
    yonedaFunctorFullyFaithful(C)
}
```

더 일반적으로 `yoneda(C, a, P)`는 사상 집합과 같은 우주에 값을 갖는
전층을 받습니다. [단면 예제](geometry.md#자리스키-위상과-구조층)에서는
세 수준이 모두 1입니다.

정수의 덧셈군과 원소가 두 개인 체의 덧셈군으로 만든
[군 범주](../../category/groupcategory.jhp)를 생각해 봅시다.
부호 있는 정수의 홀짝을 구하는 함수가 두 표현 가능 전층 사이의
자연변환을 줍니다.

```jihoop check
import "@libmath/algebra/f2.jhp" { f2Add }
import "@libmath/algebra/group.jhp" { Group }
import "@libmath/algebra/intgroup.jhp" { integerGroup }
import "@libmath/algebra/parity.jhp" { oddInt, parityHom }
import "@libmath/category/category.jhp" { Category }
import "@libmath/category/groupcategory.jhp" { groupCategory }
import "@libmath/category/presheaf.jhp" { NatTrans }
import "@libmath/category/yoneda.jhp" { representable, yonedaEval, yonedaHom }
import "@libmath/data/integer.jhp" { Int }

type Index = Z | Bit
def A(x: Index) -> Type { match x { Z => Int, Bit => Bool } }
def G(x: Index) -> Group(A(x)) { match x { Z => integerGroup, Bit => fst(f2Add) } }
def C : Category(Index) { groupCategory(A, G) }

def reduce : NatTrans(C, representable(C, Z), representable(C, Bit)) {
    fst(yonedaHom(C, Z, Bit))(parityHom)
}

theorem readBack(z: Int) -> Path(Bool, fst(yonedaEval(C, Z, representable(C, Bit), reduce))(z),
    oddInt(z)) { refl }
```

[jihoop 테스트](../../tests/yoneda.jhp)는 이 준동형을 따라 술어도 제한합니다.
[CheckYoneda.agda](../../tests/CheckYoneda.agda)는 안전 모드의 Cubical Agda로
두 역법칙과 자연성, 충실충만성을 독립적으로 증명합니다.
[독립 검사](tests.md#독립적인-수학-검증)에서 실행 명령과
비교 범위를 확인할 수 있습니다.

## 표현 가능 전층 사이의 동형

`Y(x)`와 `Y(y)`가 자연동형이라고 합시다. 정방향 자연변환을 `x`의 항등 사상에서,
역방향 자연변환을 `y`의 항등 사상에서 평가하면 서로 역인 두 사상을 얻습니다.
`yonedaIso(C, x, y)`는 이 구성과 양쪽에서 각각 뒤에 합성하는 역구성을
하나의 동치로 묶습니다.

```jihoop check
import "@libmath/category.jhp" { Category, Hom, Iso, allPresheaves, catId, representable, yonedaIso }

theorem recover[O: Type](C: Category(O), x: O, y: O,
    d: Iso(allPresheaves(C), representable(C, x), representable(C, y)))
    -> Path(Hom(C, x, y), fst(fst(snd(snd(yonedaIso(C, x, y))))(d)), fst(fst(d))(x, catId(C, x))) {
    refl
}
```

이 논증은 모든 충실충만 함자에 적용됩니다. `reflectIso`는 충만성을 이용해
두 사상을 원래 범주로 옮기고, 충실성을 이용해 두 역법칙을 증명합니다.
`fullyFaithfulIso`에서 두 왕복이 항등임을 보일 때는 정방향 사상만 비교하면
충분합니다. `catIsoExt`는 역의 유일성과 각 사상 타입이 집합이라는 사실로
이를 증명합니다.

`coreCategory(C)`는 `C`의 대상을 모두 유지하고 사상 타입으로
`Iso(C, x, y)`를 씁니다. `coreInverse`는 이 범주에서 모든 사상에 역이
있음을 증명합니다. `forgetCore`는 각 동형을 정방향 사상으로 보내고,
`coreFunctor`는 임의의 함자를 양쪽 범주의 가역 사상에 제한합니다.
[양방향 계산과 불리언 교환 예제](../../tests/category_iso.jhp)도 참조하세요.

### 자기동형과 루프의 곱

대상 `x`의 [자기 사상](../../category/automorphisms.jhp)은 모노이드
`endomorphismMonoid(C, x)`를 이룹니다. 같은 구성을 가역 사상만 남긴
범주에 적용하면 자기동형군 `automorphismGroup(C, x)`를 얻습니다.
곱은 왼쪽 인자부터 적용합니다. 임의의 함자는 군 준동형 `automorphismMap`을
유도하고, 충실충만 함자에 대해서는 `fullyFaithfulAut`가 이를 군 동형으로
만듭니다. 요네다 함자의 경우 역함수는 `yonedaIso`와 마찬가지로
자연 자기동형을 항등 사상에서 평가합니다.

유니밸런트 범주에서는 `x`에서 출발해 `x`로 돌아오는 경로가 이미 집합을
이룹니다. 군 동형 `objectLoopIso(C, U, x)`는 `objectLoopGroup(C, U, x)`의
경로 이어 붙이기를 자기동형의 합성으로 보내고, 그 역함수는 `isoToPath`로
계산됩니다. 양방향 곱 법칙은 경로의 양 끝점이 달라도 성립합니다.

```jihoop check
import "@libmath/category.jhp" { Category, IsUnivalent, Iso, isoCompose, isoToPath, isoToPathCompose }
import "@libmath/foundations/cubical.jhp" { concat }

theorem join[O: Type](C: Category(O), U: IsUnivalent(C), x: O, y: O, z: O,
    d: Iso(C, x, y), e: Iso(C, y, z))
    -> Path(Path(O, x, z), isoToPath(C, U, x, z, isoCompose(C, x, y, z, d, e)),
        concat(isoToPath(C, U, x, y, d), z, isoToPath(C, U, y, z, e))) {
    isoToPathCompose(C, U, x, y, z, d, e)
}
```

[불리언 쌍](../../tests/automorphisms.jhp)에서 두 비트를 교환하고 첫 비트를
뒤집으면 $(a,b)$가 $(\neg b,a)$로 갑니다. 반대 순서로 적용한 결과는
$(b,\neg a)$입니다. 따라서 $(0,0)$을 운반해 두 루프를 구별할 수 있습니다.
같은 버전의 `jihoop`과 `jproof`로 `jihoop test categorical_replay/automorphisms`를
실행하면 이 증명을 독립적으로 확인할 수 있습니다.

### 표현 가능 전층 사이의 경로

두 유니밸런트 범주 사이의 충실충만 함자 $F$를 대상의 경로에 적용하면
두 경로 타입 사이의 동치를 얻습니다.
[`fullyFaithfulPaths`](../../category/embedding.jhp)의 역함수는 목표 범주의
경로에서 동형을 읽고, $F$를 거슬러 올라가 동형을 복원한 뒤 원래 범주의
유니밸런스를 적용합니다. `mapIdToIso`는 이 역함수가 보통의 경로 작용
$p \mapsto F \circ p$에 대해 성립함을 증명합니다.

[전층 범주](../../category/univalentpresheaves.jhp)는 밑범주에 관계없이
유니밸런트 범주입니다. `presheafIsoAt`은 한 대상 위의 단면에서 동형을
평가합니다. [functorIsoPath](../../category/univalentfunctors.jhp)는 이
성분별 동형과 자연성 사각형으로 집합 값을 갖는 함자 사이의 경로를 만듭니다.
이를 전층 사이의 경로로 읽으면 `presheafIsoPath`를 얻습니다. 역법칙을
증명할 때는 단면에서 같은 함수를 유도하는 두 전층 경로가 같다는
`presheafPathExt`를 씁니다. 이제 요네다 함자에 `fullyFaithfulPaths`를
적용하면 유니밸런트 범주에서 대상 사이의 경로와 그 대상들이 표현하는
전층 사이의 경로가 동치입니다.

```jihoop check
import "@libmath/category.jhp" { Category, IsUnivalent, Presheaf, representable, yonedaPaths }

theorem action[O: Type](C: Category(O), U: IsUnivalent(C), x: O, y: O, p: Path(O, x, y))
    -> Path(Path(Presheaf(C), representable(C, x), representable(C, y)),
        fst(yonedaPaths(C, U, x, y))(p), path i => representable(C, p(i))) {
    refl
}
```

[불리언 예제](../../tests/yoneda_paths.jhp)에서 부정은 `Bool`이 표현하는
전층의 루프를 유도합니다. 유니밸런스의 역함수만 필요하면 자연동형에
[presheafIsoPath](../../category/univalentpresheaves.jhp)를 직접 적용합니다.
이 함수는 `allPresheavesUnivalent`와 `isoToPath`를 함께 사용한 경로와
똑같이 계산됩니다. `presheafIsoAction`은 이 루프를 따라 단면
$f : X \to \mathsf{Bool}$을 운반하면 $x \mapsto \neg f(x)$를 얻는다는 정리입니다.

원래의 순열을 복원하려면 `yonedaPaths`의 역함수를 적용합니다. 이 함수는
루프의 작용을 항등 단면에서 평가합니다. 복원한 집합의 루프를 따라 원소를
운반한 결과는 `refl`로 확인할 수 있습니다.

```jihoop check
import "@libmath/category.jhp" *
import "@libmath/foundations/sets.jhp" { boolSet }
import "@libmath/topology/sheets.jhp" { colorSwap }

def X : SetObject { (Bool, boolSet) }
def Y : Presheaf.{1, 0, 0}(allSets) { representable(allSets, X) }
def swap : Iso(allSets, X, X) { equivSetIso(X, X, colorSwap) }
def loop : Path(Presheaf.{1, 0, 0}(allSets), Y, Y) {
    presheafIsoPath.{1, 0, 0}(allSets, Y, Y, fst(yonedaIso(allSets, X, X))(swap))
}

theorem recoverSwap(b: Bool) -> {
    let e = yonedaPaths(allSets, allSetsUnivalent, X, X)
    let p = fst(snd(snd(e)))(loop)
    Path(Bool, transport(path i => fst(p(i)), b), !b)
} { refl }
```

서로 맞는 버전의 `jihoop`과 `jproof`를 `PATH`에 두고
`jihoop test categorical_replay/yoneda_paths`를 실행하세요.
[검사](../../tests/checks/categorical_replay.jhp)에서는 대상 우주와 사상 우주를 독립적으로
둔 채 임의의 대상에 대해 두 방향을 거치면 원래 경로를 얻는다는 사실도
검증합니다.

### 대상에 조건 부과하기

[`fullSubcategory(C, P)`](../../category/full.jhp)의 대상은 쌍 $(x,p)$이며
두 번째 성분은 $p : P(x)$입니다. 대상 사이의 모든 사상을 유지합니다. 포함
함자는 각 사상 타입에서 항등으로 작용하므로 `fullInclusionFullyFaithful`을
얻습니다. 각 $P(x)$가 명제이면 `subtypePathEquiv`로 대상 사이의 경로에서
쌍 사이의 경로도 복원할 수 있습니다. 따라서 `fullSubcategoryUnivalent`는
$C$의 유니밸런스를 이 부분범주로 올립니다.
[원소가 있는 집합](../../tests/univalent_categories.jhp) 예제는 경로의
양 끝에서 서로 다른 원소로 존재를 증명합니다.

[스펙트럼](affine.md#좌표환-사이의-경로)처럼 반변 함자를 다룰 때는
`isoOppositeEquiv`로 $x$에서 $y$로 가는 동형을 반대 범주에서 $y$에서
$x$로 가는 동형으로 볼 수 있습니다. 양 끝의 순서를 유지하려면
`oppositeIsos`로 먼저 역동형을 취합니다.

## 함자 사이의 경로

`functorCategory(C, D)`의 대상은 함자이고 사상은 자연변환입니다.
`composeTransformation`은 `D`에서 성분들을 합성하고 자연성 사각형을
이어 붙입니다. 대상 `x`에서의 `evaluationFunctor`는 함자를 `x`에서의
값으로, 자연변환을 `x`에서의 성분으로 보냅니다.

이 범주의 동형이 `NaturalIso`입니다. `naturalIso`로 동형을 만들려면
자연변환을 주고 각 성분에 역과 두 역법칙을 주면 됩니다. `inverseSquare`가
역성분의 자연성을 증명합니다. 반대로 `naturalIsoAt`은 임의의 대상에서
자연동형을 평가합니다. `naturalIsoPointwise`는 이 두 방향을 동치로 묶습니다.

목표 범주가 [유니밸런트 범주](univalence.md#유니밸런트-범주)이면
`functorCategoryUnivalent`에 따라 함자 범주도 유니밸런트 범주입니다.
예를 들어 집합에 값을 갖는 도표 사이의 자연동형으로부터 경로를 얻습니다.

```jihoop check
import "@libmath/category.jhp" { Category, Functor, NaturalIso, SetObject, allSets, allSetsUnivalent, naturalIsoPath }

theorem diagramPath[O: Type](C: Category(O),
    F: Functor.{0, 0, 1, 0}[O, SetObject](C, allSets),
    G: Functor.{0, 0, 1, 0}[O, SetObject](C, allSets),
    d: NaturalIso.{0, 0, 1, 0}[O, SetObject](C, allSets, F, G))
    -> Path(Functor.{0, 0, 1, 0}[O, SetObject](C, allSets), F, G) {
    naturalIsoPath.{0, 0, 1, 0}[O, SetObject](C, allSets, allSetsUnivalent, F, G, d)
}
```

증명은 각 성분을 먼저 대상 사이의 경로로 바꿉니다. `homPathEquiv`가
사상 사이의 의존 경로를 가환 사각형과 동일시하므로 자연성으로
`functorPath`의 사상 부분을 채울 수 있습니다. `naturalIsoPathBeta`와
`naturalIsoPathEta`는 두 왕복이 항등임을 증명합니다.

[불리언 예제](../../tests/functor_category.jhp)의 출발 범주는 대상이 하나이고
불리언에서 불리언으로 가는 모든 함수를 사상으로 갖습니다. 첫 도표는 각
함수를 그대로 쓰고 둘째 도표는 `b ↦ !f(!b)`로 작용합니다. 부정 함수가
두 작용을 잇습니다. 이렇게 얻은 도표 사이의 경로를 따라 운반하면
`true`는 `false`로, 각 사상은 부정 함수로 켤레를 취한 사상으로 옮겨집니다.
