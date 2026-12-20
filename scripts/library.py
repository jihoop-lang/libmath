"""Enumerate the modules shared by package tests, API pages and the playground."""

from pathlib import Path


def modules():
    files = list(Path().glob("*.jhp"))
    for directory in Path().iterdir():
        if directory.name.startswith(".") or directory.name in {"docs", "examples", "out", "scripts", "site", "tests"}:
            continue
        if directory.is_dir() and not directory.is_symlink():
            files.extend(directory.rglob("*.jhp"))
    return sorted(path for path in files if not path.is_symlink())
