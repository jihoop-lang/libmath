"""Check the library as a package, as individual modules and from real clients."""

from pathlib import Path
import os
import platform
import re
import struct
import subprocess
import sys
import tempfile

from library import modules as library_modules

import cubical
import derived
import differential
import families
import hit

COMPILER = Path(sys.argv[1]).resolve()
ENV = {**os.environ, "PATH": ""}
CASES = [
    ("examples/modules/groups.jhp", [], 0, "1 + 1 = 0\n1 + 1 + 1 = 1\n"),
    ("examples/univalence.jhp", [], 0, "Off\nfalse\n"),
    ("examples/univalence.jhp", ["on"], 0, "On\ntrue\n"),
    ("tests/cubical.jhp", [], 42, ""),
    ("examples/tactics.jhp", [], 0, "red -> green -> amber -> red\n"),
    ("tests/tactics.jhp", [], 42, ""),
    ("tests/tactics.jhp", ["true"], 2, ""),
    ("examples/circle.jhp", [], 0, "start    true\n1 turn   false\n2 turns  true\n"),
    ("examples/circle.jhp", ["off"], 0, "start    false\n1 turn   true\n2 turns  false\n"),
    ("examples/winding.jhp", [], 0, "forward    1\nreverse    -1\ntwice      2\nround trip 0\n"),
    ("examples/torus.jhp", [], 0, "east    (1, 0)\nnorth   (0, 1)\nmixed   (2, -1)\nsquare  (0, 0)\n"),
    ("examples/eight.jhp", [], 0, "ab -> ab\nba -> ba\nabBA -> 1\nabAB -> abAB\naBbAba -> ba\n"),
    ("examples/eight.jhp", ["", "Aa", "Bba", "aabA"], 0, " -> 1\nAa -> 1\nBba -> a\naabA -> aabA\n"),
    ("tests/eightgroup.jhp", [], 42, ""),
    ("tests/eightgroup.jhp", ["swap"], 2, ""),
    ("tests/torusgroup.jhp", [], 42, ""),
    ("tests/torusgroup.jhp", ["reverse"], 2, ""),
    ("tests/topology.jhp", [], 42, ""),
    ("tests/topology.jhp", ["reverse"], 2, ""),
    ("tests/settrunc.jhp", [], 42, ""),
    ("tests/settrunc.jhp", ["x"], 2, ""),
    ("tests/pathfields.jhp", [], 42, ""),
    ("tests/pathfields.jhp", ["x"], 2, ""),
    ("tests/quotient.jhp", [], 42, ""),
    ("tests/quotient.jhp", ["x"], 2, ""),
    ("tests/firstiso.jhp", [], 42, ""),
    ("tests/firstiso.jhp", ["x"], 2, ""),
    ("tests/modtwo.jhp", [], 42, ""),
    ("tests/modtwo.jhp", ["x"], 2, ""),
    ("examples/modtwo.jhp", [], 0, "[-3]        1\n[5]         1\n[-3] + [5]  0\n[5] + [2]   1\n"),
    ("tests/hit.jhp", [], 42, ""),
    ("tests/hit.jhp", ["turn"], 2, ""),
    ("examples/grove.jhp", [], 0, "before   mixed\nswapped  mixed\npainted  green\n"),
    ("examples/grove.jhp", ["green"], 0, "before   green\nswapped  green\npainted  green\n"),
    ("examples/sheets.jhp", [], 0, "start    red\n1 turn   blue\n2 turns  red\n"),
    ("examples/sheets.jhp", ["blue"], 0, "start    blue\n1 turn   red\n2 turns  blue\n"),
    ("tests/families.jhp", [], 42, ""),
    ("tests/families.jhp", ["turn"], 2, ""),
    ("examples/orientation.jhp", [], 0, "one turn     +\nchange sign  -\n"),
    ("examples/orientation.jhp", ["reverse"], 0, "one turn     -\nchange sign  +\n"),
    ("examples/f2.jhp", [], 0, "x y  x+y x*y\n0 0   0   0\n0 1   1   0\n1 0   1   0\n1 1   0   1\n"),
    ("tests/algebra.jhp", [], 42, ""),
    ("tests/algebra.jhp", ["odd"], 2, ""),
    ("examples/cardinal.jhp", [], 0,
     "row 0     0101\nrow 1     1110\nrow 2     1000\nrow 3     0110\ndiagonal  0100\nmissing   1011\n"),
    ("examples/cardinal.jhp", ["01", "11"], 0,
     "row 0     01\nrow 1     11\ndiagonal  01\nmissing   10\n"),
    ("tests/cardinal.jhp", [], 42, ""),
    ("tests/cardinal.jhp", ["right"], 2, ""),
    ("examples/scheme.jhp", [], 0,
     "Spec(F2 x F2)\na       D(a)    glue(L,R)\n(0,0)   {}      (0,0)\n"
     "(1,0)   {L}     (1,0)\n(0,1)   {R}     (0,1)\n(1,1)   {L, R}  (1,1)\n"),
    ("tests/scheme.jhp", [], 42, ""),
    ("tests/scheme.jhp", ["right"], 2, ""),
    ("examples/differential.jhp", [], 0, differential.OUTPUT),
    ("examples/node.jhp", [], 0, differential.NODE_OUTPUT),
    ("examples/plane.jhp", [], 0, differential.PLANE_OUTPUT),
    ("examples/projective.jhp", [], 0, differential.PROJECTIVE_OUTPUT),
    ("examples/derived.jhp", [], 0, derived.OUTPUT),
    ("examples/shift.jhp", [], 0, derived.SHIFT_OUTPUT),
    ("examples/yoneda.jhp", [], 0,
     "identity    on   off\nswap        off  on\nboth left   on   on\nboth right  off  off\n"),
    ("tests/yoneda.jhp", [], 42, ""),
    ("tests/yoneda.jhp", ["odd"], 2, ""),
    ("examples/monad.jhp", [], 0,
     "start off\nbuttons      lamp  flips\non   flip    off   odd\nflip on      on    odd\n"
     "flip flip    off   even\non   off     off   even\n"),
    ("examples/monad.jhp", ["on"], 0,
     "start on\nbuttons      lamp  flips\non   flip    off   odd\nflip on      on    odd\n"
     "flip flip    on    even\non   off     off   even\n"),
    ("tests/monad.jhp", [], 42, ""),
    ("tests/monad.jhp", ["true"], 2, ""),
    ("examples/rose.jhp", [], 0, "true labels  even\nall true     even\n"),
    ("examples/rose.jhp", ["x"], 0, "true labels  odd\nall true     even\n"),
    ("tests/rose.jhp", [], 42, ""),
    ("tests/rose.jhp", ["x"], 2, ""),
    ("examples/context.jhp", [], 0, "choose(true)      true\nchoose(false)(x)  false\n"),
    ("examples/context.jhp", ["x"], 0, "choose(true)      true\nchoose(false)(x)  true\n"),
    ("tests/inductive.jhp", [], 42, ""),
    ("tests/inductive.jhp", ["x"], 2, ""),
]
FAILURES = {
    "tests/inductive_bad.jhp": "Ty(emptyCtx) != Ty(extend(emptyCtx, bitTy(emptyCtx)))",
    "tests/rose_bad.jhp": "nested parameter must occur as a whole field",
    "tests/eight_bad.jhp": "refl endpoints differ",
    "tests/algebra_bad.jhp": "refl endpoints differ (false != true)",
    "tests/cardinal_bad.jhp": "refl endpoints differ (false != true)",
    "tests/scheme_bad.jhp": "refl endpoints differ (false != true)",
    "tests/yoneda_bad.jhp": "refl endpoints differ",
    "tests/monad_bad.jhp": "refl endpoints differ",
    "tests/cubical_bad.jhp": "refl endpoints differ",
    "tests/hit_bad.jhp": "constructor boundary mismatch at i0",
    "tests/settrunc_bad.jhp": "constructor boundary mismatch at i1",
    "tests/quotient_bad.jhp": "constructor boundary mismatch at i1 (a != b)",
    "tests/families_bad.jhp": "Vec(Bool, zero) != Vec(Bool, suc(zero))",
}


def invoke(*args, status=0, output="", error=None, stdin=None, env=ENV, cwd=None, timeout=15):
    proc = subprocess.run(args, input=stdin, capture_output=True, env=env, cwd=cwd, timeout=timeout)
    ok = proc.returncode == status
    if output is not None:
        ok &= proc.stdout == output.encode()
    if error is None:
        ok &= not proc.stderr
    else:
        ok &= error.encode() in proc.stderr
    if not ok:
        raise AssertionError(
            f"{args} expected exit {status}, stdout {output!r}, error {error!r}\n"
            f"got {proc.returncode}, {proc.stdout[:512]!r}, {proc.stderr[:1024]!r}"
        )
    return proc


def verify_image(path, machine=platform.machine()):
    image = path.read_bytes()
    assert image[:7] == b"\x7fELF\x02\x01\x01"
    assert struct.unpack_from("<HH", image, 16) == (2, {"x86_64": 62, "aarch64": 183}[machine])
    entry, offset = struct.unpack_from("<QQ", image, 24)
    step, count = struct.unpack_from("<HH", image, 54)
    segments = [struct.unpack_from("<IIQQQQQQ", image, offset + i * step) for i in range(count)]
    assert [(s[0], s[1]) for s in segments] == [(1, 4), (1, 5), (0x6474E551, 6)]
    assert entry == segments[1][3]
    for _, _, pos, addr, _, size, mem, align in segments:
        assert pos + size <= len(image) and size == mem
        assert pos % align == addr % align
    return image


def positive(tmp):
    binary = tmp / "program with spaces"
    for path, args, status, output in CASES:
        invoke(COMPILER, "check", path)
        invoke(COMPILER, "build", path, "-o", binary)
        verify_image(binary)
        invoke(binary, *args, status=status, output=output)
        invoke(COMPILER, "run", path, "--", *args, status=status, output=output)
        invoke(COMPILER, "run", "-O3", path, "--", *args, status=status, output=output)
    for path, text in FAILURES.items():
        for cmd in (("check", path), ("build", path, "-o", binary)):
            invoke(COMPILER, *cmd, status=1, error=text)
    print(len(CASES), "native programs and", len(FAILURES), "rejected proofs passed")


def documentation(tmp):
    source = tmp / "proof.jhp"
    total = 0
    for page in sorted(Path("docs").glob("*.md")):
        def snippets(path):
            return re.findall(r"^```jihoop (check|run)\n(.*?)^```$", path.read_text(), re.S | re.M)
        blocks = snippets(page)
        assert blocks == snippets(page.parent / "ko" / page.name), page
        for mode, code in blocks:
            source.write_text(code)
            expected = "10\n" if mode == "run" and page.stem == "cardinal" else ""
            invoke(COMPILER, mode, "--offline", source, output=expected)
            total += 1
    print(total, "bilingual examples passed")


def library_imports(tmp):
    for name in (
        "math", "bilinear", "quotlinear", "extension", "cokernel", "idealproduct", "reduction", "radical",
        "derivation", "kahler", "localderivation", "locforms", "regular", "transitivity", "epiforms",
        "quotientderivation", "conormal", "pointtangent", "pointfiber", "polynomial", "hypersurface", "jacobian",
        "node", "inversion", "laurent", "laurentdivision", "laurentsplit", "line", "residue", "linecomparison", "linepage",
        "gluespace", "glueuniversal", "gluestalk", "gluegenerators", "gluescheme", "glueidentity", "gluepushout", "glueintersection",
        "gluelocal", "gluecoordinates", "schemeover", "affinepoints", "awaydetection", "affinerecovery", "affineprincipal",
        "separation", "reducedspec", "closedimmersion", "closeduniversal",
        "sheaves", "sheavesdescent", "sheavesframe", "framed", "framedpoints",
        "linebundle", "linecharts",
        "charts", "chartsaffine", "chartsprojective",
        "projectivescheme", "projectivemarked", "projectiveconstants", "twists", "twistsmonomials",
        "cohomology", "cohomologymodule", "cup", "graded", "cech", "cechgluing", "cechrows", "cechtotal",
        "cechtotalmap", "cechcomparison", "cechderham", "cechnested", "cechsplit",
        "forms", "exterior", "wedge", "alternating", "exteriorsquare", "wedgeassoc", "productrule",
        "derham", "derhamcup", "relatived", "pullback", "pullcomplex", "pullcohomology",
        "hodge", "hodgepage", "hodgeclasses", "dualforms", "dualquotient", "dualtable", "polyline", "plane",
    ):
        invoke(COMPILER, "check", "--offline", f"tests/{name}.jhp")
    # This joint proof uses the full exterior complexes, their comparison
    # with the two-term models and the independent Laurent computation.
    invoke(COMPILER, "check", "--offline", "--cubical-total", "48000000",
           "tests/laurentcomparison.jhp", timeout=30)

    # Compare the actual module sheaf on the glued scheme with the
    # Laurent calculation in all degrees of the twist.
    invoke(COMPILER, "check", "--offline", "--cubical-total", "64000000",
           "tests/projectivelinebundle.jhp", timeout=30)

    # Joint proofs assemble the scheme or compare chart representatives.
    for name in (
        "projectiveprojection", "projectivepoints", "projectiveglobal", "projectiveswap",
        "projectiverecovery", "projectivelocal", "projectivenonaffine",
        "twistsvalues", "twistslinear", "twistsserre", "twistsproduct", "twistsbilinear", "twistsaction",
        "affinemaps", "affinemapspoints", "chartsmodel",
    ):
        invoke(COMPILER, "check", "--offline", "--cubical-total", "32000000",
               f"tests/{name}.jhp", timeout=30)

    # Every module must work on its own with the default limits.
    modules = library_modules()
    assert modules and Path("mod.jhp") in modules
    for path in modules:
        invoke(COMPILER, "check", path)

    source = tmp / "library.jhp"
    # Open every public name into one scope. Give the two whole-library
    # checks extra total work and time to catch name collisions and order dependencies.
    # Imported declarations share a single cumulative normalization counter.
    # Scale only that counter with the number of files in this synthetic input.
    combined_work = str(500_000 * len(modules))
    for order in (modules, reversed(modules)):
        source.write_text("".join(f'import "@libmath/{p}" *\n' for p in order))
        invoke(COMPILER, "check", "--cubical-total", combined_work, source, timeout=60)

    # Writer, vectors and spaces need products, naturals and sets. Their
    # clients can still supply their own group, integers and univalence.
    source.write_text('import "@libmath/category/writer.jhp" *\n'
                      'import "@libmath/data/vector.jhp" *\n'
                      'import "@libmath/geometry/space.jhp" *\n'
                      'import "@libmath/data/nat.jhp" *\n'
                      'import "@libmath/foundations/unit.jhp" *\n'
                      'import "@libmath/foundations/product.jhp" *\n'
                      'def Group : Type {Bool}\ndef Int : Type {Bool}\ndef univalence : Bool {true}\n'
                      'theorem firstLog : Path(Type, Written(One, Bool, suc(zero)), Prod(One, Bool)) {refl}\n')
    invoke(COMPILER, "check", "--offline", source)

    # Ring diagrams use the group homomorphism laws without loading
    # the isomorphism library or the proof of univalence.
    source.write_text('import "@libmath/derived/simplicial.jhp" *\n'
                      'import "@libmath/algebra/grouphom.jhp" *\n'
                      'import "@libmath/algebra/ring.jhp" *\n'
                      'import "@libmath/algebra/ringhom.jhp" *\n'
                      'def GroupIso : Type {Bool}\ndef univalence : Bool {true}\n'
                      'def underlying[A: Type](C: CommRing(A)) -> GroupHom(A, A, additive(fst(C)), '
                      'additive(fst(C))) {addHom[A, A](C, C, idRingHom(C))}\n')
    invoke(COMPILER, "check", "--offline", source)

    # Algebra does not pull in the circle. Abelianization needs the
    # figure eight and torus, leaving Sphere and Wedge free for clients.
    source.write_text('import "@libmath/algebra.jhp" *\nhit Circle { base: Circle }\n'
                      'theorem oddOne : Path(Bool, oddInt(up(intZero)), true) { refl }\n')
    invoke(COMPILER, "check", source)
    source.write_text('import "@libmath/topology/abelianization.jhp" *\n'
                      'import "@libmath/topology/eightgroup.jhp" *\n'
                      'import "@libmath/topology/torusgroup.jhp" *\n'
                      'hit Sphere { pole: Sphere }\ndef Wedge : Type { Bool }\n'
                      'theorem degree : Path(Lattice, fst(eightDegrees)(classA), eastDegree) { refl }\n')
    invoke(COMPILER, "check", source)

    # These orders exercise normalization of groupLine and fieldUnits
    # alongside the categories, presheaves and monads.
    orders = (
        ("algebra", "topology/loopparity", "hit", "topology", "topology/abelianization",
         "topology/wordstack", "families", "data/rose", "data/ackermann", "inductive",
         "category/yoneda", "category/groupcategory", "category/writer", "category/kleisli"),
        ("topology/abelianization", "data/ackermann", "topology", "data/rose", "category/groupcategory",
         "families", "algebra", "topology/loopparity", "topology/wordstack", "category/yoneda",
         "inductive", "hit", "category/kleisli", "category/writer"),
        ("hit", "category/yoneda", "category/groupcategory", "inductive", "topology", "families",
         "algebra", "topology/loopparity", "topology/wordstack", "category/writer", "category/kleisli",
         "data/ackermann", "data/rose", "topology/abelianization"),
    )
    client = Path("tests/yoneda.jhp").resolve()
    for order in orders:
        imports = "".join(f'import "@libmath/{name}.jhp" *\n' for name in order)
        source.write_text(imports)
        invoke(COMPILER, "check", source)
        # Leave room for a client under the old whole-unit limit in every order.
        source.write_text(imports + f'include "{client}"\n')
        invoke(COMPILER, "check", "--cubical-total", "4000000", source)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(dir="out") as folder:
        root = Path(folder)
        (root / "jihoop.jihoop").write_text('dep libmath path "../.."\n')
        positive(root)
        cubical.run(root, COMPILER, invoke)
        hit.run(root, COMPILER, invoke)
        families.run(root, COMPILER, invoke)
        differential.run(root, COMPILER, invoke)
        derived.run(root, COMPILER, invoke)
        documentation(root)
        library_imports(root)
        print("Each module checked individually and all modules checked together in both orders")
