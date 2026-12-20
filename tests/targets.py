"""Run the library clients and check the proofs on each supported compiler host."""

import os
from pathlib import Path
import platform
import shutil
import sys
import tempfile

from library import modules
from run import CASES, COMPILER, FAILURES, invoke, verify_image

CORE = Path(sys.argv[2]).resolve()
HOST = platform.machine()
OTHER = "aarch64" if HOST == "x86_64" else "x86_64"
TARGETS = (HOST, OTHER, "wasm32")


def runner(host, root=None):
    if host == HOST:
        return []
    if host == "wasm32":
        node = shutil.which(os.environ.get("NODE", "node"))
        if not node:
            raise SystemExit("Set NODE to a Node.js executable")
        args = [node, "--no-warnings", Path("scripts/wasi.cjs").resolve()]
        return args + (["--dir", root] if root else [])
    key = "QEMU_" + host.upper()
    qemu = shutil.which(os.environ.get(key, f"qemu-{host}"))
    if not qemu:
        raise SystemExit(f"Set {key} to the path of qemu-{host}")
    return [Path(qemu).absolute()]


def clients(tmp, target, flags):
    image = tmp / "client"
    engine = runner(target)
    last = None
    for source, args, status, output in CASES:
        if source != last:
            invoke(COMPILER, "build", "--offline", "--target", target, *flags, source, "-o", image, timeout=60)
            if target == "wasm32":
                assert image.read_bytes().startswith(b"\0asm")
            else:
                verify_image(image, target)
            last = source
        invoke(*engine, image, *args, status=status, output=output)
    print(target, flags or "default", len(CASES), "client programs passed")


def workspace(root):
    # WASI sees only this tree. Use the same relative package paths on all hosts.
    for path in modules() + [Path("jihoop.jihoop")]:
        dest = root / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, dest)
    shutil.copytree("tests", root / "tests", ignore=shutil.ignore_patterns(".jihoop", "__pycache__"))
    shutil.copytree(CORE / "lib", root / "lib")
    (root / "bin").mkdir()


def check_host(root, host, flags):
    compiler = root / "bin" / host
    invoke(COMPILER, "build", *flags, "--target", host, CORE / "compiler/main.jhp", "-o", compiler)
    command = [*runner(host, root), compiler]

    def check(*args, **kwargs):
        invoke(*command, *args, cwd=root, timeout=90, **kwargs)

    for library, program in (
        ("foundations/univalence", "cubical"), ("algebra/f2", "tactics"), ("hit", "hit"),
        ("families", "families"), ("algebra", "algebra"), ("cardinal", "cardinal"),
        ("geometry", "scheme"), ("topology/torusgroup", "torusgroup"), ("topology", "topology"),
        ("topology/abelianization", "eightgroup"), ("foundations/settrunc", "settrunc"),
        ("algebra/quotgroup", "quotient"), ("topology/winding", "pathfields"),
        ("algebra/image", "firstiso"), ("algebra/modtwo", "modtwo"), ("category/yoneda", "yoneda"),
        ("category/kleisli", "monad"), ("data/rose", "rose"), ("inductive", "inductive"),
    ):
        check("check", "--offline", f"{library}.jhp")
        check("build", "--offline", *flags, f"tests/{program}.jhp", "-o", "program")
        invoke(*runner(host), root / "program", status=42)
    for library in ("derived/core", "derived/affine", "derived/spec", "derived",
                    "tests/math", "tests/hodgepage", "tests/linebundle", "tests/linecharts"):
        check("check", "--offline", f"{library}.jhp")
    for path, text in FAILURES.items():
        check("check", "--offline", path, status=1, error=text)
    print(host, flags or "default", "compiler host proofs and diagnostics passed")


if __name__ == "__main__":
    for host in TARGETS:
        runner(host)
    with tempfile.TemporaryDirectory(dir="out") as work:
        root = Path(work).resolve()
        workspace(root)
        for flags in ((), ("-O3",)):
            for target in TARGETS:
                clients(root, target, flags)
                check_host(root, target, flags)
