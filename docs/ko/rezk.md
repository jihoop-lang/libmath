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

대표 대상을 고르지 않고도 표현을 다룰 수 있게 해 주는 가중 여극한은
[점별 왼쪽 Kan 연장](kan.md)에서 설명합니다.

구성과 거부 사례는 `jbuild test rezk rezk-errors`로 확인합니다.
같은 버전의 `jihoop`과 `jproof`로 `jbuild test rezk-replay`를 실행하면 일반
판정법, 완비화의 유니밸런스, 매장과 두 라벨 예제를 독립적으로 검사합니다.
