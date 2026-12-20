"""Compare the winding number proof with independent signed counts."""

from itertools import product
import random


def words():
    # Independent signed counts. Vary the parentheses and also reverse
    # compound paths, to check both orders of composition.
    rng = random.Random(6729)

    def path(steps):
        if not steps:
            return "refl(base)"
        if len(steps) == 1:
            return "loop" if steps[0] == 1 else "sym(loop)"
        n = rng.randrange(1, len(steps))
        return f"concat({path(steps[:n])}, base, {path(steps[n:])})"

    def integer(n):
        result = "zero"
        for _ in range(n if n >= 0 else -n - 1):
            result = f"suc({result})"
        return ("Above" if n >= 0 else "Below") + f"({result})"

    for size in range(6):
        for seq in product((-1, 1), repeat=size):
            loop = path(seq)
            for term, n in [(loop, sum(seq)), (f"sym({loop})", -sum(seq))]:
                yield f"Path(Int, winding({term}), {integer(n)})"


def run(tmp, compiler, invoke):
    source = tmp / "hit.jhp"
    include = 'import "@libmath/hit.jhp" *\n'
    checks = [f"theorem w{i}: {eq} {{ refl }}" for i, eq in enumerate(words())]
    for i in range(0, len(checks), 12):
        source.write_text(include + "\n".join(checks[i:i + 12]))
        invoke(compiler, "check", source)
    source.write_text(include + "theorem wrong: Path(Int, winding(sym(loop)), Above(zero)) { refl }")
    invoke(compiler, "check", source, status=1, error="Below(zero) != Above(zero)")
    ir = invoke(compiler, "emit-core", "examples/winding.jhp", output=None).stdout
    assert b"call count " in ir and b"fn count " in ir
    for name in (b"loopSpace", b"Cover", b"transport", b"winding", b"Circle"):
        assert name not in ir
    print(f"{len(checks)} windings, rejection of a wrong count and runtime erasure passed")
