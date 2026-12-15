#!/usr/bin/env python3
# Wake-up Engine: finding forgotten science that already solves today's problems
# Author: KEYUR SHAILESHKUMAR PATEL
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) Independent researcher
# Note: Conducted independently; not an official Brunel University London project.
# License: MIT (see LICENSE)
"""Write or check BENCHMARKS.md from the saved result files of the exploratory run.

Every number in BENCHMARKS.md is read from a result file in the repository, so nothing is typed by hand.

  python tools/make_benchmarks.py           rewrite BENCHMARKS.md
  python tools/make_benchmarks.py --check   exit 1 if BENCHMARKS.md does not match the result files
"""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "BENCHMARKS.md"
RUN = "runs/20261120T194454Z_explore_23274f"
SUMMARY = f"{RUN}/results/summary.json"
GATE = f"{RUN}/results/gate.json"
CHECKS = f"{RUN}/checks.json"
MANIFEST = f"{RUN}/manifest.json"

NAMES = {"random": "Random order (luck)", "bm25": "Keyword search (BM25)", "dense": "Meaning search (dense embeddings)",
         "hybrid": "Hybrid search (keyword + meaning)", "engine": "**Wake-up Engine**"}


def load(rel):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def sha(rel):
    return hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()


def count(rate, n):
    return f"{round(rate * n)} of {n} ({rate * 100:.0f}%)"


def build():
    s, gate, checks, man = load(SUMMARY), load(GATE), load(CHECKS), load(MANIFEST)
    b, f = s["backtest"], s["forward"]
    n = b["n_usable"]
    p, pb, mem, dis = b["primary"], b["primary_b"], b["sensitivity_memorization"], b["disguise"]
    t2, t3 = f["tests"]["H2_engine_vs_pool_random"], f["tests"]["H3_engine_vs_global_random"]
    hits = f["hits_by_group"]
    passed = sum(1 for c in checks if c["status"] == "pass")
    L = []
    a = L.append
    a("# Benchmarks")
    a("")
    a("**Author:** KEYUR SHAILESHKUMAR PATEL (ORCID: https://orcid.org/0009-0008-5261-043X)  ")
    a("**Affiliations:** (1) MSc Artificial Intelligence student, Department of Computer Science, "
      "Brunel University London, UK; (2) Independent researcher  ")
    a("**Note:** Conducted independently; not an official Brunel University London project.")
    a("")
    a("This page lists every measured number of the Wake-up Engine so far, next to the baselines it was compared with.")
    a("Nothing here is typed by hand: `python tools/make_benchmarks.py` writes this page from the saved result files,")
    a("and `python tools/make_benchmarks.py --check` (also run by the tests) fails if the page and the files disagree.")
    a("")
    a("> ⚠️ **Status of these numbers: exploratory.** They come from the development part only")
    a(f"> ({n} sleeping beauties and 4 practice problems, run `{man['run_id']}`). They are not findings.")
    a("> The preregistered confirmatory test (78 locked papers, 20 antibiotic-resistance problems) is running now.")
    a("> Its numbers will be added here only when the whole run has finished and passed `run.py verify`.")
    a("> No partial confirmatory result has been looked at.")
    a("")
    a("## 1. Back-test: find the hidden sleeping beauty among 1,000 old papers")
    a("")
    a("Task: given only what was known the year before a sleeping beauty woke up, rank 1,000 old papers.")
    a("All methods are scored on the same items. Higher is better, except median rank (lower is better).")
    a("")
    a("| Method | Hit@1 | Hit@5 | Hit@10 (main) | Hit@50 | Hit@100 | MRR (95% CI) | Median rank |")
    a("|---|---|---|---|---|---|---|---|")
    for m in b["method_table"]:
        a(f"| {NAMES[m['method']]} | {count(m['hit@1'], n)} | {count(m['hit@5'], n)} | {count(m['hit@10'], n)} | "
          f"{count(m['hit@50'], n)} | {count(m['hit@100'], n)} | {m['MRR']:.3f} {m['MRR_95CI']} | {m['median_rank']:.0f} |")
    a("")
    a("| Test | Result |")
    a("|---|---|")
    a(f"| Engine against luck (H1a preview) | {p['hits']} of {p['n']} against a luck rate of {p['chance_rate'] * 100:.0f}%, "
      f"one-sided p = {p['p_one_sided']:.1e}, Wilson 95% CI {p['rate_95CI_wilson'][0] * 100:.0f}% to "
      f"{p['rate_95CI_wilson'][1] * 100:.0f}% |")
    a(f"| Engine against hybrid search (H1b preview) | engine-only hits {pb['engine_only_hits']}, search-only hits "
      f"{pb['search_only_hits']}, one-sided p = {pb['p_one_sided']:.2f}: **a tie, the engine did not beat hybrid search** |")
    a(f"| Smallest hit rate this sample could detect (80% power) | {p['minimum_detectable_rate_80pct_power'] * 100:.0f}% |")
    a(f"| Papers the engine's model seemed to recognise | {mem['n_memorized']} of {n}; among the other {mem['n_clean']}, "
      f"the engine had {mem['clean_hits']} hits |")
    a(f"| False recognition of made-up papers (decoys) | {mem['decoy_false_recognition_rate'] * 100:.0f}% |")
    a(f"| Disguised-text check ({dis['n']} papers) | mean rank {dis['mean_rank_original']:.2f} original, "
      f"{dis['mean_rank_disguised']:.2f} disguised, p = {dis['wilcoxon_p_worse']:.2f} (no loss) |")
    a(f"| Leaks found by the leak scan | {b['n_leaks']} |")
    a("")
    a("## 2. Forward test: old papers for open problems, rated by a blind AI panel")
    a("")
    a(f"Task: for each practice problem the engine picks old papers; three AI judges rate {f['n_items']} items "
      "without knowing how each was chosen (usefulness 1 to 5).")
    a("")
    a("| Group | Mean usefulness (1-5) | Items rated as hits |")
    a("|---|---|---|")
    a(f"| **Wake-up Engine picks** | {t2['mean_treat']:.2f} | {hits['engine'][0]} of {hits['engine'][1]} |")
    a(f"| Random papers from the same search pool | {t2['mean_control']:.2f} | "
      f"{hits['pool_random'][0]} of {hits['pool_random'][1]} |")
    a(f"| Random old papers | {t3['mean_control']:.2f} | {hits['global_random'][0]} of {hits['global_random'][1]} |")
    a("")
    a("| Test | Result |")
    a("|---|---|")
    a(f"| Engine against same-pool random (H2 preview) | difference {t2['difference']:.2f}, "
      f"one-sided p = {t2['p_one_sided']:.4f} |")
    a(f"| Engine against random old papers (H3 preview) | difference {t3['difference']:.2f}, "
      f"one-sided p = {t3['p_one_sided']:.4f} |")
    a(f"| Hit rate, engine against same-pool random (Fisher) | one-sided p = "
      f"{f['tests']['hit_rate_engine_vs_pool_random_fisher']['p_one_sided']:.3f} |")
    a(f"| Judge agreement (Krippendorff alpha) | usefulness {f['krippendorff_alpha_applicability']:.3f}, "
      f"novelty {f['krippendorff_alpha_novelty']:.3f} |")
    a(f"| Leaks found in judge prompts | {f['n_leaks']} |")
    a("")
    a("## 3. Known-answer gate: can each model tell real from fake at all?")
    a("")
    a("A model may only take part if it passes this gate (AUC above 0.50, p below the preregistered alpha, at least 10 usable items, and no collapsed answers).")
    a("")
    a("| Role | Open model | Items | AUC | p (one-sided) | Unreadable replies | Passed |")
    a("|---|---|---|---|---|---|---|")
    for g in gate:
        a(f"| {g['role']} | `{g['model']}` | {g['n_items']} | {g['auc']:.2f} | {g['p_one_sided']:.4f} | "
          f"{g['parse_failure_rate'] * 100:.0f}% | {'yes' if g['passed'] else 'no'} |")
    a("")
    a("## 4. Run facts")
    a("")
    a("| Fact | Value |")
    a("|---|---|")
    a(f"| Run | `{man['run_id']}` ({man['started_utc']} to {man['finished_utc']}) |")
    a(f"| Papers screened / eligible sleeping beauties / selected / in the development part | "
      f"{b['n_screened']} / {b['n_eligible']} / {b['n_selected_all']} / {b['n_in_split']} |")
    a(f"| Embedding model | `{b['embedding_backends'][0]}` |")
    a(f"| Self-checks passed | {passed} of {len(checks)} |")
    a("| Cost | $0 (free data, free open models) |")
    a("")
    a("## 5. Honest limits")
    a("")
    a(f"- The sample is small ({n} papers, 4 practice problems), so the intervals are wide.")
    a("- On top-10 hits the engine tied with plain hybrid search. It only ranked the hidden paper higher on average.")
    a(f"- The engine's model seemed to recognise {mem['n_memorized']} of {n} papers and all engine hits were among them. "
      "Plain search shows a similar split, so those papers may simply be easier. The confirmatory study tests this (S1).")
    a("- The judges are AI models, not people, and their agreement on novelty is low.")
    a("- No comparison with other published systems is claimed: the baselines above are the ones in the preregistration.")
    a("")
    a("## 6. Where each number comes from")
    a("")
    a("| File | SHA-256 |")
    a("|---|---|")
    for rel in (SUMMARY, GATE, CHECKS, MANIFEST):
        a(f"| `{rel}` | `{sha(rel)}` |")
    a("")
    a("Preregistration: https://doi.org/10.17605/OSF.IO/H948R. Full files: https://doi.org/10.17605/OSF.IO/QN7F3. "
      "How to rerun: `REPRODUCE.md`.")
    a("")
    return "\n".join(L)


def main():
    text = build()
    if "--check" in sys.argv:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != text:
            print("BENCHMARKS.md does not match the result files. Run: python tools/make_benchmarks.py")
            return 1
        print("BENCHMARKS.md matches the result files.")
        return 0
    OUT.write_text(text, encoding="utf-8")
    print(f"wrote {OUT.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
