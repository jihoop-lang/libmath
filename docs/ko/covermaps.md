# 원의 연결 덮개 사이의 사상

원의 두 연결 덮개 C와 D를 생각해 봅시다. 원 위의 사상은 C의 각
섬유에 있는 점을 같은 기저점 위의 D의 섬유로 보냅니다. 이 사상은
운반과 교환해야 합니다. 시트 `x`가 `z`바퀴를 돈 뒤 제자리로
돌아오면 그 상도 제자리로 돌아와야 합니다.

따라서 출발 덮개의 [안정자](circlemoduli.md)가 도착 덮개의 안정자에
포함됩니다. 이 조건만 있으면 충분합니다. 시트 `x`가 주어지면
[사상 분류](../../topology/circlecovermaps.jhp)는 D에서의 상과 포함관계의
증명을 기록합니다. 상은 사상을 `x`에 적용하여 계산합니다.

```jihoop check
import "@libmath/deck.jhp" *

theorem maps(C: ConnectedCircleCovers, x: fst(C)(base), D: ConnectedCircleCovers)
    -> Equiv((t: Circle) -> fst(C)(t) -> fst(D)(t),
        Prod(fst(D)(base), SubgroupInclusion(integerGroup, circleStabilizer(C), circleStabilizer(D)))) {
    connectedCoverMaps(C, x, D)
}

theorem evaluate(C: ConnectedCircleCovers, x: fst(C)(base), D: ConnectedCircleCovers, f: CircleCoverMap(C, D))
    -> Path(fst(D)(base), fst(fst(connectedCoverMaps(C, x, D))(f)), f(base, x)) { refl }
```

## 상 지정하기

두 안정자의 포함관계를 `CircleInclusion(C, D)`로 씁니다.
`x`를 `y`로 보내야 한다면 이 명제가 표시를 보존하는 사상들의
타입 전체를 분류합니다. 특히 해가 둘 있으면 두 해는 같습니다.

```jihoop check
import "@libmath/deck.jhp" *

theorem marked(C: ConnectedCircleCovers, x: fst(C)(base), D: ConnectedCircleCovers, y: fst(D)(base))
    -> Equiv(Sigma(f: CircleCoverMap(C, D), Path(fst(D)(base), f(base, x), y)), CircleInclusion(C, D)) {
    markedCircleMaps(C, x, D, y)
}

theorem unique(C: ConnectedCircleCovers, x: fst(C)(base), D: ConnectedCircleCovers, y: fst(D)(base))
    -> IsProp(PointedFamilyMap[Circle](base, fst(C), x, fst(D), y)) { markedCircleMapUnique(C, x, D, y) }
```

역방향의 `mapByInclusion`은 `x`에서 출발하여 회전한 점을
`y`에서 출발하여 같은 만큼 회전한 점으로 보냅니다. 음의 방향도
포함합니다. [항등과 합성](../../topology/circlemaplaws.jhp)은 지정한
시트에서 확인하면 됩니다. 중간 덮개에서 표시가 일치하면 두 사상의
합성은 포함관계의 합성에 대응합니다.

```jihoop check
import "@libmath/deck.jhp" *

theorem acts(C: ConnectedCircleCovers, x: fst(C)(base), D: ConnectedCircleCovers, y: fst(D)(base),
    h: CircleInclusion(C, D), z: Int)
    -> Path(fst(D)(base), mapByInclusion(C, x, D, y, h, base, turnOrbit(fst(C), x, z)), turnOrbit(fst(D), y, z)) {
    mapByInclusionTurns(C, x, D, y, h, z)
}
```

## 시트의 표시 잊기

어느 덮개에서도 시트를 지정하지 않아도 사상의 존재는 포함관계와
동치입니다. 증명에서는 양쪽에 점이 존재한다는 사실만 사용하므로
결론에 명제적 절단이 붙습니다. 실제 사상은 모든 섬유에서 전사입니다.
상에 속하는 점이 하나 있고 D의 전체 공간이 연결되어 있기 때문입니다.

```jihoop check
import "@libmath/deck.jhp" *

theorem forget(C: ConnectedCircleCovers, D: ConnectedCircleCovers)
    -> Equiv(Trunc(CircleCoverMap(C, D)), CircleInclusion(C, D)) { connectedCoverMapExists(C, D) }

theorem onto(C: ConnectedCircleCovers, D: ConnectedCircleCovers, f: CircleCoverMap(C, D), t: Circle)
    -> Surjective(fst(C)(t), fst(D)(t), f(t)) { connectedCoverMapOnto(C, D, f, t) }
```

## 순환 덮개 사이의 사상과 비교하기

[순환 덮개](cyclic.md)에서 포함관계 mℤ ⊆ nℤ는 `n`이 `m`을 나눈다는
뜻입니다. 0번 시트의 상을 읽으면 기존 분류에서 쓰던 평행이동량을
얻습니다. [cyclicInclusionComparison](../../topology/cyclicinclusion.jhp)은
두 동치를 동일시합니다. 특히 `cyclicBuildByInclusion`은 역방향으로 만든
사상이 법을 줄이고 평행이동하여 만든 사상과 같음을 보입니다.

```jihoop check
import "@libmath/deck.jhp" *

theorem inclusion(m: Int, n: Int)
    -> Equiv(CircleInclusion(generatedCover(m), generatedCover(n)), IntDivides(n, m)) {
    cyclicInclusion(m, n)
}

theorem sameClassification(m: Int, n: Int)
    -> Path(Equiv(CyclicMap(m, n), Prod(IntMod(n), IntDivides(n, m))), cyclicMapsByInclusion(m, n), cyclicMaps(m, n)) {
    cyclicInclusionComparison(m, n)
}
```

법이 0이면 보편 덮개를 얻습니다. 보편 덮개에서 각 순환 덮개로 가는
사상이 있습니다. 반대로 보편 덮개로 가는 사상이 있으면 출발 덮개의
법이 0이어야 합니다. 부호를 바꿔도 부분군은 같습니다.

```jihoop check
import "@libmath/deck.jhp" *

theorem fromUniversal(n: Int) -> CircleInclusion(generatedCover(intZero), generatedCover(n)) {
    let h = inc(FiberOf(Int, Int, mulInt(n), intZero), (intZero, refl))
    fst(snd(snd(cyclicInclusion(intZero, n))))(h)
}

theorem toUniversal(m: Int, h: CircleInclusion(generatedCover(m), generatedCover(intZero)))
    -> Path(Int, m, intZero) {
    fst(zeroIntDivides(m))(fst(cyclicInclusion(m, intZero))(h))
}

theorem negativeDouble : CircleInclusion(generatedCover(negInt(intTwo)), generatedCover(intTwo)) {
    fst(snd(snd(cyclicInclusion(negInt(intTwo), intTwo))))(magnitudeDivides(intTwo, negInt(intTwo), refl))
}
```

## 다른 기저에 적용하기

작은 기저 X 위의 타입족 사상 F → G는 F의 전체 공간으로 당겨 온
G의 단면으로 볼 수 있습니다. 이 전체 공간이 연결되어 있으면
[단면](../../topology/fixedsections.jhp)은 그 공간의 모든 루프가
고정하는 값으로 결정됩니다. 이 루프들을 X로 사영하면 지정한 점을
제자리로 돌려보내는 루프들을 얻습니다.

따라서 지정한 출발점이 제자리로 돌아올 때마다 지정한 도착점도
제자리로 돌아오는지 확인하면 충분합니다.
[일반 정리](../../topology/familyreturns.jhp)에서 집합이어야 하는 것은
해당 기저점 위의 도착 섬유뿐입니다. 이 섬유가 X보다 큰 우주에
있어도 됩니다.

```jihoop check
import "@libmath/coverings.jhp" *

theorem pointed(X: Type, a: X, F: X -> Type, r: F(a), c: BasedConnected(Sigma(x: X, F(x)), (a, r)),
    G: X -> Type2, s: IsSet(G(a)), y: G(a))
    -> Equiv(PointedFamilyMap.{0, 0, 2}[X](a, F, r, G, y),
        (p: Path(X, a, a)) -> Path(F(a), transport(path i => F(p(i)), r), r)
            -> Path(G(a), transport(path i => G(p(i)), y), y)) {
    pointedFamilyMaps.{2}[X](a, F, r, c, G, s, y)
}
```

원에서는 [turnMaps](../../topology/turnmaps.jhp)로 루프의 정수 대표원을
검사합니다. 예를 들어 원을 값으로 하는 상수 타입족의 전체 공간은
연결되어 있습니다. 한 바퀴를 돌면 출발점은 모두 제자리로 돌아오지만
이중 덮개의 두 시트는 서로 바뀝니다. 따라서 이 타입족에서 이중 덮개로
가는 원 위의 사상은 존재할 수 없습니다.

```jihoop check
import "@libmath/deck.jhp" *
import "@libmath/algebra/intdecide.jhp" { decideIntDivides }
import "@libmath/topology/connected.jhp" { circleConnected, productConnected }

theorem byTurns(P: Circle -> Type, r: P(base), c: BasedConnected(Sigma(t: Circle, P(t)), (base, r)),
    Q: Circle -> Type1, s: IsSet(Q(base)))
    -> Equiv((t: Circle) -> P(t) -> Q(t),
        Sigma(y: Q(base), (z: Int) -> TurnFixed(z, P, r) -> TurnFixed.{1}(z, Q, y))) {
    turnMaps.{1}(P, r, c, Q, s)
}

theorem noLift(f: (t: Circle) -> Circle -> CyclicCover(intTwo, t)) -> Empty {
    let P = fn (t: Circle) => Circle
    let Q = CyclicCover(intTwo)
    let c = productConnected[Circle, Circle](base, base, circleConnected, circleConnected)
    let d = fst(turnMaps(P, base, c, Q, intModSet(intTwo)))(f)
    let p: TurnFixed(intOne, P, base) = path i => transp(refl(Circle), i, base)
    let h = fst(cyclicTurnPeriod(intOne, intTwo, fst(d)))(snd(d)(intOne, p))
    verdictFalse[IntDivides(intTwo, intOne)](decideIntDivides(intTwo, intOne), refl, h)
}
```
