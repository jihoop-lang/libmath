# libmath

[Jihoop package guide](ORIGINAL.md) · [복구 통합 안내](RECOVERY.ko.md) · [Lambda guide](LAMBDA.md) · [Lambda 한국어 사용법](LAMBDA.ko.md) · [Proof checks](https://github.com/jihoop-lang/libmath/actions/workflows/test.yml)

Machine-checked mathematics for [Jihoop](https://github.com/jihoop-lang/jihoop), from cubical foundations and algebra to topology and derived geometry.

The primary package uses Jihoop's original `.jhp` language and `project.jhp`.
CI pins the [Jihoop 0.33.0 recovery candidate](https://github.com/jihoop-lang/jihoop/tree/bbb30e4bd93c099b958e2214d8534cecc19d0c50) by its exact source commit.
The independent [Jihoop Lambda](https://github.com/jihoop-lang/jihoop-lambda) edition
and historical Aleph `.jihoop` sources are preserved in this checkout.

## Try a proof with Jihoop

Use the matching 0.33.0 toolchain (see the pinned [compiler's build instructions](https://github.com/jihoop-lang/jihoop/blob/bbb30e4bd93c099b958e2214d8534cecc19d0c50/RECOVERY.md))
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

## Jihoop Lambda edition

The native `.jhl` edition remains available: 1,646 library modules, 321
proof files and seven runnable programs. Use the independent Lambda toolchain,
not the 0.33 `.jhp` compiler, for this edition.

```sh
jihoop run examples/vote.jhl -- 1011 1110 0010
jihoop prove mod.jhl
jihoop test
```

The example prints `1010`. The [public Lambda root](mod.jhl) checks 403
theorems in 174 files. The independent [Lambda CI lane](.github/workflows/test.yml)
also checks all 2,962 theorems in the library and proof files together.
See [the Lambda guide](LAMBDA.md) for its project format, library imports and examples.

## Releases and the online manual

The published [libmath 0.2.2 release](https://github.com/jihoop-lang/libmath/releases/tag/v0.2.2)
and its tags and assets are unchanged; the current source integration does not create a new libmath release.
The [English manual](https://jihoop-lang.github.io/libmath/docs/),
[한국어 문서](https://jihoop-lang.github.io/libmath/docs/ko/) and
[historical playground](https://jihoop-lang.github.io/libmath/?example=switches#playground)
continue to use the existing Jihoop 0.30-era website toolchain, including the earlier
`.jihoop` lamp example. The browser environment is not the 0.33.0 compiler.

[The Jihoop Project](https://jihoop-lang.github.io/) · [Apache 2.0](LICENSE)
