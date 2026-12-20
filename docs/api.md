# Library reference

Press `/` to find a declaration such as `yonedaBeta`. Each module lists
its imports, public names and the source location of each declaration.
A `pub` beside an import indicates a re-export.

## Choose a module

The entry point is [mod.jhp](../mod.jhp). Choose a subject in the
[module guide](math.md#find-a-module) or import just the file you need.
Here is one application of the successor constructor from the
[natural numbers](../data/nat.jhp).

```jihoop check
import "@libmath/data/nat.jhp" { Nat, zero, suc }

def one : Nat { suc(zero) }
theorem successor : Path(Nat, one, suc(zero)) { refl }
```

See [jihoop kernel syntax](https://jihoop-lang.github.io/jihoop/docs/kernel/)
for how to read `def`, `theorem` and `Path` together.

## Finding proofs

Start with [the mathematics guide](math.md) to find an import for a
subject. For a particular lemma, search for its exact name, such as
`yonedaBeta`. Parameters in brackets can be inferred. A suffix like
`.{o, h}` introduces [universe levels](https://jihoop-lang.github.io/jihoop/docs/cubical/#universe-parameters).
A declaration marked `opaque` has a checked body whose implementation
stays hidden during conversion.
