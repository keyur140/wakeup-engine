#!/usr/bin/env python3
# Wake-up Engine: finding forgotten science that already solves today's problems
# Author: KEYUR SHAILESHKUMAR PATEL
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) Independent researcher
# Note: Conducted independently; not an official Brunel University London project.
# License: MIT (see LICENSE)
"""Write or check MANIFEST_SHA256.txt: the SHA-256 of every tracked file in the repository.

  python tools/make_manifest.py           rewrite MANIFEST_SHA256.txt
  python tools/make_manifest.py --check   compare every file with MANIFEST_SHA256.txt (exit 1 on any difference)
"""
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "MANIFEST_SHA256.txt"


def files():
    try:
        out = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
        names = [n for n in out.splitlines() if n]
    except Exception:  # not a git checkout (for example an unzipped download)
        names = [p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.parts]
    return sorted(n for n in names if n != OUT.name and (ROOT / n).is_file())


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def main():
    if "--check" in sys.argv:
        want = dict(reversed(l.split("  ", 1)) for l in OUT.read_text().splitlines() if l)
        bad = [n for n, h in want.items() if not (ROOT / n).is_file() or sha(ROOT / n) != h]
        print(f"{len(want)} files checked, {len(bad)} different or missing")
        for n in bad:
            print("  DIFFERENT:", n)
        return 1 if bad else 0
    lines = [f"{sha(ROOT / n)}  {n}" for n in files()]
    text = "\n".join(lines) + "\n"
    tmp = OUT.with_suffix(".tmp")
    tmp.write_text(text)
    tmp.replace(OUT)
    print(f"Wrote {OUT.name}: {len(lines)} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
