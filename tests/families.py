"""Exercise simultaneous induction, indexed fibers and their interaction."""

from pathlib import Path
import random


LIB_BAD = [
    ("def bad: Bool { vecHead(vnil(Bool)) }", "cannot infer type argument"),
    ("def bad: Bool { vecHead[Bool,suc(zero)](vcons(Bool,zero,true,vnil(Bool))) }", "type mismatch"),
    ("def bad: Tree(Bool,zero) { node(Bool,zero,true,bare(Bool)) }", "type mismatch"),
    ("def bad: Forest(Bool,zero) { bare(Circle) }", "type mismatch"),
    ("def bad(x: Tree(Bool,zero)) -> Forest(Bool,zero) { x }", "type mismatch"),
    ("def bad[x:Circle](v:Sheet(x)) -> Color(x) { match v { red=>true, blue=>false, "
     "rise(i)=>uaLine(colorSwap,false,i), fall(i)=>uaLine(colorSwap,true,i) } }", "boundary mismatch"),
    ("theorem bad: Path(Bool,dye(turnSheet(red)),true) { refl }", "refl endpoints differ"),
    # Matching at a repeated or fixed index must not introduce axiom K.
    ("theorem bad(A:Type,x:A,p:Id(A,x,x)) -> Path(Id(A,x,x),p,same(A,x)) { match p { same=>refl } }",
     "refl endpoints differ"),
    ("theorem bad(A:Type,x:A,p:Id(A,x,x)) -> Path(Id(A,x,x),p,same(A,x)) { "
     "match p return { Id(y,e) => Path(Id(A,x,x),e,same(A,x)) } { same=>refl } }", "type mismatch"),
    ("theorem bad: Path(Id(Circle,base,base),pathToId(loop),same(Circle,base)) { refl }",
     "refl endpoints differ"),
    ("theorem bad: Path(Bool,dye(transport(path i=>Sheet(loop(i)),red)),dye(red)) { refl }",
     "refl endpoints differ"),
]


def moves():
    # The parameter carries a label through ua(successor) or its inverse.
    # A loop in the index adds a separate signed step in the integer cover.
    header = """hit Ticket(A: Type) : Circle -> Type { issue(z: A): Ticket(A, base) }
def redeem[x: Circle](v: Ticket(Int, x)) -> Cover(x) { match v { issue(z) => z } }
"""
    choices = []
    for label in (-1, 1):
        for index in (-1, 1):
            name = "move" + str(len(choices))
            choices.append((name, label + index))
            i = "i" if label > 0 else "~i"
            j = "i" if index > 0 else "~i"
            header += (f"def {name}(v:Ticket(Int,base)) -> Ticket(Int,base) {{\n"
                       f"    transport(path i => Ticket(ua(successor,{i}),loop({j})),v)\n}}\n")
    rng = random.Random(150)
    runs = [[choice] * n for n in range(1, 16) for choice in choices]
    runs += [[rng.choice(choices) for _ in range(1 + i % 15)] for i in range(60)]
    checks = []
    for i, seq in enumerate(runs):
        term = "issue(Int,Above(zero))"
        result = 0
        for name, delta in seq:
            term = f"{name}({term})"
            result += delta
        n = result if result >= 0 else -1 - result
        expected = ("Above" if result >= 0 else "Below") + "(" + "suc(" * n + "zero" + ")" * (n + 1)
        checks.append(f"theorem t{i}: Path(Int,redeem({term}),{expected}) {{ refl }}")
    return header, checks


def run(tmp, compiler, invoke):
    src = tmp / "families.jhp"
    include = 'import "@libmath/families.jhp" *\n'
    for snippet, message in LIB_BAD:
        src.write_text(include + snippet + "\n")
        try:
            invoke(compiler, "check", src, status=1, error=message)
        except AssertionError as exc:
            raise AssertionError(snippet) from exc
    rejected = len(LIB_BAD)
    header, checks = moves()
    winding = 'import "@libmath/hit.jhp" *\n'
    for offset in range(0, len(checks), 8):
        src.write_text(winding + header + "\n".join(checks[offset:offset + 8]))
        invoke(compiler, "check", src)
    # Keep every corner of the indexed square unchanged but exchange
    # the axes in the interior. An open edge must detect the mistake.
    square = Path("tests/families.jhp").read_text()
    wrong = square.replace("panel(_, i, j) => loop(j)", "panel(_, i, j) => loop(i)")
    assert square != wrong
    src.write_text(wrong)
    invoke(compiler, "check", src, status=1, error="boundary mismatch at i0 (loop(i) != base)")
    rejected += 1
    for name in ("grove", "sheets"):
        ir = invoke(compiler, "emit-core", f"examples/{name}.jhp", output=None).stdout
        for symbol in (b"Tree", b"Forest", b"Sheet", b"transport", b"match ", b"uaLine"):
            assert symbol not in ir
    print(f"{len(checks)} indexed transports and {rejected} rejections passed")
