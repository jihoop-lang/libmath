"""Present a package checkout as @libmath in Folio and the browser worker."""

import json
from pathlib import Path
import re
import sys

from library import modules


def write(dest, name, data):
    (dest / name).write_text(json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(",", ":")))


def stage(work, core):
    dest = work / "dist"
    files = {str(p.relative_to(core)): p.read_text() for p in (core / "lib").rglob("*.jhp")}
    sources = {str(p) for p in modules()}
    for source in sources:
        key = f"lib/libmath/{source}"
        files[key] = Path(source).read_text()
        target = work / key
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(files[key])
    write(dest, "lib.json", files)
    examples = {str(p): p.read_text() for p in Path("examples").rglob("*.jhp")}
    write(dest, "examples.json", examples)

    # Keep Markdown links relative to the actual source files on GitHub.
    # For the web manual only, point module links to the generated API.
    def reference(match):
        prefix, name = match.groups()
        return f"]({prefix}lib/libmath/{name})" if name in sources else match[0]

    for doc in Path("docs").rglob("*.md"):
        (work / doc.parent).mkdir(parents=True, exist_ok=True)
        markdown = re.sub(r"\]\(((?:\.\./)+)([^)\s]+\.jhp)\)", reference, doc.read_text())
        (work / doc).write_text(markdown)


def source_links(dest):
    # Public source files live at the package root. The web URLs retain
    # the @libmath module hierarchy, including the original declaration IDs.
    root = "https://github.com/jihoop-lang/libmath/blob/main/"
    for page in (dest / "docs").glob("**/api/libmath/**/index.html"):
        html = page.read_text()
        page.write_text(html.replace(root + "lib/libmath/", root))


if __name__ == "__main__":
    if sys.argv[1] == "stage":
        stage(Path(sys.argv[2]), Path(sys.argv[3]))
    elif sys.argv[1] == "links":
        source_links(Path(sys.argv[2]))
    else:
        raise SystemExit("usage: assets.py stage WORK CORE | links DEST")
