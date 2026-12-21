# Working on libmath

Reduce repeated proof workarounds to a small example. Distinguish a missing
lemma from a checker or elaboration limitation in Jihoop. Keep a rejected
example when changing a proof rule.

Use `./dev test` and `./dev test --script` for proof generators. Exercise `./dev
test --cross` after changes affecting compiled clients or host behavior.

In a sibling checkout, see `../.github/AGENTS.md` for cross-project guidance.
