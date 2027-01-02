# Working on libmath

Read the [README](README.md), check `git status` and preserve local edits.

- Keep [mod.jhp](mod.jhp) focused on the basic subjects. Preserve public
  imports and place reusable lemmas with the definitions they depend on.
- Check a proof in its own module and in an affected client. For changed
  hypotheses, include an example that must be rejected.

Use `jihoop test --list` to find a client. For the switch lesson, run
`jihoop test --offline programs/switches library/switch_once`.
Leave full suites to CI. Push only when authorized. Monitor CI only on request.

Use the relevant section of [AGENTS-full.md](AGENTS-full.md) for
[modules and proofs](AGENTS-full.md#modules-and-proofs),
[focused checks](AGENTS-full.md#focused-checks),
[shared tools](AGENTS-full.md#shared-tools)
or [tests and CI](AGENTS-full.md#tests-and-ci).
