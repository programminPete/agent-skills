"""Flag exact files or long matching passages against the pinned Meng To library."""

import hashlib
import re
import sys
import tempfile
from pathlib import Path

from install import run_git
from library import ROOT, catalog

PUBLISHER = "MengTo/Skills"
PASSAGE_LENGTH = 24
TEXT_TYPES = {".md", ".py"}


def passages(text):
    words = re.findall(r"\w+", text.casefold())
    for start in range(len(words) - PASSAGE_LENGTH + 1):
        yield tuple(words[start:start + PASSAGE_LENGTH])


def git_blob_id(data):
    header = f"blob {len(data)}\0".encode()
    return hashlib.sha1(header + data).hexdigest()


def find_matches(local_files, upstream):
    hashes = {}
    excerpts = {}
    for path in local_files:
        data = path.read_bytes()
        if data:
            hashes.setdefault(git_blob_id(data), set()).add(path)
        if path.suffix in TEXT_TYPES:
            for passage in passages(data.decode("utf-8")):
                excerpts.setdefault(passage, set()).add(path)

    matches = set()
    tree = run_git(upstream, "ls-tree", "-rz", "HEAD")
    for entry in tree.split("\0"):
        if not entry:
            continue
        info, name = entry.split("\t", 1)
        mode, _, blob = info.split()
        if mode not in {"100644", "100755"}:
            continue
        for local in hashes.get(blob, ()):
            matches.add((local, name))
        source = upstream / name
        if source.suffix in TEXT_TYPES:
            for passage in passages(source.read_text(encoding="utf-8", errors="replace")):
                for local in excerpts.get(passage, ()):
                    matches.add((local, name))
    return sorted(matches)


def main():
    pin = next(s.revision for s in catalog().values() if s.upstream == PUBLISHER)
    local_files = [
        path for path in (ROOT / "skills").rglob("*")
        if path.is_file() and "__pycache__" not in path.parts
    ]
    with tempfile.TemporaryDirectory() as directory:
        upstream = Path(directory)
        run_git(upstream, "init", "--quiet")
        run_git(upstream, "remote", "add", "origin", f"https://github.com/{PUBLISHER}.git")
        run_git(upstream, "fetch", "--quiet", "--depth=1", "--filter=blob:none", "origin", pin)
        patterns = [f"*{suffix}" for suffix in sorted(TEXT_TYPES)]
        run_git(upstream, "sparse-checkout", "set", "--no-cone", *patterns)
        run_git(upstream, "checkout", "--quiet", "--detach", pin)
        matches = find_matches(local_files, upstream)

    for local, source in matches:
        print(f"Review {local.relative_to(ROOT)} against https://github.com/{PUBLISHER}/blob/{pin}/{source}")
    if matches:
        sys.exit(1)
    print(f"Checked {len(local_files)} files against {PUBLISHER} at {pin[:12]}.")


if __name__ == "__main__":
    main()
