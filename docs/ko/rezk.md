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

구성과 거부 사례는 `jbuild test weighted rezk rezk-errors`로 확인합니다.
같은 버전의 `jihoop`과 `jproof`로 `jbuild test weighted-replay rezk-replay`를 실행하면 일반
판정법, 완비화의 유니밸런스, 매장과 두 라벨 예제를 독립적으로 검사합니다.
