"""Check installation from a Git dependency and the offline manuals."""

from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

from library import modules


def git(folder, *args):
    return subprocess.check_output(["git", "-C", folder, *args], text=True).strip()


def check_client(compiler, tmp):
    # Use only the package sources, excluding this project's tools and tests.
    source = tmp / "libmath"
    source.mkdir()
    for path in [Path("jihoop.jihoop"), *modules()]:
        (source / path).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, source / path)
    git(source, "init", "-q", "-b", "main")
    git(source, "add", ".")
    git(source, "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
        "-c", "commit.gpgSign=false", "commit", "-qm", "Test libmath")
    revision = git(source, "rev-parse", "HEAD")
    subprocess.run([compiler, "init", "client"], cwd=tmp, check=True, capture_output=True)
    project = tmp / "client"
    subprocess.run([compiler, "add", "libmath", "git", source.as_uri(), "branch", "main"],
                   cwd=project, check=True)
    subprocess.run([compiler, "fetch"], cwd=project, check=True)
    assert revision in (project / "jihoop.lock").read_text()
    source.rename(tmp / "unavailable")
    snippet = Path("README.md").read_text().split("```jihoop\n")[1].split("```")[0]
    (project / "proof.jhp").write_text(snippet)
    (project / "dotted.jhp").write_text("import libmath.data.nat\ndef z : nat.Nat { nat.zero }\n")
    (project / "root.jhp").write_text("import libmath\ndef z : Bool { true }\n")
    for file in ("proof.jhp", "dotted.jhp", "root.jhp"):
        subprocess.run([compiler, "check", "--offline", file], cwd=project, env={"PATH": ""}, check=True)
    print("Pinned Git package, README and dotted and root imports passed offline")


def check_docs(compiler):
    for language in ("", "ko"):
        docs = Path("docs") / language

        def read(*args):
            return subprocess.check_output([compiler, *args], env={"PATH": "", "JIHOOP_DOCS": str(docs)})

        index = (docs / "README.md").read_text()
        assert read("doc").decode().splitlines()[0] == index.splitlines()[0].removeprefix("# ")
        files = re.findall(r"^- \[.*?\]\((\w+)\.md\)", index, re.M)
        assert set(files) | {"README"} == {p.stem for p in docs.glob("*.md")}
        for name in files:
            assert read("doc", name) == (docs / f"{name}.md").read_bytes()
        if language:
            assert read("search", "요네다 보조정리").startswith(b"jihoop doc yoneda ")
            continue
        for query, name in (("Hartogs", "cardinal"), ("Kleisli", "monad"), ("Zariski", "geometry"),
                            ("Moore normalization", "derived"), ("quotientJacobian", "differential"),
                            ("hodgeFirstPage", "derham"), ("principalSectionEquiv", "affine"),
                            ("glueUniversal", "gluing"), ("lineSecondPage", "projective"),
                            ("twistOverlapValue", "twists"), ("framedSheafIso", "bundles")):
            assert read("search", query).startswith(f"jihoop doc {name} ".encode()), query
    print("Both offline manuals and searches passed")


if __name__ == "__main__":
    compiler = Path(sys.argv[1]).resolve()
    with tempfile.TemporaryDirectory(dir="out") as work:
        check_client(compiler, Path(work).resolve())
    check_docs(compiler)
