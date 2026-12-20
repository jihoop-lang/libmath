"""Exercise the cubical library and its use by ordinary programs."""

from itertools import permutations, product


NEGATION = """
def neg(x: Bool) -> Bool { !x }
theorem involution(x: Bool) -> Path(Bool, neg(neg(x)), x) {
    if x { refl } else { refl }
}
def flip : Equiv(Bool, Bool) { equiv(neg, neg, involution, involution) }
"""


def permutation_program():
    # Exercise both orientations on every permutation of a three-point type.
    values = ("One", "Two", "Three")
    code = ["""type Digit = One | Two | Three
def upper(p: Path(Type, Digit, Digit)) -> Path(Type, Digit, Digit) {
    path i => hcomp(Type, Digit, j => { i = i1 => p(j) })
}
def lower(p: Path(Type, Digit, Digit)) -> Path(Type, Digit, Digit) {
    path i => comp(j => Type, Digit, { i = i0 => p(j) })
}
def cross(l: Path(Type, Digit, Digit), b: Path(Type, Digit, Digit), r: Path(Type, Digit, Digit))
    -> Path(Type, Digit, Digit) {
    path i => hcomp(Type, b(i), j => { i = i0 => l(j), i = i1 => r(j) })
}"""]
    tables = list(permutations(values))
    for i, perm in enumerate(tables):
        inv = [values[perm.index(k)] for k in values]
        for name, table in [(f"f{i}", perm), (f"g{i}", inv)]:
            arms = ", ".join(f"{x} => {y}" for x, y in zip(values, table))
            code.append(f"def {name}(x: Digit) -> Digit {{ match x {{ {arms} }} }}")
        proof = "fn x => match x { Three => refl, Two => refl, One => refl }"
        code.append(f"def e{i} : Equiv(Digit, Digit) {{ equiv(f{i}, g{i}, {proof}, {proof}) }}")
        for x, y in zip(values, perm):
            code.extend([
                f"theorem fw{i}{x} : Path(Digit, transport(ua(e{i}), {x}), {y}) {{ refl }}",
                f"theorem bw{i}{x} : Path(Digit, backwards(ua(e{i}), {y}), {x}) {{ refl }}",
                f"theorem up{i}{x} : Path(Digit, transport(upper(ua(e{i})), {x}), {y}) {{ refl }}",
                f"theorem dn{i}{x} : Path(Digit, transport(lower(ua(e{i})), {y}), {x}) {{ refl }}",
            ])
    # All 216 choices for the two sides and base, including noncommuting
    # permutations. Starting at left(x) must end at right(base(x)).
    for left, base, right in product(range(len(tables)), repeat=3):
        name = f"box{left}{base}{right}"
        code.append(f"def {name}: Path(Type,Digit,Digit) {{ cross(ua(e{left}),ua(e{base}),ua(e{right})) }}")
        for x, mid in zip(tables[left], tables[base]):
            y = tables[right][values.index(mid)]
            code.extend([
                f"theorem {name}Up{x}: Path(Digit, transport({name}, {x}), {y}) {{ refl }}",
                f"theorem {name}Dn{x}: Path(Digit, backwards({name}, {y}), {x}) {{ refl }}",
            ])
    return "\n".join(code)


def run(tmp, compiler, invoke):
    for path in ("foundations/cubical.jhp", "foundations/univalence.jhp"):
        invoke(compiler, "check", path)
        invoke(compiler, "build", path, "-o", tmp / "unused", status=1, error="missing main")
    src = tmp / "logic.jhp"
    prefix = 'import "@libmath/foundations/cubical.jhp" *\n'
    src.write_text(prefix + permutation_program())
    invoke(compiler, "check", src)
    # Pure code normalizes before lowering. An unused proof leaves no trace
    # in either the instruction stream or the executable.
    ir = invoke(compiler, "emit-core", "examples/univalence.jhp", output=None).stdout
    assert b"call toSwitch " in ir and b"call toBool " in ir
    for name in (b"ua", b"encode", b"decode", b"transport", b"equiv"):
        assert name not in ir
    program = "fn main() -> i64 { 42 }"
    paths = [tmp / "plain", tmp / "with-proof"]
    sealed = "opaque p(x:Bool)->Path(Bool,neg(neg(x)),x) { involution(x) }\n"
    for text, binary in zip((program, prefix + NEGATION + sealed + program), paths):
        src.write_text(text)
        invoke(compiler, "build", src, "-o", binary)
    assert paths[0].read_bytes() == paths[1].read_bytes()
    print("Library univalence, 6 permutations, 216 universe boxes and runtime erasure passed")
