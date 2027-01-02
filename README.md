# libmath

[Jihoop package guide](ORIGINAL.md) · [복구 통합 안내](RECOVERY.ko.md) · [Proof checks](https://github.com/jihoop-lang/libmath/actions/workflows/test.yml)

Machine-checked mathematics for [Jihoop](https://github.com/jihoop-lang/jihoop), from cubical foundations and algebra to topology and derived geometry.

Build and test the `.jhp` package defined in [project.jhp](project.jhp) with
[Jihoop main](https://github.com/jihoop-lang/jihoop/tree/main).
The [Lambda sources](LAMBDA.md) and older Aleph files remain available for reference.

## Try a proof with Jihoop

Build the [compiler from main](https://github.com/jihoop-lang/jihoop/tree/main)
and add its executable directory to your `PATH`.

```sh
git clone https://github.com/jihoop-lang/libmath.git
cd libmath
jihoop --version
jihoop run --offline examples/switches.jhp
jihoop run --offline examples/lamps.jhp
jihoop check --offline mod.jhp
jihoop test --offline
```

The [light switch](examples/switches.jhp) prints `false true false`.
It proves that two flips restore the original light. The
[64-lamp example](examples/lamps.jhp) prints 5, 6 and 5 on separate lines.
Its [library proof](algebra/lamps.jhp) covers all starting patterns and masks.
The [original package guide](ORIGINAL.md) describes importing modules, independent
proof replay with a matching `jproof`, and optional generator and cross-target tests.

## Releases and the online manual

The published [libmath 0.2.2 release](https://github.com/jihoop-lang/libmath/releases/tag/v0.2.2)
and its tags and assets are unchanged. The [site builder](site/builder/project.jhp)
uses the `main` branches of Jihoop and Folio for the
[English manual](https://jihoop-lang.github.io/libmath/docs/),
[한국어 문서](https://jihoop-lang.github.io/libmath/docs/ko/) and
[playground](https://jihoop-lang.github.io/libmath/?example=switches#playground).

[The Jihoop Project](https://jihoop-lang.github.io/) · [Apache 2.0](LICENSE)
