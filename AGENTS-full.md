# libmath development guide

## Modules and proofs

Keep the root imports and individual `@libmath/` paths usable. The projects
under `examples/` and `tests/` point to the local checkout. When a proof
repeats an argument, look for a lemma in the narrowest shared subject.
Keep assumptions explicit and test where clients use the result.

- Check individual modules under the default limits. For example,
  `jihoop check --offline foundations/univalence.jhp` checks one module.
  Use `jihoop build --offline` to check the public root when it changes.
- Check imports together when moving definitions or changing exports.
  The library tests load modules in both orders to expose collisions.
  Keep any larger work or time budget local to the calculation that needs
  it. See the [proof checks](docs/tests.md) for existing examples.
- Compare executable results with independent calculations where possible.
  Pair an accepted theorem with the relevant rejected claim. For proof
  replay, check the exported proof against its expected goals.

## Focused checks

Choose cases from [tests/main.jhp](tests/main.jhp) and the
[optional groups](tests/optional.jhp). Run commands from the library root.

| Change | Cases and prerequisites |
| --- | --- |
| [Switch lesson](docs/math.md) | `programs/switches`, `library/switch_goal`, `library/switch_once` |
| Cubical clients | `programs/winding`, `programs/cubical`, `rejected/algebra` |
| Public imports and package use | `imports/math`, `package/offline` with Git |
| Independent replay | `replay/switches` with a matching `jproof` on `PATH` |
| Generated proofs and targets | Select `generators` or `targets/cross` for the relevant change |

The optional `cross` group needs Linux, Node.js, QEMU and compiler sources.
The `agda` group requires Agda. For the [website](site/README.md), keep
compiler and Folio pins in `site/builder/`. Use `site/sources` for source
checks and reserve `jihoop ci site` for integration work.

## Shared tools

Look for problems in dependencies even when only this project shows them.
When you copy a helper, rely on a private API, pack typed values into an
integer or rebuild arguments as text, reduce the problem to a small example.
Check the public API, the revision in use and other callers. Prefer an
existing operation and improve its examples if it was hard to find.

A missing mathematical lemma belongs with its subject here. For a
compiler or proof checker issue, isolate the smallest accepted and rejected
programs, check them against the selected Jihoop revision, then rerun the
libmath client. Avoid broadening the trusted assumptions of a proof.

Fix shared behavior in the component that owns it. Use the smallest useful
change here and test both the owner and the original workflow, including
boundaries and failures. Remove obsolete workarounds. If an upstream fix
is out of scope or its source is unavailable, report the reproducer, impact,
paths, proposed fix and when any remaining workaround can go.

Treat `.jihoop/deps` as a cache. Edit the source checkout. From the consumer
use `jihoop path NAME` to check resolution and `jihoop fetch --local NAME DIR`
to fetch a locked commit. Use `jihoop update NAME --local DIR` to select a
new local commit when intended. Verify the revision before testing.

## Tests and CI

Keep the entry, dependencies and resources in [project.jhp](project.jhp),
targets in [build.jhp](build.jhp) and repeatable jobs in [ci.jhp](ci.jhp).
Write scripts and helpers in Jihoop. Use `std.task` with separate arguments.
Register one file per topic with `pub import` in `tests/main.jhp` or use
`tests/optional.jhp` for groups that need extra tools. Use `std.testing` and
put shared helpers under `testing/`. Do not add private runners.

Give each `pub fn test_name` a stable ID, a short behavior description and
an observable expectation. Use `jihoop test --groups`, `jihoop test --list`
and `jihoop test --show GROUP/CASE` to choose cases. Run each new case by
ID and its group when relevant. Check affected script modes and arguments.
Write guides, default docs and examples in English. Put Korean translations
in `*.ko.md` or `docs/ko/`. Test behavior independently of each edition's
examples. Check changed links, examples and workflow commands.

In each checkout, read the README and local instructions, check Git status
and preserve local work. Reuse valid caches. Leave full suites,
installation sweeps and unrelated optional checks to CI unless requested
or needed to reproduce a failure. Push commits or tags only when authorized.
Report the commit or tag, local results and an Actions link. Leave CI,
deployments and releases running unless asked to monitor them.
