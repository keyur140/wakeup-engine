# Benchmarks

**Author:** KEYUR SHAILESHKUMAR PATEL (ORCID: https://orcid.org/0009-0008-5261-043X)  
**Affiliations:** (1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; (2) Independent researcher  
**Note:** Conducted independently; not an official Brunel University London project.

This page lists every measured number of the Wake-up Engine so far, next to the baselines it was compared with.
Nothing here is typed by hand: `python tools/make_benchmarks.py` writes this page from the saved result files,
and `python tools/make_benchmarks.py --check` (also run by the tests) fails if the page and the files disagree.

> ⚠️ **Status of these numbers: exploratory.** They come from the development part only
> (21 sleeping beauties and 4 practice problems, run `20261120T194454Z_explore_23274f`). They are not findings.
> The preregistered confirmatory test (78 locked papers, 20 antibiotic-resistance problems) is running now.
> Its numbers will be added here only when the whole run has finished and passed `run.py verify`.
> No partial confirmatory result has been looked at.

## 1. Back-test: find the hidden sleeping beauty among 1,000 old papers

Task: given only what was known the year before a sleeping beauty woke up, rank 1,000 old papers.
All methods are scored on the same items. Higher is better, except median rank (lower is better).

| Method | Hit@1 | Hit@5 | Hit@10 (main) | Hit@50 | Hit@100 | MRR (95% CI) | Median rank |
|---|---|---|---|---|---|---|---|
| Random order (luck) | 0 of 21 (0%) | 0 of 21 (0%) | 0 of 21 (0%) | 1 of 21 (5%) | 2 of 21 (10%) | 0.004 [0.002, 0.007] | 516 |
| Keyword search (BM25) | 1 of 21 (5%) | 3 of 21 (14%) | 3 of 21 (14%) | 9 of 21 (43%) | 11 of 21 (52%) | 0.112 [0.021, 0.229] | 61 |
| Meaning search (dense embeddings) | 3 of 21 (14%) | 5 of 21 (24%) | 6 of 21 (29%) | 12 of 21 (57%) | 14 of 21 (67%) | 0.203 [0.072, 0.360] | 25 |
| Hybrid search (keyword + meaning) | 3 of 21 (14%) | 6 of 21 (29%) | 8 of 21 (38%) | 11 of 21 (52%) | 13 of 21 (62%) | 0.197 [0.069, 0.353] | 45 |
| **Wake-up Engine** | 4 of 21 (19%) | 7 of 21 (33%) | 8 of 21 (38%) | 11 of 21 (52%) | 13 of 21 (62%) | 0.254 [0.106, 0.427] | 25 |

| Test | Result |
|---|---|
| Engine against luck (H1a preview) | 8 of 21 against a luck rate of 1%, one-sided p = 1.8e-11, Wilson 95% CI 21% to 59% |
| Engine against hybrid search (H1b preview) | engine-only hits 1, search-only hits 1, one-sided p = 0.75: **a tie, the engine did not beat hybrid search** |
| Smallest hit rate this sample could detect (80% power) | 14% |
| Papers the engine's model seemed to recognise | 14 of 21; among the other 7, the engine had 0 hits |
| False recognition of made-up papers (decoys) | 21% |
| Disguised-text check (9 papers) | mean rank 4.67 original, 4.44 disguised, p = 0.51 (no loss) |
| Leaks found by the leak scan | 0 |

## 2. Forward test: old papers for open problems, rated by a blind AI panel

Task: for each practice problem the engine picks old papers; three AI judges rate 60 items without knowing how each was chosen (usefulness 1 to 5).

| Group | Mean usefulness (1-5) | Items rated as hits |
|---|---|---|
| **Wake-up Engine picks** | 3.10 | 4 of 20 |
| Random papers from the same search pool | 2.18 | 0 of 20 |
| Random old papers | 1.45 | 0 of 20 |

| Test | Result |
|---|---|
| Engine against same-pool random (H2 preview) | difference 0.92, one-sided p = 0.0001 |
| Engine against random old papers (H3 preview) | difference 1.65, one-sided p = 0.0001 |
| Hit rate, engine against same-pool random (Fisher) | one-sided p = 0.053 |
| Judge agreement (Krippendorff alpha) | usefulness 0.559, novelty 0.217 |
| Leaks found in judge prompts | 0 |

## 3. Known-answer gate: can each model tell real from fake at all?

A model may only take part if it passes this gate (AUC above 0.50, p below the preregistered alpha, at least 10 usable items, and no collapsed answers).

| Role | Open model | Items | AUC | p (one-sided) | Unreadable replies | Passed |
|---|---|---|---|---|---|---|
| engine | `qwen/qwen3.8-27b` | 21 | 0.80 | 0.0001 | 0% | yes |
| judge | `openai/gpt-oss-120b` | 21 | 0.80 | 0.0001 | 0% | yes |
| judge | `openai/gpt-oss-20b` | 21 | 0.87 | 0.0001 | 0% | yes |
| judge | `allam-2-7b` | 17 | 0.66 | 0.0177 | 13% | yes |

## 4. Run facts

| Fact | Value |
|---|---|
| Run | `20261120T194454Z_explore_23274f` (2026-11-20T19:44:54Z to 2026-11-20T21:12:56Z) |
| Papers screened / eligible sleeping beauties / selected / in the development part | 6000 / 660 / 100 / 21 |
| Embedding model | `sentence-transformers:BAAI/bge-small-en-v1.5` |
| Self-checks passed | 11 of 11 |
| Cost | $0 (free data, free open models) |

## 5. Honest limits

- The sample is small (21 papers, 4 practice problems), so the intervals are wide.
- On top-10 hits the engine tied with plain hybrid search. It only ranked the hidden paper higher on average.
- The engine's model seemed to recognise 14 of 21 papers and all engine hits were among them. Plain search shows a similar split, so those papers may simply be easier. The confirmatory study tests this (S1).
- The judges are AI models, not people, and their agreement on novelty is low.
- No comparison with other published systems is claimed: the baselines above are the ones in the preregistration.

## 6. Where each number comes from

| File | SHA-256 |
|---|---|
| `runs/20261120T194454Z_explore_23274f/results/summary.json` | `6f658d8b6010cc3d45f0fbdff5c542694376b8ac891b3449c124bf24ae84b4d3` |
| `runs/20261120T194454Z_explore_23274f/results/gate.json` | `6e0e4f87f9876059a944b66f04222648237aa05e6d2560685886b3db8716d476` |
| `runs/20261120T194454Z_explore_23274f/checks.json` | `58c897d1dd20d013d39da7da0ca722c9dd0b0ab94932cb601062d2ef208dbf54` |
| `runs/20261120T194454Z_explore_23274f/manifest.json` | `11a60c777e92cd0f4a1cfb6d4ffb88fb52fa99f784602394de76cf6366270775` |

Preregistration: https://doi.org/10.17605/OSF.IO/H948R. Full files: https://doi.org/10.17605/OSF.IO/QN7F3. How to rerun: `REPRODUCE.md`.
