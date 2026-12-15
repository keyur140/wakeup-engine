# Wake-up Engine: finding forgotten science that already solves today's problems
# Author: KEYUR SHAILESHKUMAR PATEL
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) Independent researcher
# Note: Conducted independently; not an official Brunel University London project.
# License: MIT (see LICENSE)
"""BENCHMARKS.md must always equal what tools/make_benchmarks.py writes from the saved result files."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_benchmarks_page_matches_result_files():
    out = subprocess.run([sys.executable, str(ROOT / "tools" / "make_benchmarks.py"), "--check"],
                         capture_output=True, text=True, timeout=120)
    assert out.returncode == 0, out.stdout + out.stderr


def test_benchmarks_page_has_author_and_no_confirmatory_numbers():
    text = (ROOT / "BENCHMARKS.md").read_text(encoding="utf-8")
    assert "KEYUR SHAILESHKUMAR PATEL" in text and "0009-0008-5261-043X" in text
    assert "exploratory" in text and "_confirm_" not in text and "@" not in text.replace("Hit@", "")
